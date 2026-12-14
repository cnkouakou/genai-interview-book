# Q44: what MCP looks like on the wire. MCP uses
# JSON-RPC 2.0 messages between a client (inside the AI
# app) and a server (which offers tools and data).
# Runs with plain Python: it only prints the messages.
import json

initialize = {
    "jsonrpc": "2.0", "id": 1, "method": "initialize",
    "params": {"protocolVersion": "2025-06-18",
               "capabilities": {},
               "clientInfo": {"name": "my-app",
                              "version": "1.0"}}}

list_tools = {"jsonrpc": "2.0", "id": 2,
              "method": "tools/list"}

list_tools_reply = {
    "jsonrpc": "2.0", "id": 2,
    "result": {"tools": [{
        "name": "get_exchange_rate",
        "description": "Get today's rate between two "
                       "currencies.",
        "inputSchema": {
            "type": "object",
            "properties": {"base": {"type": "string"},
                           "quote": {"type": "string"}},
            "required": ["base", "quote"]}}]}}

call_tool = {
    "jsonrpc": "2.0", "id": 3, "method": "tools/call",
    "params": {"name": "get_exchange_rate",
               "arguments": {"base": "USD", "quote": "XOF"}}}

call_tool_reply = {
    "jsonrpc": "2.0", "id": 3,
    "result": {"content": [{"type": "text",
                            "text": "1 USD = 600 XOF"}],
               "isError": False}}

for msg in (initialize, list_tools, list_tools_reply,
            call_tool, call_tool_reply):
    print(json.dumps(msg))
