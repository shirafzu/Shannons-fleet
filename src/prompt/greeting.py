from __future__ import annotations

"""Greeting prompt implementation.

Provides a three-turn sample (system, user, assistant) that the FastMCP
prompt returns.
"""


def greeting(name: str = "World"):
    return [
        {
            "role": "system",
            "content": [
                {
                    "type": "text",
                    "text": "You are a polite assistant who greets people.",
                }
            ],
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": f"Please greet {name} briefly.",
                }
            ],
        },
        {
            "role": "assistant",
            "content": [
                {
                    "type": "text",
                    "text": f"Hello, {name}. It's nice to meet you!",
                }
            ],
        },
    ]
