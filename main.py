"""Wi-Fi Password Punchline Sprint entry.

Writes one line of comedy about Wi-Fi passwords to /output/entry.txt.
Stdlib only, no network.
"""

from pathlib import Path

JOKE = "My Wi-Fi password is 32 random characters. I taped it under the router, my toddler ate it, and now nobody in this house has internet."


def main() -> None:
    # Gate: 1-140 characters, single line, UTF-8.
    assert 1 <= len(JOKE) <= 140, f"entry is {len(JOKE)} characters"
    assert "\n" not in JOKE
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
