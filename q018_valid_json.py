# Q18: get valid JSON, check it, and retry with the error.
# Setup:  pip install pydantic
import json
from pydantic import BaseModel, Field, ValidationError

class Ticket(BaseModel):
    category: str = Field(pattern="^(billing|access|other)$")
    urgency: int = Field(ge=1, le=5)
    summary: str = Field(max_length=120)

# A fake model that fails twice, then answers correctly.
# Replace it with a real API call.
REPLIES = iter([
    'Sure! Here is the JSON: {"category": "billing"}',
    '{"category": "billing", "urgency": 9, "summary": "x"}',
    '{"category": "billing", "urgency": 4, '
    '"summary": "Customer was charged twice."}',
])

def call_model(messages):
    return next(REPLIES)

def extract_json(text):
    start, end = text.find("{"), text.rfind("}")
    return text[start:end + 1] if start != -1 else text

def get_ticket(message, max_tries=3):
    messages = [
        {"role": "system", "content":
         "Reply with JSON only, matching this schema: "
         + json.dumps(Ticket.model_json_schema())},
        {"role": "user", "content": message}]
    for attempt in range(1, max_tries + 1):
        raw = call_model(messages)
        try:
            return Ticket.model_validate_json(
                extract_json(raw)), attempt
        except ValidationError as err:
            # Show the model its own mistake and ask again
            messages += [
                {"role": "assistant", "content": raw},
                {"role": "user", "content":
                 f"Invalid JSON: {err.errors()[0]['msg']}. "
                 "Reply again with corrected JSON only."}]
    raise RuntimeError("No valid JSON; send to fallback")

ticket, tries = get_ticket("You charged my card twice!")
print(f"valid after {tries} tries:", ticket.model_dump())
