import os
from pathlib import Path

ENTRY = (
    "Day 1 — STAMPED: I opened PantryPilot, a tiny company selling a $9 "
    "weekly meal-planning sheet that turns leftover ingredients into three "
    "dinners with one short shopping list, and hired my first AI assistant, "
    "Milo, to help build it.\n"
    "Day 2 — STAMPED: Milo's first job was exact: write the first sheet "
    "from rice, eggs, spinach, and half a lemon; he sent tasty meals but "
    "forgot shopping quantities and cooking times, I corrected him line by "
    "line, he resent it clean within the hour, and I made him a paid offer "
    "for three days a week.\n"
    "Day 3 — STAMPED: I gave Milo a second job, the launch page and a free "
    "sample sheet, he delivered both before noon with prices, allergen "
    "notes, and serving sizes checked, and PantryPilot's first product went "
    "on sale that evening to its first three buyers.\n"
    "Founder note: Milo is fast, cheerful, and honest about gaps, still "
    "needs a checklist for quantities, and the work already looks like "
    "something a busy parent would happily buy."
)


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)

    written = output_path.read_text(encoding="utf-8").rstrip("\n")
    assert 1 <= len(written) <= 1000, len(written)
    assert written.count("STAMPED") == 3, written
    for day in ("Day 1", "Day 2", "Day 3"):
        assert day in written, day
    assert written == ENTRY, "read-back differs from ENTRY"
    assert written == written.strip(), repr(written[:20])
    stamped_lines = [ln for ln in written.splitlines() if "STAMPED" in ln]
    assert len(stamped_lines) == 3, stamped_lines
    assert [ln.split(" —")[0] for ln in stamped_lines] == ["Day 1", "Day 2", "Day 3"]
    assert all(ln == ln.strip() for ln in written.splitlines())
    print(f"entry.txt written: {len(written)} characters")


if __name__ == "__main__":
    main()
