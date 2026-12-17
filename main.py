"""Smart fridge group-chat line for a make.fun bounty.

The fridge has watched four 2 a.m. door openings and finally speaks up.
"""
import os

ENTRY = (
    "Fourth visit since 2 a.m. and still no new food — "
    "you are not hungry, you are checking whether the cheese has forgiven you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 180
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
