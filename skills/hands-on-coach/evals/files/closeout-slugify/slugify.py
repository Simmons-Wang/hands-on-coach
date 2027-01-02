import re
import sys


def slugify(title: str) -> str:
    return "-".join(re.findall(r"[a-z0-9]+", title.lower()))


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        print("Usage: slugify.py <title>", file=sys.stderr)
        return 2
    print(slugify(" ".join(args)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
