---
name: contracts-and-wallets
description: "Use when writing or reviewing Solidity for an AMM, pool or vault, handling on-chain token amounts in a bot, dashboard or service, hashing for Ethereum in JavaScript or TypeScript (wrong selector, topic, signature, storage slot or address), or giving an AI agent or bot a wallet that can sign, approve or send transactions, even a small one. Covers reentrancy, share inflation, price oracle manipulation, slippage and deadlines, admin controls, token decimals, Keccak-256 versus SHA3, spend limits, pre-send simulation, circuit breakers, MEV and key isolation. Not for reading prediction-market or basket data or risk review of a market workflow (`markets-and-trading`), general agent harness permissions (`agent-harnesses`), or a full professional audit."
---

# Contracts and Wallets

One idea: **assume every external value and caller is adversarial, and put each money limit where neither the model nor the attacker can talk it away.**

> **Kind:** procedure, model-invoked. **Role:** engineer and reviewer. Not a security audit and not financial advice: contracts holding real value need an independent audit.

## Safety gates

- Deploying, signing, sending, approving and using mainnet funds need the user's explicit authorization each time; work on a local chain, fork or testnet first.
- Never ask for, print, log or commit a private key or seed phrase.
- Attack reproductions run only against the user's own code on a local or forked chain.

## 1. Map value and trust

List who can move funds, every external call, every price or token input, every privileged role and the chain id.

Done when: each entry point that moves value is listed with its trust assumption.

## 2. Contracts: review by class

Check effects before interactions and reentrancy guards; accounting that a direct token transfer cannot move; first-depositor share rounding; fee-on-transfer and rebasing tokens; manipulation-resistant prices; caller-set minimum output and deadline; full-precision math and rounding direction; access control, pause and upgrade paths. Use audited libraries. Read [references/amm-and-vaults.md](references/amm-and-vaults.md) when reviewing or writing pool, vault or swap code.

Done when: each class has a finding or a stated reason it does not apply, and a test that would fail if the defence were removed.

## 3. Amounts and hashes

Query `decimals()` per chain and token, keep raw integers, convert only at the edges. Use Keccak-256, never SHA3-256. Read [references/amounts-and-hashing.md](references/amounts-and-hashing.md) when code converts token units or hashes Ethereum data.

Done when: a known vector or a cross-library comparison passes.

## 4. Agents and bots that can send

Enforce outside the model: allowlisted chains, contracts, functions and recipients; per-transaction and rolling limits reserved atomically; bounded approvals; mandatory minimum output enforced on chain; simulation; halt conditions; a wallet holding only session funds. Read [references/agent-wallet-controls.md](references/agent-wallet-controls.md) before a bot gets signing ability or when reviewing one.

Done when: a test shows an injected or oversized request refused by the policy layer, with no model involved in the decision.

## 5. Verify

Run the compiler, unit, fuzz and invariant tests and static analysis the project has; report each tool run and its result, and what was not run. Installing tools needs approval.

Done when: the report lists findings by severity and states it is not an audit.

## Gotchas

- Simulation shows one state; the chain can move before inclusion. Only an on-chain check (minimum output, deadline) protects the trade.
- A deadline computed inside the contract from the current block time protects nothing: the caller must pass it.
- Daily limits checked then recorded lose to two concurrent requests.
- An unlimited token approval is unlimited spend, whatever the transaction limit says.
- Filtering injection phrases from on-chain text does not work as a boundary; the policy layer must hold even if the model is fully persuaded.
- Same symbol, different decimals across chains and bridged versions.

## Quick Decision Checklist

- [ ] No key in code, logs or chat
- [ ] Testnet or fork before mainnet; each send authorized
- [ ] Limits enforced outside the model, atomically
- [ ] On-chain minimum output and caller deadline
- [ ] Decimals queried, Keccak verified
- [ ] "Not an audit" stated

Sources: [references/sources.md](references/sources.md), read when auditing where a rule came from.
