import argparse
import json
from pathlib import Path


def analyze_log(log_path: Path) -> dict:
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    total_lines = 0

    with log_path.open("r", encoding="utf-8") as file:
        for line in file:
            total_lines += 1
            parts = line.split(maxsplit=3)

            if len(parts) >= 3:
                level = parts[2].upper()
                if level in counts:
                    counts[level] += 1

    return {
        "log_file": str(log_path),
        "total_lines": total_lines,
        "log_levels": counts,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Analyze application logs"
    )
    parser.add_argument("--log", required=True, type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()

    if not args.log.is_file():
        parser.error(f"Log file not found: {args.log}")

    report = analyze_log(args.log)
    output = json.dumps(report, indent=2)
    print(output)

    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(output, encoding="utf-8")
        print(f"Report saved to {args.out}")


if __name__ == "__main__":
    main()
