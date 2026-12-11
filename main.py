"""Write a one-line, three-ingredient recipe to $ENTRY_OUTPUT_DIR/entry.txt."""
import os

LINE = (
    "Bistro Custard Eggs: whisk 3 eggs with 2 tbsp cold butter cubes, stir nonstop over "
    "the lowest heat 8 min till silky and glossy; fold in 30g Parmesan off-heat."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
