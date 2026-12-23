import asyncio

from typing import Callable, Any, Awaitable

from py_astealth.async_client import AsyncStealthApiClient
from py_astealth.stealth_session import StealthSession


class AsyncClientPool:
    """
    A pool of pre-connected AsyncStealthApiClient instances.
    All clients share the same StealthSession.
    Default capacity - 4 clients
    """
    def __init__(self, session: StealthSession, size: int = 4):
        self.session = session
        self.size = size
        self.clients: list[AsyncStealthApiClient] = []
    
    async def connect_all(self):
        """Create and connect all clients in the pool."""
        self.clients = [AsyncStealthApiClient(self.session) for _ in range(self.size)]
        await asyncio.gather(*(client.connect() for client in self.clients))

    def close_all(self) -> list[AsyncStealthApiClient]:
        """
        Start closing all clients in the pool, return them.
        Await their wait_closed() before stopping the event loop.
        """
        clients = self.clients
        self.clients = []
        for client in clients:
            client.close()
        return clients
    
    def __len__(self):
        return len(self.clients)
    
    def __getitem__(self, index: int) -> AsyncStealthApiClient:
        return self.clients[index]
    
    async def __aenter__(self):
        await self.connect_all()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        clients = self.close_all()
        await asyncio.gather(*(client.wait_closed() for client in clients))

    async def run(self, items: list[Any], processor: Callable[[AsyncStealthApiClient, Any], Awaitable[Any]] = None, pipelining: int = 1) -> list[Any]:
        """
        Execute tasks on a pool of clients

        Args:
            items: List of data items OR list of task factories (if processor is None).
            processor: Async function(client, item) -> result.
                       If None, items are assumed to be awaitables/factories calling(client).
            pipelining: Number of items to claim/execute per batch per client.
        
        Returns:
            List of results matching 'items' order.
        """
        if not items:
            return []

        if not self.clients:
            raise RuntimeError(
                "AsyncClientPool has no connected clients: "
                "call await pool.connect_all() first, or use 'async with pool:'"
            )

        if pipelining < 1:
            raise ValueError(f"pipelining must be >= 1, got {pipelining}")

        # Pre-allocate results array
        results = [None] * len(items)
        
        # Shared atomic counter (simple list to pass by reference)
        # [current_index] of current `items` position
        shared_index = [0]
        
        total_items = len(items)
        
        # worker does all the work to execute our tasks.
        async def worker(client: AsyncStealthApiClient):
            while True:
                # START NO AWAIT ZONE
                # claim batch of items for processing
                start = shared_index[0]
                if start >= total_items:
                    break
                
                end = min(start + pipelining, total_items)
                shared_index[0] = end
                # END NO AWAIT ZONE

                try:
                    current_batch_coros = []

                    # processing of batch
                    if processor:   # Item processing mode
                        for i in range(start, end):
                            current_batch_coros.append(processor(client, items[i]))

                    else:   # Task factory mode (item is callable(client))
                        for i in range(start, end):
                            current_batch_coros.append(items[i](client))
                    
                    # concurrent execution of batch coros
                    batch_results = await asyncio.gather(*current_batch_coros, return_exceptions=True)
                    
                    for i, res in enumerate(batch_results):
                        if isinstance(res, Exception):
                            print(f"[Error] Item {start + i} failed: {res}")
                        results[start + i] = res
                        
                except Exception as e:
                    print(f"Worker generic error: {e}")
                    for i in range(start, end): # Fill failed slots with exception to avoid hanging
                        results[i] = e

        # calculate number of worker for item processing
        # self.clients is guaranteed non-empty above, so this is always >= 1
        required_workers = (total_items + pipelining - 1) // pipelining
        num_workers = min(required_workers, len(self.clients))

        # spawn workers and wait for completion
        tasks = [asyncio.create_task(worker(self.clients[i])) for i in range(num_workers)]
        await asyncio.gather(*tasks)
        
        return results
