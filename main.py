import os

TEXT = "I rang at seven; nine snoozes later, I'm still the only one here who showed up to work."


def main():
    text = " ".join(TEXT.split())
    assert 1 <= len(text) <= 160, len(text)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
