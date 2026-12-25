# Ariamail examples

Receive-only email inboxes for AI agents. One MCP call mints a real mailbox;
messages arrive parsed, one-time codes are extracted, and a signed webhook
or SSE stream wakes your agent. No send path — by design.

**No subscription. Pay only for usage. 4,000 received messages free at signup.**

## MCP config (Cursor, Claude, any MCP client)

```json
{
  "mcpServers": {
    "ariamail": {
      "url": "https://ariamail.dev/mcp",
      "headers": { "Authorization": "Bearer <your-api-key>" }
    }
  }
}
```

## Tools

`create_inbox` · `list_inboxes` · `list_messages` · `get_message` ·
`list_threads` · `wait_for_code` · `list_logs`

## Quickstart

1. Get a free key at https://ariamail.dev
2. Add the config above to your MCP client.
3. Ask your agent to create an inbox and `wait_for_code` on it.

Minimal curl / Node / Python examples in [`examples/`](examples/).
Docs: https://ariamail.dev/docs

## Why receive-only?

Agents mostly need to *receive*: signup confirmations, one-time codes,
receipts, replies. Ariamail does exactly that — parsed messages, threads,
attachments, OTP extraction, signed webhooks, smart labels — with no send
path to abuse, and pricing per received message instead of a subscription.
