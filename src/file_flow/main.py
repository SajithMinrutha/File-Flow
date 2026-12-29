from pathlib import Path

from .reporter import Reporter
from .scanner import Scanner


def main():
    path = Path(".")
    list_processor = ["Multithreading", "Multiprocessing", "Sequential"]
    scanner = Scanner(list_processor[1])
    scanned_files = scanner.scan(path)
    report = Reporter.report(scanned_files)


if __name__ == "__main__":
    main()
