from mcp.server.fastmcp import FastMCP

# Initialize the MCP Server
mcp = FastMCP("Calculator")

# Define a tool for addition
@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b

# Define a tool for multiplication
@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b

@mcp.tool()
def subtract(a:float ,b:float) ->float:
    """Subtract two numbers together. """
    return a-b

@mcp.tool()
def divide(a:float,b:float)->float:
    """Divide both the numbers and return the quotient."""
    return a/b
if __name__ == "__main__":
    # This is the "stdio" transport format
    mcp.run()