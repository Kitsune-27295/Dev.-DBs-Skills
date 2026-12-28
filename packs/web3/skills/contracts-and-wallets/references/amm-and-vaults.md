# AMM, pool and vault defences

Library names and tool commands age; check current docs for the pinned versions. Solidity below was not compiled here.

## Reentrancy

Update state, then call out; add `nonReentrant` to entry points sharing state. Cross-function and read-only reentrancy (another protocol reading your price mid-call) need the same care. Tokens with hooks make any transfer an external call. Use `SafeERC20` for tokens that return nothing or false.

## Share inflation and donations

If shares derive from `balanceOf(address(this))`, anyone can transfer tokens in and move the price per share; the first depositor can round later depositors to zero shares. Defences, combined:

- internal accounting of assets, credited with the amount actually received (balance after minus before, inside the reentrancy guard);
- virtual shares and decimal offset (as in recent OpenZeppelin ERC-4626) or permanently locked initial liquidity;
- revert when computed shares are zero and let the caller pass a minimum.

Decide explicitly whether fee-on-transfer and rebasing tokens are supported or rejected.

## Prices

Spot reserves and `slot0`-style prices move within one transaction with borrowed funds. Use a time-weighted or external feed, and check staleness, decimals and a sane range for feeds (and sequencer uptime on rollups). A time-weighted price on a thin pool is still movable at a cost. When computing a mean tick from cumulative values, round toward negative infinity: Solidity division truncates toward zero.

## Swaps and math

Require caller-supplied `amountOutMin` and `deadline` on every value path, including internal swaps and liquidity operations. Use full-precision `mulDiv` for `a*b/c`, and round in the pool's favour.

## Admin

Two-step ownership transfer, least privilege per role, bounded fee setters, a tested pause that does not trap withdrawals, and for upgradeable contracts protected initialisers and storage layout checks. A single key that can drain or upgrade is a finding.

## Verification

```bash
forge test --fuzz-runs 10000
slither . --exclude-dependencies
echidna . --contract <Name> --config echidna.yaml
```

Write invariants: assets cover liabilities; a deposit then withdraw never returns more than deposited; swaps do not decrease the pool invariant.
