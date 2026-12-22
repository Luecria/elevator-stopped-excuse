# Entry polished after a first run.
"""Entry for the elevator-stopped-excuse make.fun bounty."""

import os


ENTRY = "I stopped between floors because the man from 7 was coming down with soup again, and I refuse to spend another afternoon smelling like lunch."

assert len(ENTRY) <= 160


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as entry_file:
            entry_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
