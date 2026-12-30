# Invoice Chaser — Freelancer Money Tools (MCP)

8 read-only MCP tools for freelancers and small businesses, pay-per-call in
USDC on Base via x402. No subscription, no API key for buyers — an agent
attaches a signed USDC payment and gets the tool result.

## Tools & prices
| Tool | Price/call | What it does |
|---|---|---|
| latefee.calculate | $0.01 | Late fee on an overdue US invoice, state cap checked |
| latefee.check_state_cap | $0.01 | Late-fee cap a US state allows |
| invoice.draft_reminder_email | $0.02 | Day 7/14/30 reminder email draft |
| invoice.draft_demand_letter | $0.05 | Formal demand-for-payment letter |
| rate.calculate_hourly | $0.01 | Hourly rate from income target |
| invoice.calculate_total | $0.01 | Invoice total: line items, tax, discount |
| budget.plan_irregular_income | $0.02 | Budget for uneven monthly income |
| cashflow.forecast_13_week | $0.02 | 13-week cash-flow forecast |

Publisher keeps 80% of each payment (MCPize fee 20%); settlement is instant
to the publisher's Base wallet. Minimum price on MCPize is $0.01/call.

## How it works
`src/server.py` is a small streamable-HTTP MCP server (only dependency:
`requests`) that proxies
JSON-RPC to the production PayChaser MCP (https://paychaserhq.com/mcp), so
schemas, state-cap data and calculations are identical to the live server
(v1.1.0, also listed in the official MCP Registry as
com.paychaserhq/invoice-chaser).

## Run locally
```bash
PORT=8080 python3 src/server.py
curl -X POST localhost:8080/mcp -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}'
```

## Publish on MCPize (owner steps)
1. Sign in at mcpize.com (free account).
2. Push this folder to a GitHub repo (or use `npx mcpize init` / deploy CLI).
3. Import the repo in the MCPize dashboard; it reads `mcpize.yaml`.
4. Payments tab → enable x402 → paste Base wallet
   `0x73cf2b2eb72a243602e9dcda9efec6473e5c1741` (dashboard validates EIP-55
   checksum and suggests casing fix if needed) → confirm per-tool prices.
5. Test on Base Sepolia first, then switch network to `base` and publish.

Free hosting tier: 1 server. No Stripe/KYC needed for the x402 route.

Disclaimer: calculations and templates are general information, not legal advice.

> Building your own MCP server? Free submission checklist from my 4 live servers: https://boosadabhi.gumroad.com/l/rpbygn — full $39 Launch Kit (also mine): https://boosadabhi.gumroad.com/l/mbfjrb — Landing: https://mcp-launch-kit.pages.dev/
