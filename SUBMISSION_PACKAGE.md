# SwarmPermit Submission Package

## 1. Track breakdown

Explicitly, MetaMask is asking for projects that use the Delegation Framework as the core authorization and coordination pattern.

Implicitly, the track rewards:

- wallet-native permissions instead of custom auth hacks
- delegation trees and subdelegations instead of one giant session key
- time windows, budgets, and revocation that make agents feel safe
- a demo where judges immediately understand why MetaMask is essential

The strongest demo is not "AI assistant with wallet." It is "one approval creates a live, revocable tree of machine authority."

## 2. Winning idea

**SwarmPermit**

A delegation-native control plane where one MetaMask approval becomes a revocable tree of sub-agent permissions.

## 3. Product definition

Problem:

Autonomous agents need the ability to pay for actions, but users should never have to choose between endless popups and handing over a hot wallet.

Solution:

SwarmPermit lets a user approve a bounded permission bundle for a session account. That session account creates a root delegation for an orchestrator smart account, which redelegates smaller slices of authority to specialist agents like infra, vendor, and sentinel agents.

Why it wins this track:

- MetaMask delegations are the product, not hidden plumbing.
- It uses `ERC-7715`, redelegations, caveats, and revocation in one flow.
- It makes agent coordination visually legible and sponsor-aligned.

## 4. MVP scope

User flow:

1. The user sets a mission: keep an autonomous research swarm online for 72 hours under fixed ETH and USDC budgets.
2. The user verifies a private operator proof.
3. The user approves the root MetaMask permission bundle.
4. The orchestrator creates narrower subdelegations for infra, vendor spend, and security.
5. The swarm executes the mission and records the trace.
6. The user revokes the vendor branch to prove containment.

Core features:

- mission-to-policy translation
- ERC-7715 permission preview
- delegation tree visualization
- deterministic execution trace
- branch-level revocation
- submission-ready pitch assets

Simulated:

- ZK proof output
- vendor discovery
- receipts and tx hashes

Real:

- MetaMask permission model
- redelegation logic
- scope and caveat design

## 5. Architecture

Frontend:

- Production target: Next.js + Tailwind
- MVP here: static frontend for demo stability

Backend:

- Production target: FastAPI
- MVP here: zero-dependency Python HTTP server

Integrations:

- MetaMask Smart Accounts Kit `0.3.0`
- `ERC-7715` Advanced Permissions
- delegation, redelegation, scopes, caveats, and revocation

Data flow:

1. User intent becomes a policy envelope.
2. The policy becomes an `ERC-7715` request for a session account.
3. The session account creates the root delegation.
4. The orchestrator redelegates narrower authority to specialist agents.
5. Execution writes a trace and remaining-budget summary.

## 6. Code structure

- `metamask_swarm_permit/server.py`
- `metamask_swarm_permit/data.py`
- `metamask_swarm_permit/static/index.html`
- `metamask_swarm_permit/static/app.js`
- `metamask_swarm_permit/static/styles.css`
- `metamask_swarm_permit/README.md`
- `metamask_swarm_permit/SUBMISSION_PACKAGE.md`

## 7. Demo flow

60-second flow:

1. Open the mission dashboard and say: "This is what autonomous self-custody should look like."
2. Click `Verify ZK Proof` and explain that the operator role is proven privately.
3. Click `Authorize Swarm` and point at the ERC-7715 permission bundle.
4. Point at the delegation tree and say: "Every child branch is weaker than its parent."
5. Click `Run Mission` and narrate the infra spend, vendor spend, and sentinel verification.
6. End on the remaining budget and say: "No hot wallet, no repeated popups, no blanket authority."
7. Optional closer: click `Revoke Vendor Branch` and show the branch turn red instantly.

What makes it memorable:

- the delegation tree is visible
- safety is concrete
- the sponsor primitive is obvious

## 8. Submission content

### Project description

SwarmPermit is a delegation-native wallet for autonomous agent teams. A human approves one bounded MetaMask permission bundle, a lead smart account turns that into narrower subdelegations for specialist agents, and the swarm executes within hard limits. The product makes authorization legible, revocation instant, and autonomous execution safe enough to demo without hand-waving.

### One-line pitch

No hot wallets for agents: one MetaMask approval becomes a revocable tree of sub-agent permissions.

### 60-second pitch

Today, autonomous agents are forced into a bad tradeoff: either they spam the user with wallet popups or they get a dangerous hot wallet. SwarmPermit uses MetaMask delegations to remove that tradeoff. The user grants a bounded ERC-7715 permission set to a session account, the orchestrator smart account redelegates smaller slices of authority to infra, vendor, and security agents, and every action stays inside budgets, time windows, and allowlists. If one branch looks risky, the sentinel can revoke only that branch without shutting down the entire swarm. This is exactly what agentic self-custody should look like.

### Demo script

- "Agents need money, but they should never get your whole wallet."
- "Here I privately prove I'm allowed to manage this swarm budget."
- "Here MetaMask grants only the permissions this mission needs."
- "Now the orchestrator splits authority into smaller branches for infra, vendor spend, and security."
- "The swarm executes inside those limits, and the sentinel verifies every step."
- "If a branch turns risky, I revoke only that branch. The rest of the swarm survives."

### README-ready summary

SwarmPermit is built for MetaMask's delegation track. It demonstrates wallet-native `ERC-7715` permissions, root smart-account delegation, redelegation for multi-agent coordination, timestamp-style constraints, and branch-level revocation in a single demo-safe mission. The MVP is deterministic so the demo does not break, but the architecture maps directly to MetaMask Smart Accounts Kit `0.3.0`.
