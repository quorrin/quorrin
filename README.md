<p align="center"><img src="assets/logo.png" alt="Quorrin logo" width="128"></p>

<h1 align="center">Quorrin (QRRN)</h1>
<p align="center"><b>A KawPow GPU coin with a fair launch - 100% of block rewards go to miners.</b></p>

> **Status: pre-launch.** Genesis time is **TBD** (will be announced at least 7 days in advance). The Windows wallet will be published on the Releases page soon; Linux, macOS and Android wallets are **in development**. There are no pools, no explorer and no exchange listings yet. QRRN has no market value at launch and nothing here is a promise of profit.

Website: https://perlmine1.github.io/quorrin/

## Overview

Quorrin is a Proof-of-Work cryptocurrency built on **KawPow** (compatible with the Ravencoin KawPow implementation, so mainstream GPU miners work). No premine, no ICO, no dev fee, no masternodes, no staking. The genesis coinbase is unspendable.

## Key parameters

| | |
|---|---|
| Ticker | **QRRN** |
| Algorithm | KawPow (epoch 7500, ProgPoW period 3) |
| Block time | 60 s |
| Block reward | 100 QRRN, halves every 1,050,000 blocks (~2 years) |
| Max supply | 209,999,999.8845 QRRN (~210 M) |
| Premine / dev fee / masternodes / PoS | none |
| Difficulty | LWMA-3 (N = 90), per-block |
| Coinbase maturity | 60 blocks |
| Address prefixes | `q...` (P2PKH, version 120), `k...` (P2SH, version 107) |
| Ports | P2P 24317, RPC 24318 (testnet 24327 / 24328) |
| Genesis time | TBD |

Full details: [docs/specs.md](docs/specs.md). The emission math is verified by [`tools/emission.py`](tools/emission.py):

```
python3 tools/emission.py
```

## Downloads

| Platform | Status | Link |
|---|---|---|
| Windows 64-bit (Quorrin Core) | Coming soon | [Releases](https://github.com/perlmine1/quorrin/releases/latest) |
| Linux | In development | - |
| macOS | In development | - |
| Android | In development | - |

Always verify the SHA256 checksum published on the release page: `certutil -hashfile <downloaded file> SHA256` (Windows) - see [docs/wallet-guide-windows.md](docs/wallet-guide-windows.md).

## Mining quick start

1. Install the Windows wallet, create an address (starts with `q`).
2. Pick a pool (none announced yet - see the Bitcointalk thread and the website) and a KawPow miner:

```
t-rex -a kawpow -o stratum+tcp://POOL_HOST:PORT -u YOUR_QRRN_ADDRESS.rig1 -p x
teamredminer -a kawpow -o stratum+tcp://POOL_HOST:PORT -u YOUR_QRRN_ADDRESS.rig1 -p x
SRBMiner-MULTI.exe --algorithm kawpow --pool POOL_HOST:PORT --wallet YOUR_QRRN_ADDRESS.rig1 --password x
kawpowminer -P stratum1+tcp://YOUR_QRRN_ADDRESS.rig1:x@POOL_HOST:PORT
```

More in [docs/mining-guide.md](docs/mining-guide.md).

## Documentation

* [Specification](docs/specs.md)
* [Mining guide](docs/mining-guide.md)
* [Windows wallet guide](docs/wallet-guide-windows.md)
* [FAQ](docs/faq.md)
* [Roadmap](docs/roadmap.md)

## Build from source (outline)

The Windows wallet is built from the Quorrin source tree (a Ravencoin-Core-style Bitcoin-derived code base). The source release is published together with the wallet. Outline:

1. Clone: `git clone https://github.com/perlmine1/quorrin.git` and check out the release tag (the wallet source is added to the repository / release tag when the wallet is published).
2. Linux/WSL cross-build for Windows (Depends system): `cd depends && make HOST=x86_64-w64-mingw32 && cd .. && ./autogen.sh && CONFIG_SITE=$PWD/depends/x86_64-w64-mingw32/share/config.site ./configure --prefix=/ && make -j$(nproc)`.
3. Outputs: `quorrind.exe`, `quorrin-cli.exe`, `quorrin-qt.exe`, `quorrin-tx.exe`.
4. Compare your build's SHA256 with the release checksums (reproducibility is a goal, not yet verified).
5. Chain parameters to match this specification are listed in [docs/specs.md](docs/specs.md#7-chain-parameters-in-code-ravencoin-core-style-chainparams).

## Contributing

Issues and pull requests are welcome (docs, translations, testing on different GPUs, pool software). Security issues: please open a private report via GitHub Security Advisories or contact SECURITY_CONTACT.

## License

MIT - see [LICENSE](LICENSE).

## Disclaimer

Quorrin is experimental software provided as-is. Mining and holding cryptocurrency carries risk. There are no guarantees of profit, price, listings or availability of pools. Parameters marked TBD are not final.
