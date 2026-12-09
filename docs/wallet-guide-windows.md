# Quorrin Core - Windows wallet guide

Quorrin Core is the official full-node wallet for **Windows 64-bit**. The Linux, macOS and Android wallets are **in development**; no dates are promised.

## 1. Download and verify

1. Open the [Releases page](https://github.com/perlmine1/quorrin/releases/latest) and download the Windows archive (file name: TBD; the release is published once the wallet build is ready).
2. Check the checksum. In PowerShell:
   ```
   Get-FileHash <downloaded file> -Algorithm SHA256
   ```
   The hash must equal the `TBD` value published on the release page. If it does not, do not run the file.
3. Windows SmartScreen / antivirus may warn about new, unsigned software. The binary is not code-signed at this stage - only run it if the checksum matches and you trust the source.

## 2. First start

1. Unzip and run `quorrin-qt.exe`. Data is stored in `%APPDATA%\Quorrin` (you can choose another folder at first start).
2. The wallet connects to seed nodes (`SEED_NODE_1`, listed on the release page) and downloads the chain. Before genesis time there is nothing to sync - the wallet waits for the network.
3. Allow the wallet through the Windows firewall for **private** networks if you want to accept incoming connections (port **24317**).

## 3. Receive address

*Receive* tab -> *Create new receiving address*. Mainnet addresses start with `q`. Use this address as `YOUR_QRRN_ADDRESS` in your miner.

## 4. Back up your wallet (important)

* *File -> Backup Wallet* and store `wallet.dat` on at least two separate media.
* Encrypt the wallet (*Settings -> Encrypt Wallet*) with a strong passphrase. **If you lose both the passphrase and the backup, the coins are gone - nobody can recover them.**
* Never share your private keys or `wallet.dat`.

## 5. Mined coins mature after 60 blocks

Mined (coinbase) rewards are shown as "immature" and become spendable after **60 blocks** (about 1 hour).

## 6. Command line

`quorrind.exe`, `quorrin-cli.exe` are included. Example `quorrin.conf` (in the data folder):
```
server=1
listen=1
rpcuser=CHANGE_ME
rpcpassword=CHANGE_ME_TO_A_LONG_RANDOM_STRING
# RPC port 24318 (default). Keep RPC bound to localhost only.
```
Example: `quorrin-cli.exe getblockchaininfo`.

## 7. Troubleshooting

* "No block source available": seed nodes are not reachable yet or genesis has not happened - check the Bitcointalk thread / website for status.
* Wallet window closes on start: run `quorrin-qt.exe -debug` from a console and read `debug.log` in the data folder, then open an issue on GitHub.

> Parameters in this document follow [docs/specs.md](specs.md). Wallet version and checksums are published with each release.
