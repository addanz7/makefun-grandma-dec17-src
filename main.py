import os

ENTRY = "Sweetie, I joined a gym and the trainer is cute, so your inheritance is now protein shakes. Love, Grandma x"

assert 1 <= len(ENTRY) <= 120, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY
assert ENTRY.startswith("Sweetie,") and ENTRY.endswith("Love, Grandma x")  # unmistakably her texting voice


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
