# Quorrin (QRRN) - Network Specification

Status: **v0.1 - network parameters are defined; genesis date/time and genesis hash are TBD.**
Code base: Ravencoin Core (MIT) fork.

## 1. Summary

| Item | Value |
|---|---|
| Name / ticker | **Quorrin / QRRN** |
| Consensus | Proof-of-Work only (no PoS, no masternodes, no ICO) |
| Algorithm | **KawPow** (ProgPoW-derived, bit-for-bit compatible with the Ravencoin KawPow implementation so that existing GPU miners work) |
| KawPow constants | epoch length **7500 blocks**, ProgPoW period **3 blocks** (unchanged from Ravencoin) |
| Target block time | **60 s** (1,440 blocks/day) |
| Block reward | **100 QRRN** per block, 100% to the miner |
| Halving | every **1,050,000 blocks** (729.17 days, about 2 years) |
| Max supply | **209,999,999.88450000 QRRN** (about 210,000,000; exact value from integer emission, see section 3) |
| Premine | **0** |
| Dev fee / dev fund / masternodes | **None** (no consensus-level fee) |
| Genesis coinbase | unspendable (as in Bitcoin) - nobody holds genesis coins |
| Difficulty retarget | **LWMA-3** (Zawy12), every block, N = 90 |
| Coinbase maturity | **60 blocks** (about 1 hour) |
| Smallest unit | 1 spark = 0.00000001 QRRN (8 decimals) |
| Max block size | 2,000,000 bytes |
| Transaction model | Bitcoin-style UTXO; SegWit/bech32 not used |
| Genesis time | **TBD** (announced at least 7 days in advance) |

## 2. Network identifiers

| Item | Mainnet | Testnet |
|---|---|---|
| P2P port | **24317** | 24327 |
| RPC port | **24318** | 24328 |
| Message start (magic) bytes | `E1 51 52 4E` | `E2 51 52 4E` |
| P2PKH version byte | **120 (0x78)** -> addresses start with `q` | 111 (0x6F) -> `m`/`n` |
| P2SH version byte | **107 (0x6B)** -> addresses start with `k` | 196 (0xC4) |
| WIF (private key) version byte | **190 (0xBE)** -> compressed keys start with `V` | 239 (0xEF) |
| BIP32 extended keys | xpub/xprv standard Bitcoin version bytes (`0488B21E` / `0488ADE4`) | tpub/tprv (`043587CF` / `04358394`) |
| URI scheme | `quorrin:` | |
| Default data dir | `%APPDATA%\Quorrin` (Windows), `~/.quorrin` (Linux), `~/Library/Application Support/Quorrin` (macOS) | `testnet/` subdir |
| Config / binaries | `quorrin.conf`; `quorrind`, `quorrin-cli`, `quorrin-qt` | |

Address examples (valid Base58Check structure, generated from the version bytes; not real wallets):
`qHZPA2maCec991jPwLyFC3fQXXvCQKGhkU`, `qgtz994ruq51xSsUxmJZgAwCA3B8vJ2apQ` (P2PKH, version 120) and `k4AYMctpyJakWNvGcte6tR8BLyZw8fDMYV` (P2SH, version 107).

Port collision check: Ravencoin 8767/8766, Neurai 19000/19001, Evrmore 8820/8819, Neoxa 8788/15419 (all read from the official `chainparams*.cpp`); IANA lists 24250-24320 as unassigned.

## 3. Emission schedule (verified by `tools/emission.py`)

Block reward in integer base units: `reward(h) = (100 * 10^8) >> floor(h / 1,050,000)`.

Per era emission = reward x 1,050,000.  Geometric sum = 2 x 100 x 1,050,000 = 210,000,000 QRRN.
Because the right-shift truncates the sub-spark remainder, the real total is slightly lower:

**Total = 209,999,999.88450000 QRRN** (20,999,999,988,450,000 sparks; rounding dust 0.1155 QRRN).  
`tools/emission.py` computes the sum era-by-era and checks it against a brute force sum (it asserts equality).

| Era | Blocks | Reward (QRRN) | Era emission | Cumulative | % of max | Approx. end (years from genesis) |
|---|---|---|---|---|---|---|
| 0 | 0 - 1,049,999 | 100 | 105,000,000 | 105,000,000 | 50.00% | 2.0 |
| 1 | 1,050,000 - | 50 | 52,500,000 | 157,500,000 | 75.00% | 4.0 |
| 2 | | 25 | 26,250,000 | 183,750,000 | 87.50% | 6.0 |
| 3 | | 12.5 | 13,125,000 | 196,875,000 | 93.75% | 8.0 |
| 4 | | 6.25 | 6,562,500 | 203,437,500 | 96.88% | 10.0 |
| 5 | | 3.125 | 3,281,250 | 206,718,750 | 98.44% | 12.0 |
| 6 | | 1.5625 | 1,640,625 | 208,359,375 | 99.22% | 14.0 |
| ... | | halves | | | | reward reaches 0 after era 33 (about 68 years) |

Daily issuance in era 0: 1,440 x 100 = **144,000 QRRN/day**. There is no tail emission; after era 0 miners rely on fees + smaller rewards. This is a design trade-off, not a promise of anything.

## 4. Difficulty adjustment - LWMA-3

* Algorithm: Linearly Weighted Moving Average (zawy12 LWMA-3), recalculated **every block**, window N = 90 blocks (about 1.5 hours).
* Solve time clamp per block: upper limit 6 x T (T = 60 s), lower limit -FTL, as in the LWMA reference implementation.
* Timestamp rules: block time must be greater than median of the previous 11 blocks (MTP-11); a block may be at most **300 s** in the future (FTL = 5 x T) - a short FTL is part of what makes LWMA hard to game with fake timestamps.
* Initial `powLimit` / first-block difficulty: about 2^32 expected hashes per block, i.e. one mid-range GPU (about 25 MH/s KawPow) needs a few minutes per block at the very start; LWMA converges to the real network hashrate within a couple of hours. Exact value is fixed when the genesis block is built.
* Why LWMA: KawPow chains are small and can be hit by sudden hashrate jumps (rental/NiceHash, farms hopping in and out). Per-block weighted retargeting recovers in tens of blocks instead of days.

## 5. ASIC resistance and GPU friendliness

* KawPow is memory-hard and compute-hard (random math + DAG access that changes every 3 blocks); no known cost-effective ASIC exists for it. This is a property of the algorithm, not a guarantee against future hardware; the community can discuss an algorithm change if that ever changes.
* **DAG size starts at about 1.0 GiB** (a fresh chain starts at epoch 0) and grows about 8 MiB per epoch (7500 blocks = 5.2 days). At 60 s blocks:

| DAG size | reached at epoch | approx. time after genesis |
|---|---|---|
| 1.0 GiB | 0 | launch |
| 2.0 GiB | 128 | about 1.8 years |
| 3.0 GiB | 256 | about 3.7 years |
| 4.0 GiB | 384 | about 5.5 years |
| 6.0 GiB | 640 | about 9.1 years |
| 8.0 GiB | 896 | about 12.8 years |

(Calculated with the Ethash dataset-size formula: 2^30 + 2^23 x epoch, prime adjusted. Real cards also need memory for the miner itself, so treat "fits in X GB" as approximate.)

## 6. Fair launch rules (what is promised)

1. No premine, no ICO/IEO, no airdrop to insiders, no masternodes, no staking.
2. Genesis coinbase output is unspendable.
3. No dev fee in the protocol. If the project needs funding (pool, explorer hosting), it will use *publicly announced voluntary donations* or an optional pool-side fee that is disclosed per pool - never a hidden consensus rule.
4. Source code, genesis parameters and Windows binary checksums are published **before** the genesis time. Genesis time is announced at least 7 days ahead so that no single party gets a head start.
5. The developer(s) mine on the same terms as everyone else, from block 1, with their addresses disclosed publicly (if they mine at all).

What is NOT promised: price, profit, exchange listings, pool availability on day 1, partnerships. None exist at the time of writing.

## 7. Chain parameters in code (Ravencoin-Core style chainparams)

```
consensus.nSubsidyHalvingInterval = 1050000;
consensus.nPowTargetSpacing       = 60;
nCoinbaseMaturity (COINBASE_MATURITY) = 60;
GetBlockSubsidy(): nSubsidy = 100 * COIN; nSubsidy >>= (nHeight / 1050000);   // 0 once shift >= 64
// KawPow: keep nKAWPOWActivationTime = genesis time (active from block 0); epoch length 7500; do NOT change the "RAVENCOINKAWPOW"
// personalization string / header-hash layout, otherwise T-Rex / TeamRedMiner / SRBMiner / kawpowminer will not accept the work.
pchMessageStart = { 0xe1, 0x51, 0x52, 0x4e };
nDefaultPort = 24317;   nRPCPort = 24318;    // chainparamsbase.cpp
base58Prefixes[PUBKEY_ADDRESS] = {120};  [SCRIPT_ADDRESS] = {107};  [SECRET_KEY] = {190};
Difficulty: replace DarkGravityWave with LWMA-3 (N=90, T=60), FTL 300 s, MTP 11.
Genesis: unspendable coinbase output, timestamp + message = TBD, mine nonce/mix_hash with the KawPow genesis tool.
```

Other settings: wallet/application names and icons (`logo.ico`), the `quorrin:` URI handler, DNS seeds / `addnode` seeds (TBD), checkpoint list (empty at launch), minimum-chain-work constant (zero at launch). Ravencoin asset/messaging features are not part of the Quorrin specification (plain QRRN transfers only).

## 8. Open parameters (TBD)

* Genesis timestamp, genesis message, genesis hash, merkle root
* DNS seeds / seed nodes
* Official pool(s), block explorer
* Wallet version number and release checksums
