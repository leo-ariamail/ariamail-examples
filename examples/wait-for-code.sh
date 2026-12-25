#!/bin/sh
# Create an inbox via Ariamail MCP, then wait for a one-time code.
# Usage: ARIAMAIL_API_KEY=... sh wait-for-code.sh
# Free key at https://ariamail.dev (4,000 received messages free).

curl -s https://ariamail.dev/mcp \
  -H "Authorization: Bearer $ARIAMAIL_API_KEY" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"create_inbox","arguments":{}}}'

# Then, with the inbox_id from the response:
# curl -s https://ariamail.dev/mcp \
#   -H "Authorization: Bearer $ARIAMAIL_API_KEY" \
#   -H "Content-Type: application/json" \
#   -H "Accept: application/json, text/event-stream" \
#   -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"wait_for_code","arguments":{"inbox_id":"<inbox_id>"}}}'
