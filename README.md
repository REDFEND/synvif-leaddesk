# LeadDesk | Lead intake, triage & human approval

**SYNVIF Studio portfolio demonstration** · n8n 2.50.16 · JavaScript · HTML/CSS

A small business can lose time sorting enquiries and drafting the same replies. LeadDesk validates incoming leads, catches duplicates, assigns priority, drafts French responses and presents them in a human-review queue. Nothing is sent automatically.

**[Open the interactive browser demo](https://redfend.github.io/synvif-leaddesk/dashboard/)** (no download required). Sample data only; approvals are local and no messages are sent. The hosted version was checked for search, approval, reload persistence and reset on 25 December 2026.

![Local approval dashboard](evidence/desktop.png)

## Run the demo

1. Download or clone this repository. Open `dashboard/index.html` in Chrome or Edge. No server, external account, API key or installation is required for the dashboard.
2. Select Atelier nord, review an urgent enquiry, edit the draft and approve it. The status is **approved, not sent**. The audit trail records local decisions. Switch to Studio rivage to inspect the separate demo queue.
3. For the actual automation, import `backend/workflow.json` into an existing n8n installation. Keep it inactive. Execute the Manual Trigger and open the final Export queue JSON node. Import its output into the dashboard.
4. From `backend`, run `node test-workflow.cjs --export` to verify the exact exported Code-node logic. Node.js is required, but no npm dependencies are needed for this test.

## Reproducible result

| Synthetic intake | Result |
| --- | ---: |
| Received | 18 |
| Drafts awaiting review | 11 |
| Rejected by validation | 5 |
| Duplicates | 2 |
| High / normal / low priority | 3 / 6 / 2 |
| Actual messages sent | 0 |

- [Actual n8n engine execution evidence](evidence/n8n-execution-proof.json): 8/8 nodes succeeded on the official n8n 2.50.16 runtime on 24 December 2026. The exported queue matched the checked fixture exactly.
- [Exact Code-node test results](evidence/test-green.log): 14/14 checks passed. This is separate from the n8n engine run.
- [Previous local Chrome verification](evidence/browser-verification.json): 35/35 controls, desktop/mobile layout, no page HTTP(S) requests during local-file testing. [Mobile preview](evidence/mobile.png).

## Architecture

`backend/workflow.json` contains Manual Trigger, intake, validation/normalization, tenant-scoped deduplication, priority classification, reply drafting, simulated manager queue and export. The fixture uses fictitious data and reserved .invalid addresses. `dashboard/` consumes the structured JSON, supports filtering, editing, local approval/rejection and audit export.

## Boundaries

Independent AI-assisted portfolio demo, not a commissioned client project. Deterministic French rules, no AI service, live CRM/email, paid API, credentials, or network sends. The tenant selector demonstrates logical data scoping, not production authentication or isolation. Browser review is local only. Production deployment would require API integration, trusted authentication, persistence, approval controls and monitoring.
