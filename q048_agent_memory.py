# Q48: short-term memory (recent turns + summary) and
# long-term memory (facts saved under clear rules).
# Runs with plain Python.
import re

class Memory:
    def __init__(self, keep_turns=4):
        self.turns, self.summary = [], ""
        self.keep_turns = keep_turns
        self.facts = {}          # long-term, per user

    def add_turn(self, role, text):
        self.turns.append((role, text))
        if len(self.turns) > self.keep_turns:
            old = self.turns.pop(0)
            # A model would summarize; we keep a short note
            self.summary += f" {old[0]}: {old[1][:30]}..."

    BLOCKED = [r"\b\d{3}-\d{2}-\d{4}\b",    # SSN-like
               r"\b\d{13,16}\b",            # card-like
               r"password"]

    def remember(self, key, value, user_asked):
        # Save only what the user asked us to keep, and
        # never secrets or ID numbers.
        if not user_asked:
            return "skipped: user did not ask"
        if any(re.search(p, value, re.I)
               for p in self.BLOCKED):
            return "refused: sensitive data"
        self.facts[key] = value
        return "saved"

    def forget(self, key):
        self.facts.pop(key, None)

    def context(self):
        return {"summary": self.summary.strip(),
                "recent": self.turns, "facts": self.facts}

m = Memory()
for i in range(6):
    m.add_turn("user", f"message number {i} about my loan")
print(m.remember("language", "French", user_asked=True))
print(m.remember("card", "4111111111111111",
                 user_asked=True))
print(m.remember("mood", "angry today", user_asked=False))
print(m.context())
