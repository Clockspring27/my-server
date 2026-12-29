from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
app = MCPServer("shop")

@app.tool()
def get_total(price: float, quantity: int) -> float:
    """Total cost of an order."""
    if price < 0 or quantity < 0:
        raise ToolError("price and quantity must not be negative")
    return price * quantity

app.run()
