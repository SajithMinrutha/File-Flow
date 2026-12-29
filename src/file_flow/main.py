from pathlib import Path

from .reporter import Reporter
from .scanner import Scanner


def main():
    path = Path(".")
    scanner = Scanner()
    scanned_files = scanner.scan(path)
    report = Reporter.report(scanned_files)


if __name__ == "__main__":
    main()
