# Demo MCP Server

A demonstration Model Context Protocol (MCP) server built with FastMCP that provides a simple dice rolling tool.

## Overview

This project implements a basic MCP server that exposes a dice rolling functionality through the Model Context Protocol. The server can be accessed via HTTP transport.

## Code Structure (main.py)

### Imports
```python
from fastmcp import FastMCP
import random
```
- **FastMCP**: The main framework class for creating MCP servers with minimal boilerplate
- **random**: Python's built-in random number generator module used for simulating dice rolls

### Server Initialization
```python
mcp = FastMCP('demo-server')
```
Creates an instance of the FastMCP server with the name 'demo-server'. This name identifies the server in the MCP ecosystem.

### Tool Definition
```python
@mcp.tool
def roll_dice(n_dice: int = 1):
    '''roll the n_dice 6-sided dice and return result'''
    return [random.randint(1, 6) for _ in range(n_dice)]
```

**Purpose**: Defines a tool that simulates rolling one or more 6-sided dice.

**Parameters**:
- `n_dice` (int, default=1): The number of dice to roll

**Returns**: A list of integers, where each integer represents the result of rolling one die (values between 1 and 6)

**Implementation Details**:
- Uses the `@mcp.tool` decorator to register the function as an MCP tool
- Employs list comprehension with `random.randint(1, 6)` to generate random values
- Each die roll is independent and produces a value from 1 to 6 (inclusive)

### Server Execution
```python
if __name__ == "__main__":
    # mcp.run()
    mcp.run(transport="http", host="0.0.0.0", port=8000)
```

**Purpose**: Starts the MCP server when the script is run directly.

**Configuration**:
- **transport="http"**: Uses HTTP as the communication protocol (alternative would be stdio)
- **host="0.0.0.0"**: Binds to all available network interfaces, making the server accessible from any IP address
- **port=8000**: Listens on port 8000 for incoming HTTP requests

**Note**: The commented line `# mcp.run()` shows the default way to run the server (using stdio transport).

## Usage

### Running the Server
```bash
python main.py
```

The server will start on `http://0.0.0.0:8000` and expose the `roll_dice` tool through the MCP protocol.

### Example Tool Call
Once the server is running, MCP clients can call the `roll_dice` tool:
- Roll 1 die (default): `roll_dice()`
- Roll 3 dice: `roll_dice(n_dice=3)`

Example output for rolling 3 dice: `[4, 2, 6]`

## Dependencies

- **fastmcp**: Framework for building MCP servers
- **random**: Standard Python library (no installation needed)

See `pyproject.toml` for complete dependency information.

## Project Files

- **main.py**: Main server implementation
- **pyproject.toml**: Project configuration and dependencies
- **uv.lock**: Dependency lock file for reproducible builds
- **.python-version**: Specifies the Python version for the project

## License

This is a demonstration project for learning MCP server development.
