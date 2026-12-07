import os
from anthropic import Anthropic

client = Anthropic(
    # This is the default and can be omitted
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    base_url=os.getenv("ANTHROPIC_BASE_URL")
)

message = client.messages.create(
    max_tokens=500,
    messages=[
        {
            "role": "user",
            "content": "Hello, Claude",
        }
    ],
    model="kodekloud/claude-haiku-lite",
)

for block in message.content:
    if block.type == "text":
        print(block.text)