# Jasper Market Tools

Small, dependency-light Python utilities for retail market monitoring, built and maintained by Jasper Chen.

## Tools

### Index weight move watch (`index_weight_watch.py`)
Polls index constituent weights and flags names whose weight moved more than a
configurable threshold versus the previous snapshot. Designed to run on a
schedule (cron) and print only genuine first breaches, so it does not spam
repeat alerts while a name stays beyond the threshold.

Features:
- Per-symbol state with first-breach-only alerting and reset when back in range
- Same-day de-duplication
- Plain JSON state file, no database required
- Standard library only

## Usage

```bash
python3 index_weight_watch.py --snapshot weights.json --threshold 3.0
```

`weights.json` is a list of `{"symbol": "AAPL", "weight": 7.12}` objects.

## License

MIT
