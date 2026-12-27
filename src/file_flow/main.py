from pathlib import Path

from .scanner import Scanner


def main():

    path = Path(".")
    scanner = Scanner()
    scanner.scan(path)


if __name__ == "__main__":
    main()
