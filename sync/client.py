from typing import Callable, Optional

from py_astealth.async_client import AsyncStealthApiClient
from py_astealth.core.api_specification import MethodSpec, implement_api
from py_astealth.generated.sync_interface import SyncInterface
from py_astealth.stealth_api import StealthApi
from py_astealth.stealth_session import StealthSession
from py_astealth.stealth_types import StealthEvent
from py_astealth.sync.context import StealthContext, DefaultContextManager
from py_astealth.utilites.logger import client_logger


def create_sync_proxy_method(method_spec: MethodSpec) -> Callable:
    """
    sync method implementation factory
    """

    def sync_proxy_impl(self, *args, **kwargs):
        # get an asynchronous method from the '_async_client'
        async_method = getattr(self._async_client, method_spec.name)
        # we create a coroutine method with arguments
        coro = async_method(*args, **kwargs)

        # Delegate execution to the context
        return self.context.run_coroutine(coro)

    sync_proxy_impl.__name__ = method_spec.name
    sync_proxy_impl.__doc__ = f"Sync proxy for API method {method_spec.name}(...)"
    return sync_proxy_impl


@implement_api(StealthApi, method_factory=create_sync_proxy_method)
class SyncStealthApiClient(SyncInterface):
    """
    Stealth synchronous client using the StealthContext for execution context.

    You can define HOW and WHERE the code runs by passing a `context`:
    - ThreadedContext (default): Runs in a background thread. Thread-safe.
    - DirectContext: Runs in the current thread (requires care with loops).
    """
    def __init__(self, context: StealthContext = None, session: StealthSession = None):
        if context is None:
            context = DefaultContextManager.context()

        self.context = context
        self._async_client = AsyncStealthApiClient(session)

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()

    def connect(self):
        # Ensure context is running (lazy start logic in context itself will handle it, but explicit start is fine too)
        self.context.start()

        # Execute connect() in the context
        self.context.run_coroutine(self._async_client.connect())

    def close(self, wait: bool = True):
        """
        Close the connection.

        Waits (for a limited time) until Stealth has read everything that was sent;
        wait=False only starts closing.
        """
        async def _close_on_loop():
            self._async_client.close()
            if wait:
                await self._async_client.wait_closed()

        try:
            if self.context.is_current():
                # Called from the loop itself (e.g. by the garbage collector): waiting would block it.
                self._async_client.close()
            elif self.context.is_running():
                self.context.run_coroutine(_close_on_loop())
            else:
                # No loop left to hand the work to; close inline as a last resort.
                self._async_client.close()
        except Exception:
            client_logger.warning("close(): failed to close the client cleanly", exc_info=True)

    def is_paused(self) -> bool:
        return self._async_client.is_paused()

    def get_event(self) -> Optional[StealthEvent]:
        coro = self._async_client.get_event()
        try:
            return self.context.run_coroutine(coro)
        except (ConnectionError, ConnectionAbortedError, ConnectionResetError):
            # Connection to Stealth was lost - propagate so callers (e.g. Wait)
            # can stop instead of spinning forever.
            raise
        except Exception:
            # If context is dead or another transient error occurs
            return None
