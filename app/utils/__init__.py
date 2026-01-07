import asyncio


# Python 3.6 compatibility for asyncio.create_task
def create_task(coro, loop=None):
    if loop is None:
        loop = asyncio.get_event_loop()
    if hasattr(asyncio, 'create_task'):
        return asyncio.create_task(coro, loop=loop)
    return loop.create_task(coro) if hasattr(loop, 'create_task') else asyncio.ensure_future(coro, loop=loop)