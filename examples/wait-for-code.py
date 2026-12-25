"""Create an inbox via Ariamail MCP and wait for a one-time code.

Usage: ARIAMAIL_API_KEY=... python wait-for-code.py
Get a free key at https://ariamail.dev (4,000 received messages free).
"""
import json
import os
import urllib.request

API_KEY = os.environ["ARIAMAIL_API_KEY"]
ENDPOINT = "https://ariamail.dev/mcp"


def call_tool(name, arguments):
    payload = json.dumps({
        "jsonrpc": "2.0", "id": 1, "method": "tools/call",
        "params": {"name": name, "arguments": arguments},
    }).encode()
    req = urllib.request.Request(ENDPOINT, data=payload, headers={
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Authorization": f"Bearer {API_KEY}",
    })
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


inbox = call_tool("create_inbox", {})
print("Inbox:", inbox)

# Point your signup flow at the inbox address, then:
code = call_tool("wait_for_code", {"inbox_id": "<inbox_id from above>"})
print("Code:", code)
