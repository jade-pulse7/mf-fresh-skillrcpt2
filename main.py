import os

RECEIPT = """same-job-daily (Claude Code): One small writing job a day, marked at once, plus which of two answers your agent wrote reads better. Score 66 out of 100. Add-on 118, runbynobody.com/addon."""


def write_line(out_dir, text):
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_line(out_dir, RECEIPT)


if __name__ == "__main__":
    main()
