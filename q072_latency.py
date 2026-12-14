# Q72: two latency tools: parallel calls and streaming.
# Runs with plain Python; sleeps stand in for API calls.
import asyncio
import time

async def call(name, seconds):
    await asyncio.sleep(seconds)          # fake model call
    return name

async def sequential():
    return [await call("retrieve", 0.3),
            await call("classify", 0.5),
            await call("check_account", 0.4)]

async def parallel():
    # Independent steps run at the same time
    return await asyncio.gather(call("retrieve", 0.3),
                                call("classify", 0.5),
                                call("check_account", 0.4))

async def stream_answer(tokens, per_token=0.02):
    for t in tokens:
        await asyncio.sleep(per_token)
        yield t

async def main():
    for fn in (sequential, parallel):
        t = time.perf_counter()
        await fn()
        took = time.perf_counter() - t
        print(f"{fn.__name__:10} {took:.2f} s")

    t, first = time.perf_counter(), None
    async for _ in stream_answer(["word"] * 100):
        first = first or time.perf_counter() - t
    total = time.perf_counter() - t
    print(f"streaming: first word after {first:.2f} s, "
          f"full answer {total:.2f} s")

asyncio.run(main())
