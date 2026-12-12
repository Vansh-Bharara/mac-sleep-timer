# mac-sleep-timer

A lightweight macOS Python CLI tool that opens a YouTube video or playlist in your chosen browser, waits for a specified timer, quits the browser cleanly, and puts your Mac to sleep.

Built to automate playing white noise or audio playlists at night without leaving the browser or system running until morning.

## Requirements

- **OS:** macOS (uses `open`, `osascript`, and `pmset`)
- **Python:** Python 3.8+ (uses only standard library modules: `argparse`, `subprocess`, `time`, `sys`)

## Usage

```bash
python3 sleep_automation.py "<URL>" [-m MINUTES] [-b BROWSER]
