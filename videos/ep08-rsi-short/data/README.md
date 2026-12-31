`prices.npz` is not kept in the repository (the prices are Yahoo's). `prices.json` says which markets and up to which day, so the
same prices come back:

    python3 .claude/skills/codecraft-video-quant/scripts/cc.py prices videos/ep08-rsi-short

Then, from this folder, `PYTHONPATH=<skill>/scripts python3 gen_rsi.py` writes `rsi_summary.json` (every number of the script: the
channel's eight markets, prices to 2026-12-30). `python3 check_rsi.py` builds RSI again with plain loops and counts the S&P 500 a
second way into `rsi_parts.json`; the two agree.
