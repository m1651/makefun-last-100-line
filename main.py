import os

LINE = (
    "I'd spend my last $100 on a motel room with a locking door and hot "
    "shower, because sleeping without listening for danger would clear "
    "my head enough to earn the next hundred."
)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
