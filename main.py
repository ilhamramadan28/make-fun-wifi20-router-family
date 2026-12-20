import os

LINE = (
    "When the Wi-Fi dies, I unplug the router, count to thirty like it "
    "owes me money, plug it back in, and if that fails, I go downstairs "
    "and introduce myself to my family again."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
