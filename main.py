import os

# One sentence only: the backup plan escalates from ritual router
# reboot to the truly desperate step of talking to the family.
LINE = (
    "When the Wi-Fi dies, I unplug the router, count to thirty like "
    "it owes me money, plug it back in, and if that fails, I walk "
    "downstairs and reintroduce myself to my family."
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
