# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/xrpld/app/ledger/Ledger.cpp:53-68 | `calculateLedgerHash` | calc_hash
- C02 | src/xrpld/app/ledger/Ledger.cpp:57-68 | `ledgerMaster` | hash_prefix
- C03 | src/xrpld/app/ledger/Ledger.cpp:57-68 | `info.seq` | seq_field
- C04 | src/xrpld/app/ledger/Ledger.cpp:57-68 | `info.drops` | drops_field
- C05 | src/xrpld/app/ledger/Ledger.cpp:57-68 | `info.parentHash` | parent_hash
- C06 | src/xrpld/app/ledger/Ledger.cpp:57-68 | `info.txHash` | tx_hash
- C07 | src/libxrpl/protocol/LedgerHeader.cpp:27-41 | `addRaw` | add_raw

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256, .github/workflows/evidence.yml, .github/workflows/tamper.yml.
