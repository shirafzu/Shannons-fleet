from __future__ import annotations

"""Help tool implementation.

Provides information about available tools, prompts, and resources.
"""

from pydantic import BaseModel, Field


class ToolInfo(BaseModel):
    """Information about a single tool."""
    name: str = Field(description="Tool name")
    description: str = Field(description="Tool description")
    parameters: str = Field(description="Tool parameters")


class PromptInfo(BaseModel):
    """Information about a single prompt."""
    name: str = Field(description="Prompt name")
    description: str = Field(description="Prompt description")
    parameters: str = Field(description="Prompt parameters")


class ResourceInfo(BaseModel):
    """Information about a single resource."""
    name: str = Field(description="Resource name")
    uri: str = Field(description="Resource URI")
    description: str = Field(description="Resource description")


class HelpResponse(BaseModel):
    """Complete help information for the MCP server."""
    server_name: str = Field(description="Server name")
    tools: list[ToolInfo] = Field(description="Available tools")
    prompts: list[PromptInfo] = Field(description="Available prompts")
    resources: list[ResourceInfo] = Field(description="Available resources")


def get_help() -> HelpResponse:
    """Return information about all available MCP features.

    Returns:
        HelpResponse: Complete help information including tools, prompts, and resources
    """
    return HelpResponse(
        server_name="python-mcp-server",
        tools=[
            ToolInfo(
                name="add",
                description="Returns the sum of arguments x and y",
                parameters="x: float (Operand X), y: float (Operand Y)"
            ),
            ToolInfo(
                name="help",
                description="Returns information about available tools, prompts, and resources",
                parameters="(no parameters)"
            ),
        ],
        prompts=[
            PromptInfo(
                name="greeting",
                description="Returns conversation examples for system/user/assistant greetings",
                parameters="name: str (default: 'World')"
            ),
        ],
        resources=[
            ResourceInfo(
                name="greeting-overview",
                uri="local://samples/greeting-overview",
                description="Sample resource explaining how to use greeting prompts"
            ),
        ],
    )
