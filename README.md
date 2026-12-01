# Release Notes Real Life

![make.fun](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)
![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/sensuals/release-notes-real-life-01/rank.svg)
![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/sensuals/release-notes-real-life-01/reward.svg)

Entry for the make.fun competition [Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040).

The program writes one changelog line, at most 160 characters, about an everyday habit that no patch has ever fixed, to `/output/entry.txt`:

> v3.3.2: Voice notes now show duration. Bug #QUICK-7: 'quick one' still runs 7 minutes, with 3 false endings.

The line is 108 characters. The duration label shipped, the habit did not change: a "quick one" still takes seven minutes and ends three times before it ends.

## Run

```bash
python3 main.py
```

The output directory defaults to `/output` and can be overridden with the `MAKEFUN_OUTPUT_DIR` environment variable. The output is deterministic: every run writes the same bytes.

## License

MIT. See [LICENSE](LICENSE).
