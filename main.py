"""Just One More Dependency: write the one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I need one more: a 3-line is-even helper. At 02:47 npm audit said "
    "'47 vulnerabilities,' so I installed it anyway \u2014 now our lockfile "
    "has its own lockfile."
)


def output_path():
    # The grader mounts /output; fall back to a local folder for dry runs.
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def check(line):
    # The sealed gate: UTF-8 text of 1 to 200 characters, one line.
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-empty line")
    line.encode("utf-8")
    return line


def main():
    check(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
