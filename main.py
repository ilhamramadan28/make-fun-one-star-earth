import os

ENTRY = (
    "Check-in took three Earth hours because the front desk insisted on scanning "
    "my third eye, and the room's climate control only responds to shouting. "
    "One star \u2014 the gift shop sells the planet's own air back to you in a can."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
