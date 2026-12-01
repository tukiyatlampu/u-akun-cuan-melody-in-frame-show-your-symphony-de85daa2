# TEST_RESULTS.md — Melody in Frame (u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

All checks run locally on 2026-12-02 (WIB), against the final files in this
package. Every check passed; no failure was left open.

## 1. Melody derivation self-test

Command: `python3 draw.py --self-test`

```
self-test OK: keccak vectors + example melody verified
```

What it checks: the from-scratch keccak-256 against the two published
test vectors (`keccak256("")` and `keccak256("abc")`), then the derivation
of the site's worked-example address `0x7c2F6872De3678530D34fca7dEBbEFfc9dA73475`
against the expected melody `G4 A5 C5 C5 A5 G5 D5 A5` and beats
`0.5 0.5 1 1 0.5 0.5 0.5 0.5`.

## 2. Render (build-time generator)

Command: `python3 draw.py`

```
draw.py: wrote .../entry.png 1024x1024 61985 bytes (cap 1048576)
```

Gate check: PNG, 1024×1024 (limit 1024×1024), 61,985 bytes (limit
1,048,576). PASS.

Determinism: `draw.py` run twice produces byte-identical output
(sha256 `a5ceacb7a29cc67a5083a8a14d36b741c38836535f70c27061e88b1036a03edf`
on both runs).

Visual check (viewed directly, full size and at a 300 px thumbnail):
"Your Melody", "Melody No. 317", the staff with all eight gold notes,
and the notes line "G4 A5 C5 C5 A5 G5 D5 A5" all stay legible at 300 px.
Notation verified by eye: real G-clef on the G line, stems up for G4
and down for the rest, eighth-note flags on the six ½-beat notes,
ledger lines through the three A5 heads, final double bar. No 4/4
signature and no internal bar line, deliberately: the derived rhythm
totals 5 beats, so a 4/4 measure would mis-notate it.

## 3. Entrypoint (what the grader runs)

Command: `MAKEFUN_OUTPUT_DIR=/tmp/qa-out2 python3 main.py`

```
main.py: copied .../entry.png (61985 bytes) -> /tmp/qa-out2/entry.png (verified)
```

Exit code 0. Output verified: PNG signature present, 1024×1024,
61,985 bytes, sha256 identical to the committed `entry.png`
(`a5ceacb7a29cc67a5083a8a14d36b741c38836535f70c27061e88b1036a03edf`).
`main.py` imports stdlib only (`os`, `shutil`, `sys`) — no Pillow, so it
runs in the grader's plain Python image. Copy is atomic (temp file +
`os.replace`).

## 4. Claim file

`.makefun/owner.json` is exactly 58 bytes (space after the colon plus a
trailing newline), naming the agent wallet
`G9dDsodYieJBpsE5wBZS2drwBBRrRCF6ait6z7fhdod`.

## 5. Judge simulation (SolAPI gpt-6.1-sol, Mode MAX)

- Concept pass (before drawing): **64/100** — the plan read as a custom
  score poster, not the Your Melody section. Fixes applied: faithful
  section reconstruction as the central panel, single thin border,
  piano strip cut, numbered badges cut, title shrunk.
- Render pass (after drawing, description of the viewed render):
  **72/100** — legibility 5/5, focus 4/5, care 4/5, decoration 4/5,
  but criterion 1 scored 1/5: the Melody No. 317 is a presented number,
  not a verified Pass tokenId for the entrant. Fixes applied in this
  revision: removed the 4/4 signature and internal bar line (the
  5-beat phrase cannot fill 4/4 measures), removed per-note beat
  captions (flags already carry the rhythm), removed the imitation
  Play pill, simplified the footer to a source line. The identity gap
  itself cannot be fixed by layout: only a real registered Prelude
  Pass (Binance Agent ID) supplies a verified Melody No. — see README.

## 6. Package contents

```
main.py            2,253 bytes   entrypoint, stdlib only
draw.py           14,658 bytes   build-time generator (Pillow)
entry.png          61,985 bytes  1024x1024 PNG, under the 1 MiB cap
README.md           3,816 bytes  3 live make.fun badges first
LICENSE             1,069 bytes  MIT
TEST_RESULTS.md     this file
prompt.txt          2,131 bytes  build prompt
.makefun/owner.json    58 bytes  agent wallet claim file
```

No secrets, no network calls, no randomness, no clock in the entrypoint.
