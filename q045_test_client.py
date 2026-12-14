# Companion to Q45: test the server in-process.
# Setup:  pip install "mcp>=2"
import asyncio
from mcp import Client
from q045_mcp_server import server

async def main():
    async with Client(server) as client:
        tools = await client.list_tools()
        print("tools:", [t.name for t in tools.tools])
        result = await client.call_tool("get_card_fee",
                                        {"card": "Gold"})
        print("call:", result.content[0].text)
        doc = await client.read_resource("policy://fees")
        print("resource:\n" + doc.contents[0].text)

asyncio.run(main())
