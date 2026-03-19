# SwarmPermit

SwarmPermit is a hackathon MVP for MetaMask's `Best Use of Delegations` sponsor track.

It is intentionally opinionated:

- one human approval becomes a live delegation tree
- every child agent receives narrower authority than its parent
- branch revocation is part of the core demo, not a footnote

This is a stronger fit for the track than a generic AI wallet assistant because the product exists to show why delegations are the correct primitive for autonomous agents.

## The winning angle

Autonomous agents currently force a bad tradeoff:

- spam the user with wallet popups
- or give the agent a hot wallet and hope nothing goes wrong

SwarmPermit removes that tradeoff with MetaMask's delegation stack:

- `ERC-7715` requests a bounded permission bundle for a session account
- the session account creates a root smart-account delegation
- the orchestrator creates `redelegations` for narrower specialist agents
- a sentinel can revoke only the risky branch without killing the whole swarm

## Demo story

The user gives SwarmPermit a simple mission:

`Keep my autonomous research swarm online for 72 hours under fixed ETH and USDC budgets.`

Then the demo shows:

1. a private operator proof
2. the root MetaMask permission request
3. a visible delegation tree
4. bounded execution by specialist agents
5. instant vendor-branch revocation

## Why judges should care

- It uses MetaMask delegations as the actual product, not plumbing.
- It shows both wallet-native authorization and smart-account redelegation.
- It makes safety legible: budgets, time windows, allowlists, and kill switches.
- It is demo-friendly in under 60 seconds.

## Run

```bash
cd /Users/danny/Documents/New\ project/metamask_swarm_permit
python3 server.py
```

Then open the URL printed by the server.

The app prefers `8772`, then falls back to `8872` or `8972` if that port is already in use.

## Architecture

The intended production stack is:

- frontend -> Next.js + Tailwind
- backend -> FastAPI
- wallet layer -> MetaMask Smart Accounts Kit `0.3.0`

This workspace does not have Node.js installed, so the MVP is implemented as:

- zero-dependency Python server
- static frontend
- deterministic execution data so the demo never breaks

## Repo layout

- `server.py` -> local API server and demo actions
- `data.py` -> strategy model, payloads, and execution traces
- `static/index.html` -> dashboard shell
- `static/app.js` -> rendering and action handlers
- `static/styles.css` -> visual system
- `SUBMISSION_PACKAGE.md` -> pitch, demo script, and submission-ready copy

## Real vs simulated

Real:

- MetaMask delegation architecture
- ERC-7715 permission bundle design
- redelegation, caveats, and revocation model
- supported network framing for Linea / Base / Ethereum family chains

Simulated:

- vendor discovery
- ZK proof output
- transaction hashes and receipts

That split is deliberate. The sponsor track rewards the delegation pattern itself, and deterministic simulation keeps the demo stable.

## Official MetaMask references used

- [Smart Accounts Kit overview](https://metamask.io/developer/delegation-toolkit)
- [Supported networks](https://docs.metamask.io/smart-accounts-kit/get-started/supported-networks/)
- [Supported Advanced Permissions](https://docs.metamask.io/smart-accounts-kit/get-started/supported-advanced-permissions/)
- [Execute on a smart account's behalf](https://docs.metamask.io/smart-accounts-kit/guides/delegation/execute-on-smart-accounts-behalf/)
- [Create a redelegation](https://docs.metamask.io/smart-accounts-kit/guides/delegation/create-redelegation/)
- [Constrain a delegation scope](https://docs.metamask.io/smart-accounts-kit/guides/delegation/use-delegation-scopes/constrain-scope/)
- [Use native token permissions](https://docs.metamask.io/smart-accounts-kit/guides/advanced-permissions/use-permissions/native-token/)
- [Use with OpenClaw](https://docs.metamask.io/smart-accounts-kit/get-started/use-with-openclaw/)
- [Self-custody in the era of AI agents](https://metamask.io/news/self-custody-in-the-era-of-agents)
