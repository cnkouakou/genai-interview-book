# Q45: a small MCP server with one tool and one resource.
# Setup:  pip install "mcp>=2"
# Run:    python q045_mcp_server.py   (stdio transport)
# Then add it to any MCP-capable app or test client.
from mcp.server.mcpserver import MCPServer

server = MCPServer("bank-faq")

FEES = {"gold": 95.0, "classic": 0.0, "platinum": 450.0}

@server.tool()
def get_card_fee(card: str) -> str:
    """Get the annual fee for a card type.

    Use when the user asks what a card costs per year.
    card: one of gold, classic, platinum.
    """
    card = card.strip().lower()
    if card not in FEES:
        return f"Unknown card '{card}'. Options: " \
               + ", ".join(FEES)
    return f"The {card} card fee is ${FEES[card]:.2f}/year."

@server.resource("policy://fees",
                 mime_type="text/markdown")
def fee_policy() -> str:
    """The full fee policy, as Markdown."""
    lines = ["# Card fees", ""]
    lines += [f"- {k.title()}: ${v:.2f}"
              for k, v in FEES.items()]
    return "\n".join(lines)

if __name__ == "__main__":
    server.run()   # stdio; or run("streamable-http")
