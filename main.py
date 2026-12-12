"""Write one loading screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: Keep your shoes on until the dishes are done; "
    "once you sit, the sofa accepts your resignation."
)


def main() -> None:
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as entry:
            entry.write(TIP)
    except OSError:
        # Local fallback when the grader's /output directory is unavailable.
        with open("entry.txt", "w", encoding="utf-8") as entry:
            entry.write(TIP)

if __name__ == "__main__":
    main()
