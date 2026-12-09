# Mining guide

> Pre-launch: genesis time, official pools and seed nodes are **TBD**. This guide shows the setup so you can be ready; the pool address (`POOL_HOST:PORT`, TBD) is filled in once pools exist. Nothing here guarantees profit - a new coin may have no market value.

## Requirements

* GPU with enough memory for the KawPow DAG: about **1.0 GiB at launch**, +8 MiB every 7500 blocks (about 5.2 days). 2 GiB is reached after about 1.8 years, 3 GiB after about 3.7 years, 4 GiB after about 5.5 years (see [specs](specs.md#5-asic-resistance-and-gpu-friendliness)). Real cards also need spare memory, so leave a margin.
* NVIDIA (CUDA) or AMD (OpenCL/ROCm) GPU, recent drivers.
* A Quorrin address (from the Windows wallet - see [wallet-guide-windows.md](wallet-guide-windows.md)). Addresses start with `q`.
* A KawPow-capable miner. The algorithm name is `kawpow`.

## Pool mining

Replace `POOL_HOST:PORT` with a pool announced on the Bitcointalk thread / website and `YOUR_QRRN_ADDRESS` with your wallet address. `rig1` is an arbitrary worker name.

**T-Rex (NVIDIA, Windows/Linux)**
```
t-rex -a kawpow -o stratum+tcp://POOL_HOST:PORT -u YOUR_QRRN_ADDRESS.rig1 -p x
```

**TeamRedMiner (AMD)**
```
teamredminer -a kawpow -o stratum+tcp://POOL_HOST:PORT -u YOUR_QRRN_ADDRESS.rig1 -p x
```

**SRBMiner-MULTI (AMD/NVIDIA)**
```
SRBMiner-MULTI.exe --algorithm kawpow --pool POOL_HOST:PORT --wallet YOUR_QRRN_ADDRESS.rig1 --password x
```

**kawpowminer**
```
kawpowminer -P stratum1+tcp://YOUR_QRRN_ADDRESS.rig1:x@POOL_HOST:PORT
```

Flag names differ between miner versions. If a command is rejected, run the miner with `--help` / `-h` and adapt. Miners are third-party software; download them only from their official release pages.

For a `.bat` file on Windows, put the command line in `mine.bat` next to the miner executable and add `pause` at the end so you can read errors.

## Solo mining

Solo mining against your own node needs a stratum-capable solo proxy or pool software that speaks `getblocktemplate` for KawPow. Tested instructions will be added to this guide once the public testnet is up - we do not want to publish untested commands. Until then use a pool.

## Testnet

A public testnet (ports 24327 / 24328) is planned before launch (see the [roadmap](roadmap.md)). Use it to check that your miner and pool setup works.

## Tuning basics

* Start at stock clocks, confirm that shares are accepted, then adjust power limit/memory clocks gradually.
* Keep temperatures within your card's safe range; lower power limits often cost little hashrate.
* Expect your own hashrate to be a tiny part of the network at the beginning; block finding by solo miners will be random.

## Basic checks if nothing works

1. Is your address valid for Quorrin (starts with `q`, copied without spaces)?
2. Is the pool address/port correct and reachable (firewall/antivirus)?
3. Do you use the `kawpow` algorithm (not `ethash` or `progpow`)? Some miners use different alias names - check `--help`.
4. Update GPU drivers, check there is enough free VRAM for the DAG.
