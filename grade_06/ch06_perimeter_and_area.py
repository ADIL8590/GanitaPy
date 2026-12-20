"""
GanitaPy - Class 6, Chapter 6: Perimeter and Area (NCERT Ganita Prakash)
Interactive explorer for perimeter, area, unit conversions, and fixed-perimeter puzzles.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_float, get_int, print_header, print_step


def draw_rectangle(length: int, width: int) -> None:
    """Draw a simple ASCII grid for small whole-number rectangles."""
    if length > 15 or width > 10:
        return
    print("\n  Grid Visual (each cell = 1 sq. unit):")
    print("    +" + "---+" * length)
    for _ in range(width):
        print("    |" + "   |" * length)
        print("    +" + "---+" * length)


def explore_rectangle() -> None:
    length = get_float("\n  Enter length (in units, > 0): ", min_val=0.1)
    width = get_float("  Enter breadth/width (in units, > 0): ", min_val=0.1)
    perimeter = 2 * (length + width)
    area = length * width

    print(f"\n--- Rectangle ({length:g} × {width:g}) ---")
    print_step(1, f"Perimeter = 2 × (length + breadth) = 2 × ({length:g} + {width:g}) = {perimeter:g} units")
    print_step(2, f"Area = length × breadth = {length:g} × {width:g} = {area:g} sq. units")

    if length.is_integer() and width.is_integer():
        draw_rectangle(int(length), int(width))
    print()


def explore_square() -> None:
    side = get_float("\n  Enter side length (in units, > 0): ", min_val=0.1)
    perimeter = 4 * side
    area = side * side

    print(f"\n--- Square (side = {side:g}) ---")
    print_step(1, f"Perimeter = 4 × side = 4 × {side:g} = {perimeter:g} units")
    print_step(2, f"Area = side × side = {side:g} × {side:g} = {area:g} sq. units")

    if side.is_integer():
        draw_rectangle(int(side), int(side))
    print()


def explore_triangle() -> None:
    base = get_float("\n  Enter base (in units, > 0): ", min_val=0.1)
    height = get_float("  Enter height (in units, > 0): ", min_val=0.1)
    area = 0.5 * base * height

    print(f"\n--- Triangle (base = {base:g}, height = {height:g}) ---")
    print_step(1, f"Area = ½ × base × height = ½ × {base:g} × {height:g} = {area:g} sq. units")
    print_step(2, "Notice: It is exactly half the area of a rectangle with the same base and height.\n")


def same_perimeter_different_areas() -> None:
    """Show all whole-number rectangles with a given even perimeter."""
    p = get_int("\n  Enter an even perimeter (4 to 40): ", min_val=4, max_val=40)
    if p % 2 != 0:
        print("  Please enter an even number so length + breadth is a whole number.\n")
        return

    half = p // 2
    print(f"\n--- All Whole-Number Rectangles with Perimeter = {p} ---")
    print(f"  (Since 2 × (l + b) = {p}, we need l + b = {half})\n")
    print(f"  {'Length':<8} | {'Breadth':<8} | {'Perimeter':<10} | Area")
    print(f"  {'-'*8}-+-{'-'*8}-+-{'-'*10}-+--------")

    best_area = 0
    best_pair = (0, 0)
    for b in range(1, half // 2 + 1):
        l = half - b
        area = l * b
        if area > best_area:
            best_area = area
            best_pair = (l, b)
        shape = " (Square)" if l == b else ""
        print(f"  {l:<8} | {b:<8} | {p:<10} | {area} sq. units{shape}")

    print(f"\n  Key Insight: Maximum area ({best_area} sq. units) occurs at {best_pair[0]} × {best_pair[1]}.\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 6",
        "Perimeter and Area (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose an activity:")
        print("    1. Rectangle: Perimeter, Area & Grid")
        print("    2. Square: Perimeter, Area & Grid")
        print("    3. Triangle: Area (Half of a Rectangle)")
        print("    4. Same Perimeter, Different Areas Puzzle")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-4): ", min_val=0, max_val=4)
        if choice == 0:
            print("\n  Keep measuring smartly! Goodbye.\n")
            break
        if choice == 1:
            explore_rectangle()
        elif choice == 2:
            explore_square()
        elif choice == 3:
            explore_triangle()
        elif choice == 4:
            same_perimeter_different_areas()


if __name__ == "__main__":
    main()