# Demo MCP Server

A demonstration Model Context Protocol (MCP) server built with FastMCP that provides a simple dice rolling tool.

## Overview

This project implements a basic MCP server that exposes a dice rolling functionality through the Model Context Protocol. The server can run over HTTP transport and provides a RESTful interface for AI assistants and other clients to interact with.

## Features

- **Dice Rolling Tool**: Roll one or more 6-sided dice and get random results
- **HTTP Transport**: Runs as an HTTP server accessible at `http://0.0.0.0:8000`
- **FastMCP Framework**: Built using the FastMCP library for easy MCP server development

## Installation

### Prerequisites

- Python 3.x
- uv (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd demo-mcp-server
```

2. Install dependencies using uv:
```bash
uv sync
```

## Usage

### Running the Server

Start the MCP server with HTTP transport:

```bash
python main.py
```

The server will start on `http://0.0.0.0:8000` and be accessible from any network interface.

### Available Tools

#### `roll_dice`

Roll one or more 6-sided dice and return the results.

**Parameters:**
- `n_dice` (int, optional): Number of dice to roll. Default is 1.

**Returns:**
- List of integers representing the dice roll results (each value between 1-6)

**Example:**
```python
# Roll 1 die (default)
result = roll_dice()  # e.g., [4]

# Roll 3 dice
result = roll_dice(n_dice=3)  # e.g., [2, 5, 6]
```

## Project Structure

```
demo-mcp-server/
├── main.py           # Main server implementation
├── pyproject.toml    # Project configuration and dependencies
├── uv.lock          # Locked dependencies
├── README.md        # This file
└── .python-version  # Python version specification
```

## Technical Details

### Server Configuration

- **Server Name**: `demo-server`
- **Transport Protocol**: HTTP
- **Host**: `0.0.0.0` (accessible from all network interfaces)
- **Port**: `8000`

### Implementation

The server is implemented using the FastMCP framework, which provides a simple decorator-based approach to defining MCP tools:

```python
from fastmcp import FastMCP
import random

mcp = FastMCP('demo-server')

@mcp.tool
def roll_dice(n_dice: int = 1):
    '''roll the n_dice 6-sided dice and return result'''
    return [random.randint(1, 6) for _ in range(n_dice)]
```

## Development

### Adding New Tools

To add new tools to the server, simply define a new function and decorate it with `@mcp.tool`:

```python
@mcp.tool
def your_tool_name(param1: type, param2: type = default):
    '''Tool description'''
    # Your implementation
    return result
```

### Changing Transport

The server currently uses HTTP transport. To use stdio transport instead, modify the `mcp.run()` call:

```python
# For stdio transport
mcp.run()

# For HTTP transport (current)
mcp.run(transport="http", host="0.0.0.0", port=8000)
```

## License

[Add your license information here]

## Contributing

[Add contribution guidelines here]

## Author

saurabh111222
