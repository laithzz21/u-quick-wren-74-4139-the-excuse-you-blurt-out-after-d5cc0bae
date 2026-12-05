# The Excuse You Blurt Out After Wiping Production

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/laithzz21/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/laithzz21/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae)

## Entry

One panicked excuse blurted out the instant a developer realizes the production database is gone, written as plain text to `entry.txt`. The line is 82 characters including its trailing newline, within the 140-character cap used by `main.py`.

## What `main.py` does

`main.py` holds the one-line entry and validates that it is a single line with no internal newline, no control characters, and no surrounding whitespace, and that it stays within 140 characters including the trailing newline. It writes the entry plus one trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set; otherwise it uses `$MAKEFUN_OUTPUT` as a file or directory when set, then `/output/entry.txt` if `/output` exists, and otherwise `./output/entry.txt`. After writing, it reads the file back and asserts a byte-for-byte match before exiting successfully. It uses no network and writes no other files.

## How to run

```bash
python3 main.py
```

To choose the output directory explicitly:

```bash
MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py
```

## License

MIT License. See `LICENSE` for the full text.
