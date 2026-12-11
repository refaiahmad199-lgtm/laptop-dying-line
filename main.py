import os

TEXT = "You treated my 10% warning like a terms checkbox; now 47 unsaved tabs die with me."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(TEXT + "\n")
    os.chmod(output_path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
