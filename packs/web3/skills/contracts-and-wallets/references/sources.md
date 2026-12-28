# Sources

| Source | Contributed, or why nothing | Licence |
|---|---|---|
| `upstream/ecc/skills/defi-amm-security` | reentrancy, donation, oracle, slippage, admin and math classes; added first-depositor rounding, zero-share check and tick rounding; tool command updated to `echidna` (verify) | MIT |
| `upstream/ecc/skills/evm-token-decimals` | runtime lookup, chain-aware cache, exact math; its default of 18 on revert rejected for money paths | MIT |
| `upstream/ecc/skills/llm-trading-agent-security` | layered controls, limits, simulation, breaker, isolation; its regex sanitiser demoted to detection, check-then-record made atomic | MIT |
| `upstream/ecc/skills/nodejs-keccak256` | Keccak versus SHA3 and helpers; its claim that Node exposes only SHA3 is not true of Node 26.13 | MIT |

Checked 2026-12-28 on Node 26.13 and Python 3.12: the four digest prefixes. Solidity, ethers, viem and analysis tools were not run. Text is rewritten.
