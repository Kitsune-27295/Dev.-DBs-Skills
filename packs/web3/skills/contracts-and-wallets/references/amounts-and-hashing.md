# Token amounts and hashing

## Decimals

- Read `decimals()` at runtime, cache by `(chain_id, token_address)`; re-check for wrappers and bridged versions.
- Keep amounts as integers (`bigint`, Python `int`); use `Decimal` or `formatUnits` / `parseUnits` for display and input, never floats.
- If `decimals()` reverts or is missing, stop or require configured metadata. Do not default to 18 in code that moves money.
- Scaling down to fewer decimals truncates: decide the rounding direction and handle dust. Bound the exponent from an untrusted token.
- Quick check: `cast call <token> "decimals()(uint8)" --rpc-url <rpc>`.

```python
from decimal import Decimal, localcontext

def to_units(raw: int, decimals: int) -> Decimal:
    with localcontext() as ctx:
        ctx.prec = 80  # enough for any uint256
        return Decimal(raw).scaleb(-decimals)
```

## Keccak-256 is not SHA3-256

Ethereum uses the pre-standard Keccak padding. The two give different digests and nothing warns you.

| Input | Keccak-256 begins | SHA3-256 begins |
|---|---|---|
| empty string | `c5d24601` | `a7ffc6f8` |
| `transfer(address,uint256)` | `a9059cbb` | `4b40e901` |

Use the project's Ethereum library (`ethers` `keccak256`/`id`, `viem` `keccak256`, `web3.utils.keccak256`). Some recent Node builds also expose `createHash('keccak-256')` (seen on Node 26.13), but that depends on the OpenSSL build, so do not rely on it across machines. Python's `hashlib.sha3_256` is SHA3.

- Hash the right bytes: a hex string as text differs from the bytes it encodes.
- Selector: first 4 bytes of the hash of the canonical signature, no spaces or parameter names, `uint256` not `uint`.
- Mapping slot: `keccak256(h(k) . slot)`. A value-type key is padded to 32 bytes; a `string` or `bytes` key is
  used as its raw bytes, unpadded. The slot is always 32 bytes.
- Address: last 20 bytes of the hash of the 64-byte public key (drop the `0x04` prefix).
- Packed encoding of two dynamic values can collide.
- For signatures use typed data with chain id and contract address, and guard against replay with nonces.

Search for misuse: `grep -rnE "createHash\(['\"]sha3" src/`.
