import os

JOKE = "My smartwatch congratulated me on 10,000 steps today. I was just looking for the TV remote."

def main():
    lines = JOKE.splitlines()
    assert len(lines) == 1, "entry must be exactly one line"
    assert 1 <= len(JOKE) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
