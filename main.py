import os


ENTRY_TEXT = "In 85ml perfumer's alcohol: top 2ml ea orange, mandarin, bergamot, orange blossom; heart 2ml ea Turkish rose, jasmine, ylang-ylang, mimosa; base 1.5ml ea patchouli, white musk, vanilla, vetiver, tonka, opoponax. Macerate 4-6wks, shake daily, chill, filter. Patch-test; flammable."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
