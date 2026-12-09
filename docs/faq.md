# FAQ

**What is Quorrin?** A new Proof-of-Work coin (ticker QRRN) using the KawPow algorithm, aimed at GPU miners. See [specs](specs.md).

**Is there a premine, ICO or dev fee?** No premine, no ICO, no dev fee in the protocol. The genesis coinbase output is unspendable. If the project needs funding (e.g. servers), it will be through public voluntary donations or disclosed optional pool fees - never a hidden consensus rule.

**Max supply?** 209,999,999.8845 QRRN (about 210 million). Reward 100 QRRN, halving every 1,050,000 blocks (about 2 years). Verify with `python3 tools/emission.py`.

**When is launch?** Genesis time is **TBD**. It will be announced at least 7 days in advance, with source, parameters and wallet checksums published first.

**Which hardware can mine it?** GPUs with enough VRAM for the KawPow DAG: about 1.0 GiB at launch, growing about 8 MiB every 5.2 days. ASICs for KawPow are not known to exist today, but "ASIC-resistant" is a design goal, not a guarantee.

**Which miners?** Any KawPow miner (T-Rex, TeamRedMiner, SRBMiner-MULTI, kawpowminer). Compatibility will be confirmed on the public testnet.

**Which wallets exist?** Windows 64-bit (Quorrin Core). Linux, macOS and Android wallets are in development - no release dates.

**Are there pools / an explorer?** Not yet - coming soon; they will be listed on the website and the Bitcointalk thread when they exist.

**Is QRRN listed on exchanges? What will it be worth?** No listings exist and none are promised. A new coin may have no market value, and you may never recover your electricity costs. Do not invest anything you cannot afford to lose.

**Who is behind the project?** See the repository maintainers. No partners, audits or backers are claimed.

**Is it a fork of Ravencoin?** The wallet is based on Ravencoin-Core-style code (MIT license) with its own chain parameters, genesis block, address prefixes and difficulty algorithm (LWMA-3). KawPow itself is unchanged for miner compatibility.

**How do I report a bug or a security issue?** GitHub Issues for bugs; for vulnerabilities use a private security report (GitHub Security Advisories) or SECURITY_CONTACT.
