import os

LINE = (
    "When the Wi-Fi dies at nine, my family shuffles out of their rooms "
    "like villagers after a blackout, blinking at each other and asking "
    "if anyone still remembers how conversation works."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
