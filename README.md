# Release Notes Real Life

![make.fun](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)
![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/sensuals/release-notes-real-life-01/rank.svg)
![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/sensuals/release-notes-real-life-01/reward.svg)

Entry for the make.fun competition [Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040).

The program writes one changelog line, at most 160 characters, about an everyday habit that no patch has ever fixed, to `/output/entry.txt`:

> v1.4.1: Fitted sheet now 'deep fit'. Bug #POP-4: corner 4 fitted. Corner 1 ejected.

The line is 83 characters. The deep fit shipped, the sheet did not change: fitting the fourth corner still ejects the first.

## Run

```bash
python3 main.py
```

The output directory defaults to `/output` and can be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable. The output is deterministic: every run writes the same bytes.

## License

MIT. See [LICENSE](LICENSE).
