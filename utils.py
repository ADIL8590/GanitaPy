import os
os.system("")
"""
Shared helper utilities for GanitaPy (NCERT Ganita Prakash, Classes 6–8).
Provides consistent terminal formatting and safe user input handling.
"""


def print_header(title: str, subtitle: str = "") -> None:
    """Print a clean, uniform header for each chapter program."""
    width = max(len(title), len(subtitle), 50) + 4
    border = "=" * width
    print(f"\n{border}")
    print(f"  {title}")
    if subtitle:
        print(f"  {subtitle}")
    print(f"{border}\n")


def print_step(step_num: int, text: str) -> None:
    """Print a numbered step-by-step explanation line."""
    print(f"  Step {step_num}: {text}")


def get_int(prompt: str, min_val: int | None = None, max_val: int | None = None) -> int:
    """Safely prompt the user for an integer within optional bounds."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val is not None and value < min_val:
                print(f"  Please enter a number >= {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"  Please enter a number <= {max_val}.")
                continue
            return value
        except ValueError:
            print("  Invalid input. Please enter a whole number.")


def get_float(prompt: str, min_val: float | None = None, max_val: float | None = None) -> float:
    """Safely prompt the user for a decimal/float number within optional bounds."""
    while True:
        try:
            value = float(input(prompt).strip())
            if min_val is not None and value < min_val:
                print(f"  Please enter a number >= {min_val}.")
                continue
            if max_val is not None and value > max_val:
                print(f"  Please enter a number <= {max_val}.")
                continue
            return value
        except ValueError:
            print("  Invalid input. Please enter a valid number.")