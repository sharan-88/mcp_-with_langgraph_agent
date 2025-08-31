from mcp.server.fastmcp import FastMCP
from typing import Any
import httpx
import math


mcp = FastMCP("math")

@mcp.tool()
def calculate_square_root(number: float) -> float:
    """Calculate the square root of a number."""
    if number < 0:
        raise ValueError("Cannot calculate the square root of a negative number.")
    return math.sqrt(number)
@mcp.tool()
def calculate_factorial(number: int) -> int:
    """Calculate the factorial of a number."""
    if number < 0:
        raise ValueError("Cannot calculate the factorial of a negative number.")
    if number == 0 or number == 1:
        return 1
    result = 1
    for i in range(2, number + 1):
        result *= i
    return result

if __name__ == "__main__":
    mcp.run(transport="stdio")
