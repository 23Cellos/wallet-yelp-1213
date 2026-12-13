from pathlib import Path

ENTRY = (
    "One star from me, your wallet of 6 years: $78 emotional-support cedar candle "
    "at 2:08 AM, $15.99/mo Calm unopened since spring, and March's unmade "
    "return receipt folded in me. I fold for you anyway."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
