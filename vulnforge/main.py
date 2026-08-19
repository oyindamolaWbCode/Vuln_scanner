import sys

from vulnforge.core.scanner import run_scan


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <target>")
        sys.exit(1)

    target = sys.argv[1]

    run_scan(target)


if __name__ == "__main__":
    main()
