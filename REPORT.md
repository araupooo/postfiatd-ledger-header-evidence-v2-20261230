# Postfiatd Ledger Header Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: header fields, parent linkage, state/tx roots, hash domain separation, synthetic model. No Discord.

## Method and limits

harness.py is a deterministic stdlib-only synthetic header-hash model, not postfiatd execution. Claims map in INDEX.md to citations, exact substrings checked at the pin, and harness cases. Tamper workflow expected to fail.

## Claims

- C01: calculateLedgerHash computes hash from LedgerInfo. Citation src/xrpld/app/ledger/Ledger.cpp:53-68; harness case calc_hash.
- C02: Ledger hash uses HashPrefix::ledgerMaster domain separation. Citation src/xrpld/app/ledger/Ledger.cpp:57-68; harness case hash_prefix.
- C03: Hash input includes sequence number. Citation src/xrpld/app/ledger/Ledger.cpp:57-68; harness case seq_field.
- C04: Hash input includes total drops. Citation src/xrpld/app/ledger/Ledger.cpp:57-68; harness case drops_field.
- C05: Hash input includes parent hash linking previous ledger. Citation src/xrpld/app/ledger/Ledger.cpp:57-68; harness case parent_hash.
- C06: Hash input includes transaction hash root. Citation src/xrpld/app/ledger/Ledger.cpp:57-68; harness case tx_hash.
- C07: addRaw serializes header fields in order. Citation src/libxrpl/protocol/LedgerHeader.cpp:27-41; harness case add_raw.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
