from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
app = MCPServer("shop")

@app.tool()
def get_total(price: float, quantity: int) -> float:
    """Total cost of an order."""
    return price * quantity

app.run()
