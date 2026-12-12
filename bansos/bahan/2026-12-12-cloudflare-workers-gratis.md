# Cloudflare Workers Free
Verified 2026-12-12 at official https://developers.cloudflare.com/workers/platform/pricing and /workers/platform/limits/ and /workers/get-started/dashboard
- Free plan by default: 100,000 requests/day, 10 ms CPU/invocation, static assets free unlimited
- Limits: 100 Workers, 128 MB memory, 50 subrequests/request, 5 Cron Triggers/account
- Daily limit resets midnight UTC; exceeding returns Error 1027 (fail open bypass / fail closed)
- KV free: 100k reads/day, 1k writes/day, 1 GB stored; D1 free: 5M rows read/day, 100k rows written/day, 5 GB total, 10 databases
- Paid: minimum $5/month, 10M requests/month included
- Steps: create Cloudflare account, dashboard Workers & Pages, Create application, template/import repo, Deploy, preview workers.dev
- Catch: 10 ms CPU is tight for heavy auth/SSR/large parsing (official: typical 2.2 ms, heavy 10-20 ms); not a VPS
