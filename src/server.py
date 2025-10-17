from __future__ import annotations

"""
Entry point for the MCP server.

- Uses Python MCP SDK (mcp) with FastMCP to expose:
  - Tool: add(x: float, y: float) -> float
  - Tool: help() -> HelpResponse
  - Prompt: greeting(name: str = "World")
  - Resource: greeting-overview

Run locally:
  uv run python src/server.py

Configuration:
  FastMCP can be configured via initialization parameters (see main() function)
  or environment variables:
    FASTMCP_LOG_LEVEL=DEBUG
    FASTMCP_MASK_ERROR_DETAILS=True
    FASTMCP_RESOURCE_PREFIX_FORMAT=protocol
    FASTMCP_INCLUDE_FASTMCP_META=False
"""

from fastmcp import FastMCP
from mcp.types import ToolAnnotations
from typing import Annotated
from pydantic import BaseModel, Field

# Import business logic from dedicated modules
from tools.add import add as add_impl
from tools.help import get_help, HelpResponse
from prompt.greeting import greeting as greeting_impl
from resources.greeting_overview import build_greeting_overview


def main() -> None:
    mcp = FastMCP(
        name="python-mcp-server",
        instructions="""
This server provides sample MCP tools, prompts, and resources.

Available features:
- add: Adds two numbers together
- help: Returns information about all available features
- greeting: Provides conversation examples for greetings
- greeting-overview: Documentation resource for the greeting prompt

Use the 'help' tool to get detailed information about all available features.
        """,
        on_duplicate_tools="warn",
        on_duplicate_resources="warn",
        on_duplicate_prompts="warn",
        include_fastmcp_meta=True,
        mask_error_details=False,
        resource_prefix_format="path",
    )

    # ========== Tools ==========
    @mcp.tool(
        name="add",
        title="Addition Tool",
        description="Returns the sum of arguments x and y",
        tags={"math", "calculator", "basic"},
        annotations=ToolAnnotations(
            title="Numeric Addition",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
        output_schema=None,
        exclude_args=[],
        meta={"version": "1.0", "author": "system"},
        enabled=True,
    )
    def add_tool(
        x: Annotated[float, Field(description="Operand X")],
        y: Annotated[float, Field(description="Operand Y")]
        ) -> float:
        return add_impl(x, y)

    @mcp.tool(
        name="help",
        title="Help Tool",
        description="Returns information about available tools, prompts, and resources",
        tags={"documentation", "help", "info"},
        annotations=ToolAnnotations(
            title="Server Help",
            readOnlyHint=True,
            destructiveHint=False,
            idempotentHint=True,
            openWorldHint=False,
        ),
        output_schema=None,
        exclude_args=[],
        meta={"version": "1.0", "author": "system"},
        enabled=True,
    )
    def help_tool() -> HelpResponse:
        return get_help()

    # ========== Prompts ==========
    @mcp.prompt(
        name="greeting",
        title="Greeting Prompt",
        description="Returns conversation examples for system/user/assistant greetings",
        tags={"conversation", "greeting", "example"},
        meta={"version": "1.0", "author": "system", "category": "sample"},
        enabled=True,
    )
    def greeting_prompt(name: str = "World"):
        return greeting_impl(name=name)

    # ========== Resources ==========
    @mcp.resource(
        uri="local://samples/greeting-overview",
        name="greeting-overview",
        title="Greeting Prompt Overview",
        description="Sample resource explaining how to use greeting prompts",
        mime_type="text/plain",
        annotations={
            "readOnlyHint": True,
            "idempotentHint": True,
            "audience": ["user", "assistant"],
            "priority": 0.8,
        },
        tags={"documentation", "sample", "greeting"},
        meta={"version": "1.0", "author": "system", "format": "text"},
        enabled=True,
    )
    def greeting_overview_resource():
        return build_greeting_overview()

    # Start the MCP server
    # Default: stdio transport for Claude Desktop and other MCP clients
    mcp.run()

    # Alternative: HTTP transport for web-based clients
    # mcp.run(
    #     transport="http",        # Transport protocol: "stdio" (default) or "http"
    #     host="127.0.0.1",        # Host to bind to (HTTP only)
    #     port=8000,               # Port number (HTTP only)
    #     log_level="INFO",        # Log level: "DEBUG", "INFO", "WARNING", "ERROR"
    # )


if __name__ == "__main__":
    main()
