# Agent wallet controls

Independent layers; none trusts the model's text.

1. **Input**: token names, memos, pair labels, web pages and messages are untrusted data, kept out of instructions. Phrase filters are a detector at most.
2. **Intent**: the model proposes a typed intent (chain, action, token, amount, recipient). Code builds the transaction; the model never supplies raw calldata or an address copied from content.
3. **Policy**: allowlists for chain id, contract, selector and recipient; per-transaction, rolling and daily limits in the asset and in a priced value (fail closed on a stale price); bounded approvals, revoked after use.
4. **Reservation**: reserve limit and nonce in one transaction before signing; release on proven failure only.
5. **Simulation**: simulate from the sending address; a non-reverting call is not proof of the outcome. Compare the expected output, and still encode `minOut` and `deadline` on chain.
6. **Signing**: a separate signer or smart-account session key with scope and expiry; keys from a secret manager, not the prompt, repository or logs. A dedicated hot wallet with only session funds, never a treasury.
7. **Submission**: protected or private submission where front-running matters (check the endpoint's current docs). After a timeout, look up the hash and nonce before resending; replace with the same nonce, do not create a second transaction.
8. **Halt**: stop on drawdown, repeated failures, stale data, unexpected balance change or invalid state; resuming needs a person. A manual kill switch revokes signing.
9. **Audit log**: every intent, decision and reason, refusals included, without secrets.

Human approval per transaction is the default until the user explicitly sets an autonomous policy with limits.
