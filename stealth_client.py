import asyncio
import io
import struct
import logging

from typing import Any

from py_astealth.core.api_specification import MethodSpec
from py_astealth.core.rpc_client import AsyncRPCClient, RPCError

from py_astealth.stealth_types import U16, StealthEvent
from py_astealth.stealth_api import StealthApi
from py_astealth.stealth_protocol import AsyncStealthRPCProtocol, StealthRPCEncoder
from py_astealth.stealth_session import StealthSession
from py_astealth.stealth_events import EventFactory

from py_astealth.utilites.config import VERSION
from py_astealth.utilites.config import STRICT_PROTOCOL
from py_astealth.utilites.logger import client_logger


class AsyncStealthClient(AsyncRPCClient):
    """
        implementation of a specific Stealth client protocol
    """

    def __init__(self, session: StealthSession = None):
        self.events: asyncio.Queue[StealthEvent] = asyncio.Queue()

        self._session = StealthSession() if session is None else session

        self._transport = None
        self._protocol = None
        self._connected = asyncio.Event()

        self._sending_allowed = asyncio.Event()
        self._sending_allowed.set()
        self._connection_closed = asyncio.Event()
        self._connection_closed.set()   # not connected yet
        self._call_id = 0
        self._pending_replies: dict[int, asyncio.Future] = {}

        self._background_tasks = set()

        self._calls = 0

        self._packet_handlers = {
            StealthApi._FunctionResultCallback.method_spec.id: self._handle_FunctionResultCallback,
            StealthApi._EventCallback.method_spec.id: self._handle_EventCallback,
            StealthApi._ScriptPauseCallback.method_spec.id: self._handle_ScriptPauseCallback,
            StealthApi._ScriptResumeCallback.method_spec.id: self._handle_ScriptResumeCallback,
            StealthApi._StopScriptCallback.method_spec.id: self._handle_StopScriptCallback,
            StealthApi._ErrorReportCallback.method_spec.id: self._handle_ErrorReportCallback,
            StealthApi._ScriptPathCallback.method_spec.id: self._handle_ScriptPathCallback,
        }

    async def connect(self) -> int:
        """establishing a connection with the Stealth-client and sending a packet with the version of our protocol"""
        
        # Negotiate port/group if needed
        await self._session.negotiate_port()

        loop = asyncio.get_running_loop()
        try:
            self._transport, self._protocol = await loop.create_connection(
                lambda: AsyncStealthRPCProtocol(self), self._session.host, self._session.script_port
            )
            await self._connected.wait()  # waiting for connection to be established
            await self.call_method(StealthApi._LangVersion.method_spec, 1, *VERSION)

        except ConnectionRefusedError:
            client_logger.error(f"Unable to connect to {self._session.host}:{self._session.script_port}. Connection refused.")
            raise

        return self._session.script_group

    def close(self):
        """
        Start closing the connection. Follow it with wait_closed() before stopping the
        event loop, otherwise the last commands may be lost.
        """
        if self._transport:
            self._protocol.close()
        self._connection_closed.set()

    async def wait_closed(self):
        """Wait until Stealth has read everything that was sent before close()."""
        if self._protocol:
            await self._protocol.wait_closed()

    def is_connected(self) -> bool:
        """True while the transport is alive and the connection is established."""
        return self._connected.is_set() and self._transport is not None

    def is_paused(self) -> bool:
        """True while Stealth has paused the script."""
        return not self._sending_allowed.is_set()

    def _get_call_id(self):
        self._call_id = self._call_id % 0xFFFF + 1
        return self._call_id

    async def _wait_can_send(self) -> None:
        """Wait for the pause to be lifted or the transport to close.

        The pause flag is owned by Stealth (its pause/resume callbacks); this
        method never writes it. A closed transport must release parked calls
        instead of leaving them waiting for a resume that will never come.
        """
        if not self._sending_allowed.is_set():
            allowed = asyncio.create_task(self._sending_allowed.wait())
            closed = asyncio.create_task(self._connection_closed.wait())
            try:
                await asyncio.wait({allowed, closed},
                                   return_when=asyncio.FIRST_COMPLETED)
            finally:
                for task in (allowed, closed):
                    if not task.done():
                        task.cancel()
                await asyncio.gather(allowed, closed, return_exceptions=True)
        if self._connection_closed.is_set() or self._transport is None:
            raise RPCError("Client not connected")

    async def call_method(self, method_spec: MethodSpec, *args) -> Any:
        # wait for resume or connection loss
        await self._wait_can_send()

        # for methods with a return value, we assign a new call_id
        ret_type = method_spec.result.type
        expect_reply = ret_type is not type(None)
        call_id = self._get_call_id() if expect_reply else 0

        if client_logger.isEnabledFor(logging.INFO):
            client_logger.info(f"called({call_id}) {method_spec.name} with {args} -> {ret_type.__name__}")

        packet = StealthRPCEncoder.encode_method(method_spec, call_id, *args)

        future = None
        if expect_reply:
            future = asyncio.get_running_loop().create_future()
            self._pending_replies[call_id] = future

        try:
            self._calls += 1
            try:
                self.send_packet(packet)
            except (ConnectionError, OSError) as e:
                raise RPCError(
                    f"failed to send {method_spec.name}({call_id}): {e!r}") from e

            if method_spec.timeout is None:
                result_payload = await future if expect_reply else None
            else:
                try:
                    result_payload = await asyncio.wait_for(future, timeout=method_spec.timeout) if expect_reply else None
                except asyncio.TimeoutError:
                    raise RPCError(
                        f"RPC call {method_spec.name}({call_id}) timed out "
                        f"after {method_spec.timeout}s")
        finally:
            if expect_reply:
                self._pending_replies.pop(call_id, None)

        result = StealthRPCEncoder.decode_result(method_spec, result_payload)

        if client_logger.isEnabledFor(logging.INFO):
            if ret_type is not type(None):
                client_logger.info(f"decoded result({call_id}) for {method_spec.name} {result_payload.hex()} => {ret_type.__name__}({result})")
            else:
                client_logger.info(f"{method_spec.name} has no result({call_id})")

        return result

    def connection_made(self, transport: asyncio.Transport):
        self._transport = transport
        self._protocol = transport.get_protocol()
        self._connection_closed.clear()
        self._connected.set()

    def connection_lost(self, exc):
        self._transport = None
        self._connection_closed.set()
        self._connected.clear()

        for future in self._pending_replies.values():
            if not future.done():
                future.set_exception(RPCError("Connection lost"))

    def send_packet(self, payload: bytes):
        if not self._transport:
            raise RPCError("Client not connected")

        self._protocol.send_packet(payload)

    def handle_packet(self, payload: bytes):
        """unpacking incoming server packets"""

        if client_logger.isEnabledFor(logging.DEBUG):
            client_logger.debug(f"handle_packet: {payload.hex()}")

        try:
            stream = io.BytesIO(payload)
            method_id = U16.unpack_simple_value(stream)

            # Handle known server methods
            handler = self._packet_handlers.get(method_id)
            if handler:
                method_spec = StealthApi.get_method(method_id)
                args = StealthRPCEncoder.decode_arguments(method_spec, stream)
                if client_logger.isEnabledFor(logging.DEBUG):
                    client_logger.debug(f"received {method_spec.name} with {args}")
                handler(*args)
            else:
                client_logger.error(f"Received packet of unknown or unhandled type: ID {method_id}, data: {payload.hex()}")

        except (struct.error, ValueError, KeyError) as e:
            # struct.error, ValueError - if the packet is "broken" (unexpected end)
            error_msg = f"Error parsing packet: {e}. Payload (hex): {payload.hex(' ')}"
            if STRICT_PROTOCOL:
                raise ConnectionError(error_msg)

            client_logger.error(error_msg)

    def _handle_FunctionResultCallback(self, call_id: int, result_payload: bytes):
        if call_id in self._pending_replies:
            future = self._pending_replies.pop(call_id)
            try:
                future.set_result(result_payload)
            except asyncio.exceptions.InvalidStateError:
                if client_logger.isEnabledFor(logging.DEBUG):
                    client_logger.debug(f"FunctionResultCallback({call_id}) cannot set future result {result_payload.hex()}")
        else:
            client_logger.warning(f"FunctionResultCallback({call_id}) received for unknown call_id")

    def _handle_EventCallback(self, event_id: int, arguments: tuple[Any, ...]):
        event = EventFactory.create(event_id, arguments)
        self.events.put_nowait(event)

    def _handle_StopScriptCallback(self):
        client_logger.debug("StopScript, close connection, stopping client")
        self.close()

    def _handle_ErrorReportCallback(self, error: str):
        client_logger.error("ErrorReportCallback: Stealth report error %s", error)
        self.close()

    def _handle_ScriptPauseCallback(self):
        if self._sending_allowed.is_set():
            client_logger.debug("_ScriptPauseCallback, set pause")

            self._sending_allowed.clear()
        else:
            client_logger.warning("ScriptPauseCallback, repeated call")

    def _handle_ScriptResumeCallback(self):
        if not self._sending_allowed.is_set():
            client_logger.debug("ScriptResumeCallback, resume")

            self._sending_allowed.set()
        else:
            client_logger.debug("ScriptResumeCallback, repeated call")

    def _handle_ScriptPathCallback(self):
        script_name = self._session.script_name
        client_logger.debug("ScriptPathCallback -> %s", script_name)

        task = asyncio.create_task(self.call_method(StealthApi._ScriptPath.method_spec, script_name))

        # this code adds reliability, but everything worked reliably without it.
        def _task_callback(t):
            if not t.cancelled():
                if exc := t.exception():
                    client_logger.error(
                        "Failed to call ScriptPath(%s)", script_name,
                        exc_info=(type(exc), exc, exc.__traceback__)
                    )

            self._background_tasks.discard(t)

        self._background_tasks.add(task)
        task.add_done_callback(_task_callback)

