# Just One More Dependency - entrypoint (stdlib only)
# Angle: the dependency as an intern hired to hold one config file,
# now cc'ing the whole company and calling it synergy.
# Writes the final one-liner (153 chars, 1 line) to /output/entry.txt.

import os

TEXT = "Just one more dependency, I said. I hired it as an intern to hold one config file, and now it cc's the whole company on every email and calls it synergy."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
