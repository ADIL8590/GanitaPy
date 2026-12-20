"""
GanitaPy - Class 6, Chapter 2: Lines and Angles (NCERT Ganita Prakash)
Interactive explorer for angle classification, pairs, and turn measurements.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_float, get_int, print_header, print_step


def classify_angle(deg: float) -> tuple[str, str]:
    """Return the angle type and a short geometric description."""
    if deg == 0:
        return "Zero Angle", "No turn at all; both rays overlap."
    if 0 < deg < 90:
        return "Acute Angle", "Smaller than a right angle (less than a quarter turn)."
    if deg == 90:
        return "Right Angle", "Exactly one quarter turn (like the corner of a notebook)."
    if 90 < deg < 180:
        return "Obtuse Angle", "Between a quarter turn and a half turn."
    if deg == 180:
        return "Straight Angle", "Exactly half a turn; forms a straight line."
    if 180 < deg < 360:
        return "Reflex Angle", "More than half a turn, less than a full turn."
    if deg == 360:
        return "Complete Angle", "One full turn back to the starting ray."
    return "Multi-Turn Angle", f"More than one full rotation ({deg // 360:.0f} full turn(s) + {deg % 360:.1f}°)."


def explore_single_angle() -> None:
    deg = get_float("\n  Enter an angle in degrees (0 to 360): ", min_val=0, max_val=360)
    kind, desc = classify_angle(deg)
    fraction = deg / 360
    print(f"\n--- {deg}° ---")
    print_step(1, f"Type: {kind}")
    print_step(2, desc)
    print_step(3, f"Fraction of a full turn: {fraction:.3f} ({deg:g}/360)")
    print()


def explore_angle_pairs() -> None:
    a = get_float("\n  Enter the first angle (0 to 180): ", min_val=0, max_val=180)
    b = get_float("  Enter the second angle (0 to 180): ", min_val=0, max_val=180)
    total = a + b
    print(f"\n--- Pair: {a:g}° and {b:g}° ---")
    print_step(1, f"Sum = {a:g}° + {b:g}° = {total:g}°")

    if total == 90:
        print_step(2, "Complementary pair! Together they form a right angle (90°).")
    elif total == 180:
        print_step(2, "Supplementary pair! Together they form a straight angle (180°).")
    else:
        print_step(2, "Neither complementary (90°) nor supplementary (180°).")

    if a < 90:
        print_step(3, f"Complement of {a:g}° is {90 - a:g}°.")
    if a < 180:
        print_step(3, f"Supplement of {a:g}° is {180 - a:g}°.")
    print()


def clock_hand_angle() -> None:
    """Compute the smaller angle between hour and minute hands on a 12-hour clock."""
    hour = get_int("\n  Enter hour (1-12): ", min_val=1, max_val=12) % 12
    minute = get_int("  Enter minute (0-59): ", min_val=0, max_val=59)

    hour_angle = hour * 30 + minute * 0.5
    minute_angle = minute * 6
    diff = abs(hour_angle - minute_angle)
    smaller = min(diff, 360 - diff)
    kind, _ = classify_angle(smaller)

    print(f"\n--- Clock at {hour or 12}:{minute:02d} ---")
    print_step(1, f"Hour hand is at {hour_angle:g}° from 12.")
    print_step(2, f"Minute hand is at {minute_angle:g}° from 12.")
    print_step(3, f"Smaller angle between hands: {smaller:g}° ({kind}).\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 2",
        "Lines and Angles (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose an activity:")
        print("    1. Classify an Angle (0°–360°)")
        print("    2. Check Complementary & Supplementary Pairs")
        print("    3. Find the Angle on a Clock")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-3): ", min_val=0, max_val=3)
        if choice == 0:
            print("\n  Keep measuring turns! Goodbye.\n")
            break
        if choice == 1:
            explore_single_angle()
        elif choice == 2:
            explore_angle_pairs()
        elif choice == 3:
            clock_hand_angle()


if __name__ == "__main__":
    main()