"""
GanitaPy - Class 6, Chapter 1: Patterns in Mathematics (NCERT Ganita Prakash)
Interactive explorer for foundational number sequences.
"""

import sys
from pathlib import Path

# Allow importing utils.py from the parent GanitaPy folder when run standalone
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_int, print_header, print_step


def counting_numbers(n: int) -> list[int]:
    return list(range(1, n + 1))


def odd_numbers(n: int) -> list[int]:
    return [2 * i - 1 for i in range(1, n + 1)]


def even_numbers(n: int) -> list[int]:
    return [2 * i for i in range(1, n + 1)]


def triangular_numbers(n: int) -> list[int]:
    return [i * (i + 1) // 2 for i in range(1, n + 1)]


def square_numbers(n: int) -> list[int]:
    return [i * i for i in range(1, n + 1)]


def powers_of_two(n: int) -> list[int]:
    return [2**i for i in range(n)]


def virahanka_numbers(n: int) -> list[int]:
    """Also known as the Fibonacci sequence: 1, 2, 3, 5, 8, ..."""
    seq = [1, 2]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


PATTERNS = {
    1: ("Counting Numbers", "1, 2, 3, 4, ...", counting_numbers, "Add 1 to the previous term."),
    2: ("Odd Numbers", "1, 3, 5, 7, ...", odd_numbers, "Start at 1 and add 2 each time."),
    3: ("Even Numbers", "2, 4, 6, 8, ...", even_numbers, "Start at 2 and add 2 each time."),
    4: ("Triangular Numbers", "1, 3, 6, 10, ...", triangular_numbers, "Sum of first n counting numbers: n(n+1)/2."),
    5: ("Square Numbers", "1, 4, 9, 16, ...", square_numbers, "Multiply a counting number by itself: n × n."),
    6: ("Powers of 2", "1, 2, 4, 8, ...", powers_of_two, "Double the previous term each time."),
    7: ("Virahanka (Fibonacci) Numbers", "1, 2, 3, 5, 8, ...", virahanka_numbers, "Add the previous two terms together."),
}


def show_dot_visual(seq: list[int], name: str) -> None:
    """Simple ASCII visual for small sequences."""
    print(f"\n  Visual Check ({name}, first {min(len(seq), 5)} terms):")
    for idx, val in enumerate(seq[:5], start=1):
        print(f"    Term {idx} ({val:2d}): " + "● " * val)


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 1",
        "Patterns in Mathematics (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose a number pattern to explore:")
        for key, (name, example, _, _) in PATTERNS.items():
            print(f"    {key}. {name} ({example})")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-7): ", min_val=0, max_val=7)
        if choice == 0:
            print("\n  Keep noticing patterns! Goodbye.\n")
            break

        terms = get_int("  How many terms should we generate? (1-15): ", min_val=1, max_val=15)
        name, _, func, rule = PATTERNS[choice]
        seq = func(terms)

        print(f"\n--- {name} ---")
        print_step(1, f"Rule: {rule}")
        print_step(2, f"First {terms} terms: {', '.join(map(str, seq))}")

        if choice == 4 and terms >= 2:
            print_step(3, "Fun fact: Adding consecutive triangular numbers gives square numbers!")
            pairs = [f"{seq[i]} + {seq[i+1]} = {seq[i] + seq[i+1]}" for i in range(min(4, len(seq) - 1))]
            print(f"          Try it: {';  '.join(pairs)}")
        elif choice == 2 and terms >= 2:
            print_step(3, "Fun fact: The sum of the first n odd numbers is always n²!")
            running = sum(seq)
            print(f"          Sum of these {terms} odd numbers = {running} ({terms}²)")

        if choice in (1, 2, 3, 4, 5):
            show_dot_visual(seq, name)

        print()


if __name__ == "__main__":
    main()