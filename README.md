<div align="center">

# Awesome Craft Bitcoin [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.

<img src="assets/craft-bitcoin.svg" alt="Pixel-art evening workshop with a window, a generic node rack, stacked blocks on a bench and a small desk terminal, labelled CRAFT BITCOIN" width="100%">

![Tools](https://img.shields.io/badge/tools-28-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-178.8k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Bitcoin?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Bitcoin?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin/commits/main)

</div>

Running a node, a Lightning implementation or a wallet can put real funds at risk. This list is not investment or yield advice, and it does not predict prices. Public code is not an audit. Descriptions come from each project's own README. Portfolio trackers such as rotki and Ghostfolio are listed in Awesome Craft PersonalFinance. Post-quantum cryptography tools belong in Awesome Craft QuantumComputing. Every GitHub entry below was checked on 2026-11-22.

## Contents

- [Dashboard](#dashboard)
- [Full nodes](#full-nodes)
- [Lightning](#lightning)
- [Wallets and payments](#wallets-and-payments)
- [Libraries](#libraries)
- [Explorers and indexers](#explorers-and-indexers)
- [Hardware wallet firmware](#hardware-wallet-firmware)
- [Self-hosted node operating systems](#self-hosted-node-operating-systems)
- [Related protocols](#related-protocols)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">28</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">178.8k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">64.8k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">25/28</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">10</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-22. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-22. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-22. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">178.8k</span>) and combined forks (<span class="ev-est">64.8k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (28 of 28 entries for stars, 28 of 28 for forks).
- Pushed in the last 30 days (<span class="ev-est">25/28</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-23. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.

### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Bitcoin Core</b></td><td>Full nodes</td><td align="right"><span class="ev-fact">90.7k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>Umbrel</b></td><td>Self-hosted node operating systems</td><td align="right"><span class="ev-fact">12.6k</span></td><td><code>███</code></td></tr>
<tr><td align="center">🥉</td><td><b>Electrum</b></td><td>Wallets and payments</td><td align="right"><span class="ev-fact">8.7k</span></td><td><code>██</code></td></tr>
<tr><td align="center">4</td><td><b>LND</b></td><td>Lightning</td><td align="right"><span class="ev-fact">8.2k</span></td><td><code>██</code></td></tr>
<tr><td align="center">5</td><td><b>BTCPay Server</b></td><td>Wallets and payments</td><td align="right"><span class="ev-fact">7.9k</span></td><td><code>██</code></td></tr>
<tr><td align="center">6</td><td><b>btcd</b></td><td>Full nodes</td><td align="right"><span class="ev-fact">6.7k</span></td><td><code>█</code></td></tr>
<tr><td align="center">7</td><td><b>bitcoinjs-lib</b></td><td>Libraries</td><td align="right"><span class="ev-fact">6.0k</span></td><td><code>█</code></td></tr>
<tr><td align="center">8</td><td><b>ord</b></td><td>Related protocols</td><td align="right"><span class="ev-fact">4.0k</span></td><td><code>█</code></td></tr>
<tr><td align="center">9</td><td><b>Core Lightning</b></td><td>Lightning</td><td align="right"><span class="ev-fact">3.1k</span></td><td><code>█</code></td></tr>
<tr><td align="center">10</td><td><b>Stacks</b></td><td>Related protocols</td><td align="right"><span class="ev-fact">3.1k</span></td><td><code>█</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Full nodes" : 98017
    "Lightning" : 14045
    "Wallets and payments" : 22498
    "Libraries" : 10641
    "Explorers and indexers" : 4822
    "Hardware wallet firmware" : 4505
    "Self-hosted node operating systems" : 17188
    "Related protocols" : 7040
```

### Licences

![MIT](https://img.shields.io/badge/MIT-11-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-11-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-2-64748b?style=flat-square) ![CC0-1.0](https://img.shields.io/badge/CC0--1.0-2-64748b?style=flat-square) ![ISC](https://img.shields.io/badge/ISC-1-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-1-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier recorded for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you run a node or handle funds. Mixed-licence repositories, non-OSI licences (including PolyForm, Commons Clause and CC0), unofficial mirrors and stale projects are flagged in the entry text.

## Full nodes

Reference and alternative Bitcoin full nodes. They download and validate the chain; this is not a hosted node service.


- [Bitcoin 2050](https://github.com/bitcoin-2050/node) - A Bitcoin node written in Rust that receives every block, checks it and refuses the false ones, keeps a wallet and gives work to miners. The repository is under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/bitcoin-2050/node?style=flat-square&label=%E2%AD%90)
- [Bitcoin Core](https://github.com/bitcoin/bitcoin) - Connects to the Bitcoin peer-to-peer network to download and fully validate blocks and transactions, and it can optionally include a wallet and graphical user interface. ![Stars](https://img.shields.io/github/stars/bitcoin/bitcoin?style=flat-square&label=%E2%AD%90)
- [btcd](https://github.com/btcsuite/btcd) - An alternative full-node Bitcoin implementation written in Go. ![Stars](https://img.shields.io/github/stars/btcsuite/btcd?style=flat-square&label=%E2%AD%90)
- [Floresta](https://github.com/getfloresta/Floresta) - A lightweight and embeddable Bitcoin client that can run as a standalone fully validating node or be embedded as a library. Dual-licensed MIT or Apache-2.0. ![Stars](https://img.shields.io/github/stars/getfloresta/Floresta?style=flat-square&label=%E2%AD%90)
- [libbitcoin-node](https://github.com/libbitcoin/libbitcoin-node) - A libbitcoin full node that combines the network and store to download, validate and index the chain and unconfirmed transactions. The repository is under AGPL-3.0. ![Stars](https://img.shields.io/github/stars/libbitcoin/libbitcoin-node?style=flat-square&label=%E2%AD%90)

## Lightning

Open-source Lightning Network implementations and the Lightning Development Kit. Running a Lightning node can put funds at risk.


- [Core Lightning](https://github.com/ElementsProject/lightning) - A lightweight, highly customizable and standard-compliant implementation of the Lightning Network protocol, formerly called c-lightning. Modules under ccan/ have their own licences; the rest of the tree uses a BSD-style MIT licence. ![Stars](https://img.shields.io/github/stars/ElementsProject/lightning?style=flat-square&label=%E2%AD%90)
- [Eclair](https://github.com/ACINQ/eclair) - A Scala implementation of the Lightning Network that follows the BOLT specifications. ![Stars](https://img.shields.io/github/stars/ACINQ/eclair?style=flat-square&label=%E2%AD%90)
- [LDK](https://github.com/lightningdevkit/rust-lightning) - A high-performance, flexible Lightning Network protocol implementation. The primary lightning crate is runtime-agnostic. Dual-licensed MIT or Apache-2.0. The README says active development also happens on git.rust-bitcoin.org, and this GitHub repository is a mirror. ![Stars](https://img.shields.io/github/stars/lightningdevkit/rust-lightning?style=flat-square&label=%E2%AD%90)
- [LND](https://github.com/lightningnetwork/lnd) - A complete implementation of a Lightning Network node, with pluggable back-end chain services including btcd and Bitcoin Core. ![Stars](https://img.shields.io/github/stars/lightningnetwork/lnd?style=flat-square&label=%E2%AD%90)

## Wallets and payments

Self-custody wallets and a self-hosted payment processor. These are not custodial exchanges, and this list is not investment advice. Portfolio trackers are listed in Awesome Craft PersonalFinance.


- [BDK](https://github.com/bitcoindevkit/bdk) - A set of well-engineered components for Bitcoin wallets and other applications, built on rust-bitcoin and rust-miniscript. Dual-licensed MIT or Apache-2.0. ![Stars](https://img.shields.io/github/stars/bitcoindevkit/bdk?style=flat-square&label=%E2%AD%90)
- [BTCPay Server](https://github.com/btcpayserver/btcpayserver) - A free and open-source, self-hosted Bitcoin payment processor that lets merchants accept Bitcoin directly, without fees or intermediaries. ![Stars](https://img.shields.io/github/stars/btcpayserver/btcpayserver?style=flat-square&label=%E2%AD%90)
- [Electrum](https://github.com/spesmilo/electrum) - A lightweight Bitcoin client and wallet. ![Stars](https://img.shields.io/github/stars/spesmilo/electrum?style=flat-square&label=%E2%AD%90)
- [Sparrow](https://github.com/sparrowwallet/sparrow) - A modern desktop Bitcoin wallet that supports most hardware wallets and common standards such as PSBT, with an emphasis on transparency and usability. ![Stars](https://img.shields.io/github/stars/sparrowwallet/sparrow?style=flat-square&label=%E2%AD%90)
- [Wasabi Wallet](https://github.com/WalletWasabi/WalletWasabi) - An open-source, non-custodial, privacy-focused Bitcoin wallet for desktop. ![Stars](https://img.shields.io/github/stars/WalletWasabi/WalletWasabi?style=flat-square&label=%E2%AD%90)

## Libraries

General-purpose Bitcoin libraries for Rust, JavaScript and Python.


- [bitcoinjs-lib](https://github.com/bitcoinjs/bitcoinjs-lib) - A JavaScript Bitcoin library for Node.js and browsers. ![Stars](https://img.shields.io/github/stars/bitcoinjs/bitcoinjs-lib?style=flat-square&label=%E2%AD%90)
- [python-bitcoinlib](https://github.com/petertodd/python-bitcoinlib) - A Python 3 library providing an interface to Bitcoin data structures and protocol messages, including keys, addresses, scripts, blocks and transactions. This snapshot last saw a push on 2025-03-14. Stale: last push 2025-03-14, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/petertodd/python-bitcoinlib?style=flat-square&label=%E2%AD%90)
- [rust-bitcoin](https://github.com/rust-bitcoin/rust-bitcoin) - A Rust library for Bitcoin data structures and protocol types. The repository is dedicated under CC0 1.0, a public-domain dedication that is not an OSI licence. ![Stars](https://img.shields.io/github/stars/rust-bitcoin/rust-bitcoin?style=flat-square&label=%E2%AD%90)

## Explorers and indexers

Self-hostable Bitcoin explorers and Electrum-style indexers. Hosted explorer services are separate products with their own terms.


- [electrs](https://github.com/romanz/electrs) - An efficient re-implementation of Electrum Server in Rust. ![Stars](https://img.shields.io/github/stars/romanz/electrs?style=flat-square&label=%E2%AD%90)
- [Fulcrum](https://github.com/cculianu/Fulcrum) - A fast SPV server for BTC, BCH and LTC. The repository is under GPL-3.0. ![Stars](https://img.shields.io/github/stars/cculianu/Fulcrum?style=flat-square&label=%E2%AD%90)
- [Mempool](https://github.com/mempool/mempool) - A fully featured mempool visualizer, explorer and API service that you can self-host. The repository is under AGPL-3.0; trademarks are reserved. ![Stars](https://img.shields.io/github/stars/mempool/mempool?style=flat-square&label=%E2%AD%90)

## Hardware wallet firmware

Open or source-available firmware for hardware wallets. Non-OSI licences are flagged. This list does not include flashing or exploit steps.


- [Coldcard firmware](https://github.com/Coldcard/firmware) - Firmware and a simulator for the Coldcard hardware wallet. The COPYING-CC file is MIT with the Commons Clause, which is not an OSI licence and does not grant the right to sell the software. The README reports a 2021-to-July-2026 entropy bug and asks users to regenerate secrets on firmware after the listed versions. ![Stars](https://img.shields.io/github/stars/Coldcard/firmware?style=flat-square&label=%E2%AD%90)
- [Jade](https://github.com/Blockstream/Jade) - Firmware for the Jade hardware wallet. The README says official Blockstream Jade units should be updated via a supported companion app, not by building and flashing this tree onto those units, and that the collection is subject to GPL-3.0 while individual components may use their own licences. ![Stars](https://img.shields.io/github/stars/Blockstream/Jade?style=flat-square&label=%E2%AD%90)
- [SeedSigner](https://github.com/SeedSigner/seedsigner) - Software for an air-gapped Raspberry Pi Zero used to sign Bitcoin transactions. ![Stars](https://img.shields.io/github/stars/SeedSigner/seedsigner?style=flat-square&label=%E2%AD%90)
- [Trezor Firmware](https://github.com/trezor/trezor-firmware) - A firmware monorepo that includes Trezor Core for Trezor T and Trezor Safe devices, the Trezor One firmware, a cryptography library and the trezorctl client. Confirm the licence of the package you use. ![Stars](https://img.shields.io/github/stars/trezor/trezor-firmware?style=flat-square&label=%E2%AD%90)

## Self-hosted node operating systems

Self-hosted operating systems and images for running a Bitcoin or Lightning node at home. Umbrel uses a non-OSI licence, flagged below.


- [RaspiBlitz](https://github.com/raspiblitz/raspiblitz) - A do-it-yourself Bitcoin and Lightning full node for Raspberry Pi 4 and 5, with an optional display for setup and monitoring. ![Stars](https://img.shields.io/github/stars/raspiblitz/raspiblitz?style=flat-square&label=%E2%AD%90)
- [StartOS](https://github.com/Start9Labs/start-technologies) - The monorepo for Start9 products, whose flagship is StartOS, an open-source Linux distribution for running a personal server. The start-os and embassy-os repositories redirect here. The tree is MIT except for a short list of third-party files named in NOTICE.md. ![Stars](https://img.shields.io/github/stars/Start9Labs/start-technologies?style=flat-square&label=%E2%AD%90)
- [Umbrel](https://github.com/getumbrel/umbrel) - A home server OS for running your own services, including Bitcoin and Lightning apps. The repository is under the PolyForm Noncommercial License 1.0.0, which is not an OSI licence. ![Stars](https://img.shields.io/github/stars/getumbrel/umbrel?style=flat-square&label=%E2%AD%90)

## Related protocols

Open-source projects that sit on Bitcoin, included only when the repository licence is clear. This is not an endorsement of any token or market.


- [ord](https://github.com/ordinals/ord) - An index, block explorer and command-line wallet for ordinal numbers and inscriptions. The README calls it experimental software with no warranty. The repository is dedicated under CC0 1.0, a public-domain dedication that is not an OSI licence. ![Stars](https://img.shields.io/github/stars/ordinals/ord?style=flat-square&label=%E2%AD%90)
- [Stacks](https://github.com/stacks-network/stacks-core) - The reference implementation of the Stacks layer-2 chain that anchors to Bitcoin and uses the Clarity contract language. The repository is under GPL-3.0. ![Stars](https://img.shields.io/github/stars/stacks-network/stacks-core?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, code editors, self-hosted agent bots, multi-agent orchestration, agent tools for computer use and scraping, security agents, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source tools for Microsoft Azure, including official SDKs and CLIs, Bicep and ARM tooling, Terraform and Pulumi providers, AKS and container tools, Functions and local emulators, cost and security tooling and learning material.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA and GPU-programming tools, including NVIDIA open libraries and samples, kernel DSLs and compilers, attention and LLM kernels, Python GPU computing, profiling and debugging, portability projects, containers and cluster tools, and learning material.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of open-source Ethereum execution and consensus clients, developer frameworks, libraries, smart-contract tooling, security tools, layer-2 stacks, wallets and indexers.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Office add-in tooling, Entra and Exchange admin utilities, and security-assessment projects.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers and post-quantum cryptography libraries.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft Steam](https://github.com/EdisonTKPcom/Awesome-Craft-Steam) - A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Bitcoin&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Bitcoin&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
