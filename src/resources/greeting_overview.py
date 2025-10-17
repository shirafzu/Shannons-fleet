"""Greeting resource implementation.

Provides a static resource explaining how to use the greeting prompt.
"""
from __future__ import annotations


def build_greeting_overview():
    text = (
        "# Greeting Sample\n\n"
        "This resource demonstrates simple steps for using the `greeting` prompt "
        "on the MCP client side.\n\n"
        "1. Call the `greeting` prompt and specify the `name` parameter as desired.\n"
        "2. Use the returned system / user / assistant messages as input to the model.\n\n"
        "````\n"
        "Example: name='Alice'\n"
        "system: You are a polite assistant who greets people.\n"
        "user  : Please greet Alice briefly.\n"
        "assistant: Hello, Alice. It's nice to meet you!\n"
        "````\n\n"
        "This sample is part of a minimal configuration using uv + FastMCP."
    )

    return {
        "contents": [
            {
                "type": "text",
                "text": text,
            }
        ],
        "mimeType": "text/markdown; charset=utf-8",
    }

