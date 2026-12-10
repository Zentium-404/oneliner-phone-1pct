try:
    import os
except ImportError as exc:
    raise SystemExit("The standard library os module is required.") from exc


TEXT = "My phone died at 1 percent, right on schedule - it holds a grudge better than a charge.\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    output_path = os.path.join(output_dir, "entry.txt")
    with open(temporary_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(TEXT)
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
