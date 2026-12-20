"""
GanitaPy - Class 6, Chapter 4: Data Handling and Presentation (NCERT Ganita Prakash)
Interactive builder for tally-mark tables, pictographs, and bar graphs.
"""

import sys
from collections import Counter
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_int, print_header, print_step


def format_tally(count: int) -> str:
    """Return classic tally marks grouped in fives (using '卌' or '||||/' style)."""
    groups = count // 5
    rem = count % 5
    parts = ["||||/" for _ in range(groups)]
    if rem:
        parts.append("|" * rem)
    return "  ".join(parts) if parts else "-"


def get_dataset() -> tuple[str, list[str]]:
    """Let students use a built-in classroom dataset or enter their own."""
    print("  Choose a dataset:")
    print("    1. Sample: Favorite Fruits in a Class")
    print("    2. Sample: How Students Travel to School")
    print("    3. Enter your own data")

    choice = get_int("\n  Enter your choice (1-3): ", min_val=1, max_val=3)
    if choice == 1:
        data = [
            "Apple", "Banana", "Apple", "Mango", "Apple", "Orange", "Banana",
            "Mango", "Apple", "Mango", "Banana", "Apple", "Mango", "Apple",
            "Orange", "Apple", "Banana", "Mango", "Apple", "Banana", "Apple",
            "Mango", "Apple", "Orange", "Apple",
        ]
        return "Favorite Fruits", data
    if choice == 2:
        data = [
            "Walk", "Bus", "Walk", "Bicycle", "Walk", "Bus", "Walk", "Bus",
            "Walk", "Car", "Walk", "Bicycle", "Bus", "Walk", "Bus", "Walk",
            "Bicycle", "Walk", "Car", "Bus",
        ]
        return "Mode of Transport to School", data

    title = input("\n  Enter a short title for your survey: ").strip() or "Class Survey"
    count = get_int("  How many responses will you enter? (1-50): ", min_val=1, max_val=50)
    data = []
    print("  Type one response per line (e.g., Cricket, Football, Apple):")
    for i in range(1, count + 1):
        entry = input(f"    Response {i}: ").strip()
        while not entry:
            entry = input(f"    Response {i} (cannot be blank): ").strip()
        data.append(entry.title())
    return title, data


def show_tally_table(title: str, counts: Counter) -> None:
    print(f"\n--- Tally-Mark Frequency Table: {title} ---")
    col_w = max(len(k) for k in counts) + 2
    print(f"  {'Category':<{col_w}} | {'Tally Marks':<24} | Frequency")
    print(f"  {'-' * col_w}-+-{'-' * 24}-+----------")
    for item, freq in counts.most_common():
        print(f"  {item:<{col_w}} | {format_tally(freq):<24} | {freq}")
    print(f"\n  Total observations: {sum(counts.values())}\n")


def show_pictograph(title: str, counts: Counter) -> None:
    scale = get_int("\n  Choose pictograph scale (1 symbol = how many items? 1-10): ", min_val=1, max_val=10)
    symbol = "★"
    print(f"\n--- Pictograph: {title} ---")
    print_step(1, f"Scale: {symbol} = {scale} observation(s)")
    col_w = max(len(k) for k in counts) + 2
    for item, freq in counts.most_common():
        full = freq // scale
        rem = freq % scale
        icons = symbol * full
        if rem > 0:
            icons += " (half)" if rem >= scale / 2 else " (partial)"
        print(f"  {item:<{col_w}} | {icons or '-'}")
    print()


def show_bar_graph(title: str, counts: Counter) -> None:
    max_freq = max(counts.values())
    max_bar = 30
    print(f"\n--- Horizontal Bar Graph: {title} ---")
    col_w = max(len(k) for k in counts) + 2
    for item, freq in counts.most_common():
        length = max(1, round((freq / max_freq) * max_bar))
        print(f"  {item:<{col_w}} | {'█' * length} {freq}")
    print()


def show_insights(counts: Counter) -> None:
    total = sum(counts.values())
    top_item, top_freq = counts.most_common(1)[0]
    low_item, low_freq = counts.most_common()[-1]
    print("--- Quick Data Insights ---")
    print_step(1, f"Most popular (mode): {top_item} ({top_freq} out of {total})")
    print_step(2, f"Least popular: {low_item} ({low_freq} out of {total})")
    print_step(3, f"Difference (range of counts): {top_freq - low_freq}\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 4",
        "Data Handling and Presentation (NCERT Ganita Prakash)",
    )

    title, data = get_dataset()
    counts = Counter(data)

    while True:
        print(f"  Active Dataset: {title} ({len(data)} entries)")
        print("    1. View Tally-Mark Frequency Table")
        print("    2. View Pictograph (Choose Scale)")
        print("    3. View Horizontal Bar Graph")
        print("    4. View Quick Insights (Most/Least/Difference)")
        print("    5. Switch / Enter New Dataset")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-5): ", min_val=0, max_val=5)
        if choice == 0:
            print("\n  Keep organizing data! Goodbye.\n")
            break
        if choice == 1:
            show_tally_table(title, counts)
        elif choice == 2:
            show_pictograph(title, counts)
        elif choice == 3:
            show_bar_graph(title, counts)
        elif choice == 4:
            show_insights(counts)
        elif choice == 5:
            title, data = get_dataset()
            counts = Counter(data)


if __name__ == "__main__":
    main()