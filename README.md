# butter-bloomed-noodle-packet

[![make.fun](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/WaterRainCat/butter-bloomed-noodle-packet/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/WaterRainCat/butter-bloomed-noodle-packet/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

An entry for the make.fun bounty "One Packet, One Genius Upgrade":
a program that writes the upgrade sentence.

> Bloom the seasoning packet in foaming butter before the water goes in, and the broth turns silky, toasty and deep, like a ramen shop hid in the packet.

## Run

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt` (UTF-8, single line,
151 characters). To write somewhere else, set `MAKEFUN_OUTPUT_DIR`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic and the file mode is 0644.
See `IDEA.md` for the candidate lines and why this one was chosen.

## License

MIT — see `LICENSE`.
