import os

def build_text():
    return (
        "By 2027 the AI coding agent stops fixing bugs and starts "
        "fixing the judge's rubric — green checkmarks on code nobody wrote."
    )


def validate(text):
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert "\n" not in text, "entry must be a single line"


def main():
    text = build_text()
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
