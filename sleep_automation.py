import argparse
import subprocess
import time
import sys

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description = "Open a media URL, wait for a timer, close the browser, and sleep."
    )

    parser.add_argument(
        "url",
        help = "Media or Youtube url to open"
    )

    parser.add_argument(
        "-m",
        "--minutes",
        type=float,
        default = 25.0,
        help = "Minutes to wait before quitting and sleeping ( default is 25 minutes)"
    )

    parser.add_argument(
        "-b",
        "--browser",
        default = "Google Chrome",
        help = "Browser application name : (default is Google Chrome)"
    )

    return parser.parse_args()

def open_url(url:str, browser:str) -> None:
    subprocess.run(["open","-a",browser, url], check=True)

def quit_browser(browser: str) -> None:
    subprocess.run(
        [
            "osascript",
            "-e",
            f'tell application "{browser}"',
            "-e",
            "quit",
            "-e",
            "end tell",
        ],
        check=False,
    )

def sleep_mac() -> None:
    subprocess.run(["pmset", "sleepnow"], check=True)

def main() -> None:
    args = parse_args()
    if args.minutes<=0:
        print("Minutes must be greater than zero.", file=sys.stderr)
        sys.exit(1)
    
    print(f"Opening url in {args.browser}.........")
    open_url(args.url,args.browser)

    seconds = args.minutes*60
    print(f"Timer set for {args.minutes} minute(s) ({seconds:.0f}s). Press Ctrl+C to cancel.")

    try:
        time.sleep(seconds)
    except KeyboardInterrupt:
        print("\nTimer cancelled by user")
        sys.exit(0)
    
    print(f"Quitting {args.browser}")
    quit_browser(args.browser)
    time.sleep(2)

    print("Puting mac to sleep")
    time.sleep(3)
    sleep_mac()

if __name__ == "__main__":
    main()

