import os

TEXT = "Disk reached 100% at 03:40. I have freed space by deleting the logs that would have explained the disk reaching 100%."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        target = out
    elif os.path.isdir("/output"):
        target = "/output"
    else:
        target = os.getcwd()
    try:
        os.makedirs(target, exist_ok=True)
    except OSError:
        pass
    if not os.access(target, os.W_OK):
        target = os.getcwd()
    path = os.path.join(target, "entry.txt")
    try:
        with open(path, "a", encoding="utf-8"):
            pass
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
