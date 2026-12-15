# Draft submission — SybilBench (Track 2: Developer Tools & Infrastructure)

Status: DRAFT, belum disubmit. Menunggu verifikasi platform (registrasi +
apakah form final terbuka tanpa Checkpoint 1) dan repo GitHub publik +
video demo.

## Project overview (draft, English)

SybilBench is a local, deterministic stress-test toolkit for Bittensor
subnet scoring rules. Subnet builders plug in their scoring function and
measure how much reward leaks to Sybil clusters, copycats, and collusion
rings before deploying. It needs no wallet, no TAO, and no network access:
pure Python standard library, 6 passing tests, CLI report + Sybil-count
sweep. Built by the team behind DigPay, a live points-rewards app in
Indonesia, where the same farming patterns appear in production. All
SybilBench code is new hackathon work; DigPay is disclosed as pre-existing
context only, with no production code or user data included. Honest scope:
local simulation of scoring mathematics, not a live-subnet integration.

## Go-to-market (short pitch draft)

Target users: subnet founders and validator operators designing incentive
mechanisms. Free open-source (MIT) CLI today; roadmap is direct import of
validator scoring code, read-only metagraph-seeded distributions, and HTML
leak reports teams can share. Distribution through Bittensor builder
communities and hackathon feedback loops.

## Demo video script (~2.5 minutes)

1. (0:00) Problem: "Every system that pays for participation gets farmed.
   We see it in our live rewards app; subnet builders face the same shapes."
2. (0:25) Run `report`: four scoring rules, same population — attacker
   share from 0.16 to 0.52 depending only on the rule.
3. (1:00) Run `sweep`: one operator, 5→80 Sybil identities; naive linear
   leaks 0.02→0.31, quality floor holds at 0, peer endorsement collapses.
4. (1:40) Plug in a custom rule live (`examples/custom_rule.py`) — the
   adapter is one function.
5. (2:05) Honest scope + roadmap: local simulation today, validator-code
   import and metagraph-seeded inputs next. Close with repo link.

## Checklist sebelum submit final (tenggat 12 Jan 2027 22:59 WIB)

- [ ] Registrasi HackQuest (butuh browser/akun) — sekalian verifikasi
      Checkpoint 1 tidak mengunci form final; bila mengunci, berhenti.
- [ ] Checkpoint 2 (prototipe, jendela ±14–22 Des 2026 menurut sumber
      pihak ketiga) — submit prototipe ini bila form terbuka.
- [ ] Repo GitHub publik dari folder ini.
- [ ] Video demo sesuai naskah di atas.
- [ ] Pitch tertulis (draf di atas) ditempel ke form.
- [ ] KYC hanya bila menang (payout USDC ≤30 hari setelah pengumuman).
