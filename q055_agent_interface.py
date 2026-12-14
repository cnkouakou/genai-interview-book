# Q55: keep your code independent of any agent
# framework with a thin interface you own.
# Runs with plain Python.
from typing import Protocol

class Agent(Protocol):
    def run(self, goal: str) -> str: ...

class HandWrittenAgent:
    """Your own small loop (see Question 42)."""
    def run(self, goal):
        return f"[hand-written] done: {goal}"

class FrameworkAgent:
    """Adapter around a framework's agent object.
    Only this class imports the framework."""
    def __init__(self):
        self.impl = None   # e.g. framework.Agent(...)
    def run(self, goal):
        return f"[framework] done: {goal}"

def handle_request(agent: Agent, goal: str) -> str:
    # The rest of the app sees only Agent.run(), so you
    # can switch implementations without a rewrite.
    return agent.run(goal)

for agent in (HandWrittenAgent(), FrameworkAgent()):
    print(handle_request(agent, "summarize my spending"))
