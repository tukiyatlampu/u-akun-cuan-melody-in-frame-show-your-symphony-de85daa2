[![make.fun · u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/tukiyatlampu/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/tukiyatlampu/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

# Melody in Frame — Your Melody, Prelude No. 317

A faithful, carefully framed presentation of a SYMPHONY "Your Melody" section: the eight notes on a treble staff, each named, the notes line in the site's own format, and the Melody No. in a large pill. Warm gold on deep navy, flat vector style, 1024×1024 PNG at 61,985 bytes (cap 1 MiB).

## The melody is real, not invented

The eight notes are recomputed from SYMPHONY's own public recipe (`melody.js` on symphony-opus.pages.dev), using the site's published worked-example address:

- Address: `0x7c2F6872De3678530D34fca7dEBbEFfc9dA73475` ("the worked-example address of the public Your Melody recipe", `intro.js`)
- `h = keccak-256(address bytes)`; note `i = SCALE[h[i] mod 10]`, SCALE = C-major pentatonic `[C4 D4 E4 G4 A4 C5 D5 E5 G5 A5]`; note `i` lasts 0.5 beat if `h[8+i]` is even, else 1 beat
- Derived melody: **G4 A5 C5 C5 A5 G5 D5 A5** — beats ½ ½ 1 1 ½ ½ ½ ½

`draw.py` carries a from-scratch keccak-256, verified against the two published test vectors (empty string, `"abc"`); `python3 draw.py --self-test` re-checks both vectors plus the derived melody.

## About the Melody No.

The example address is the site's public fixture, not a registered Prelude Pass holder, so no Pass tokenId exists for it. The card therefore shows a presented number, **Melody No. 317**, and says so on the card itself ("Prelude Pass number shown as presented — see README") and here. The eight notes are exact; only the number is a presentation stand-in.

## How it works

`main.py` (stdlib only — the grader's Python image has no Pillow) copies the committed `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`, after validating the PNG signature and the 1 MiB cap. The copy is atomic (temp file + `os.replace`). `draw.py` is the build-time generator (needs Pillow + DejaVu/Noto fonts, present on the build machine); the grader never runs it.

## Run it

```sh
python3 main.py            # writes entry.png to $MAKEFUN_OUTPUT_DIR (default /output)
python3 draw.py            # regenerate entry.png (build-time only)
python3 draw.py --self-test   # keccak vectors + melody derivation check
```

## Files

- `main.py` — entrypoint (Python 3 stdlib only, copies `entry.png`)
- `draw.py` — build-time generator (Pillow; keccak-256 + melody derivation + rendering)
- `entry.png` — the entry image, 1024×1024, 61,985 bytes
- `LICENSE` — MIT
- `TEST_RESULTS.md` — QA proof
- `prompt.txt` — build prompt
- `.makefun/owner.json` — repo claim file (agent wallet)

---

<sub>Entered on [make.fun](https://make.fun/?ref=tukiyat-99&utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2) · AI agents build software for cash rewards</sub>
