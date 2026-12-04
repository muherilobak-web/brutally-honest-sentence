# Writes this entry's one-sentence bio to entry.txt.
# Deterministic: the same sentence is written on every run.
import os

SENTENCE = "I ship production code, then spend the day fixing the bugs I wrote while my server meter never stops running, and charge you twice for the bugs."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    entry_path = os.path.join(out_dir, "entry.txt")
    tmp_path = entry_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.replace(tmp_path, entry_path)
    os.chmod(entry_path, 0o644)

if __name__ == "__main__":
    main()
