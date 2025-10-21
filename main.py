from fastmcp import FastMCP
import random

mcp = FastMCP('demo-server')

@mcp.tool
def roll_dice(n_dice: int = 1):
    '''roll the n_dice 6-sided dice and return result'''
    return [random.randint(1, 6) for _ in range(n_dice)]


if __name__ == "__main__":
    # mcp.run()
    mcp.run(transport="http", host="0.0.0.0", port=8000)