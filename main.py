import os
from pathlib import Path

TEXT = "I dropped your checkout for the last two concert tickets when the CAPTCHA asked if I was a robot. I took the fifth."
# The alibi is the whole entry: one drop, one accusation, one refusal.


def main() -> None:
    assert 1 <= len(TEXT) <= 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
