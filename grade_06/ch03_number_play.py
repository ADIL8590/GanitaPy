"""
GanitaPy - Class 6, Chapter 3: Number Play (NCERT Ganita Prakash)
Interactive explorer for palindromes, Kaprekar's 6174, Collatz sequence, and supercells.
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_int, print_header, print_step


def check_palindrome() -> None:
    num = get_int("\n  Enter a positive whole number: ", min_val=0)
    s = str(num)
    rev = s[::-1]
    print(f"\n--- Palindrome Check: {num} ---")
    print_step(1, f"Forward:  {s}")
    print_step(2, f"Reversed: {rev}")
    if s == rev:
        print_step(3, f"Yes! {num} is a palindrome.\n")
    else:
        print_step(3, f"No, {num} is not a palindrome.\n")


def kaprekar_routine() -> None:
    """Demonstrate Kaprekar's routine reaching 6174 for 4-digit numbers."""
    num = get_int("\n  Enter a 4-digit number (not all digits same, e.g. 3524): ", min_val=1000, max_val=9999)
    if len(set(str(num))) == 1:
        print("\n  All digits are identical, so the difference becomes 0. Try a number with at least two different digits.\n")
        return

    print(f"\n--- Kaprekar's Routine starting from {num} ---")
    current = num
    steps = 0
    while current != 6174 and steps < 10:
        digits = f"{current:04d}"
        desc = int("".join(sorted(digits, reverse=True)))
        asc = int("".join(sorted(digits)))
        next_val = desc - asc
        steps += 1
        print_step(steps, f"{desc:04d} - {asc:04d} = {next_val:04d}")
        current = next_val

    print(f"\n  Reached Kaprekar's constant 6174 in {steps} step(s)!\n")


def collatz_sequence() -> None:
    """Generate the Collatz (3n + 1) sequence down to 1."""
    n = get_int("\n  Enter a starting number (1 to 1000): ", min_val=1, max_val=1000)
    seq = [n]
    current = n
    while current != 1:
        if current % 2 == 0:
            current //= 2
        else:
            current = 3 * current + 1
        seq.append(current)

    print(f"\n--- Collatz Sequence starting from {n} ---")
    print_step(1, "Rule: If even, divide by 2. If odd, multiply by 3 and add 1.")
    print_step(2, f"Sequence ({len(seq) - 1} steps): {' → '.join(map(str, seq))}")
    print_step(3, f"Highest number reached: {max(seq)}\n")


def find_supercells() -> None:
    """Find numbers in a row that are strictly greater than their immediate neighbors."""
    count = get_int("\n  How many numbers are in your row? (3 to 10): ", min_val=3, max_val=10)
    nums = []
    for i in range(1, count + 1):
        nums.append(get_int(f"  Enter number {i}: "))

    supercells = []
    for i, val in enumerate(nums):
        left_ok = (i == 0) or (val > nums[i - 1])
        right_ok = (i == len(nums) - 1) or (val > nums[i + 1])
        if left_ok and right_ok:
            supercells.append((i + 1, val))

    print(f"\n--- Supercells in {nums} ---")
    print_step(1, "A supercell is strictly greater than its immediate left and right neighbors.")
    if supercells:
        formatted = ", ".join(f"{val} (position {pos})" for pos, val in supercells)
        print_step(2, f"Supercell(s) found: {formatted}\n")
    else:
        print_step(2, "No supercells found (neighboring numbers may be equal).\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 3",
        "Number Play (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose an activity:")
        print("    1. Check a Palindromic Number")
        print("    2. Explore Kaprekar's Constant (6174)")
        print("    3. Trace the Collatz Sequence")
        print("    4. Find Supercells in a Row")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-4): ", min_val=0, max_val=4)
        if choice == 0:
            print("\n  Keep playing with numbers! Goodbye.\n")
            break
        if choice == 1:
            check_palindrome()
        elif choice == 2:
            kaprekar_routine()
        elif choice == 3:
            collatz_sequence()
        elif choice == 4:
            find_supercells()


if __name__ == "__main__":
    main()