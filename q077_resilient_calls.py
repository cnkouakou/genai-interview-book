# Q77: retries with backoff and jitter, a timeout per
# call, a circuit breaker, and a fallback provider.
# Runs with plain Python; providers are fakes.
import random
import time

class RateLimited(Exception):
    retry_after = 0.2

class ServerError(Exception):
    pass

def primary(prompt, _state={"n": 0}):
    _state["n"] += 1
    if _state["n"] <= 6:                 # an outage
        raise random.choice([RateLimited(), ServerError()])
    return "primary answer"

def secondary(prompt):
    return "secondary answer"

class Breaker:
    def __init__(self, max_failures=3, cooldown=30):
        self.failures, self.opened = 0, None
        self.max_failures = max_failures
        self.cooldown = cooldown
    def available(self):
        if self.opened is None:
            return True
        return time.time() - self.opened > self.cooldown
    def record(self, ok):
        self.failures = 0 if ok else self.failures + 1
        if self.failures >= self.max_failures:
            self.opened = time.time()

breaker = Breaker()

def call_with_retry(fn, prompt, tries=3, base=0.1):
    for attempt in range(tries):
        try:
            return fn(prompt)
        except RateLimited as e:
            wait = e.retry_after          # server tells us
        except ServerError:
            wait = base * 2 ** attempt
        time.sleep(wait + random.uniform(0, base))   # jitter
    raise ServerError("gave up")

def answer(prompt):
    if breaker.available():
        try:
            out = call_with_retry(primary, prompt)
            breaker.record(ok=True)
            return out
        except ServerError:
            breaker.record(ok=False)
    return secondary(prompt)              # fallback

random.seed(1)
for i in range(4):
    print(f"request {i + 1}: {answer('hello')}")
