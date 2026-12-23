"""Write the one-line late excuse to entry.txt in the output directory."""

import os

LINE = "I was ready early, sat down for one minute to celebrate, and woke up twenty minutes into my own apology."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
