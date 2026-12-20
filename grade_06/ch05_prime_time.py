"""
GanitaPy - Class 6, Chapter 5: Prime Time (NCERT Ganita Prakash)
Interactive explorer for prime/composite numbers, prime factorization, and co-primes.
"""

import math
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_int, print_header, print_step


def find_factors(n: int) -> list[int]:
    """Return all positive factors of n in sorted order."""
    factors = []
    for i in range(1, math.isqrt(n) + 1):
        if n % i == 0:
            factors.append(i)
            if i != n // i:
                factors.append(n // i)
    return sorted(factors)


def prime_factorization(n: int) -> list[int]:
    """Return the prime factors of n (with multiplicity)."""
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def sieve_primes(limit: int) -> list[int]:
    """Generate all prime numbers up to limit using the Sieve of Eratosthenes."""
    if limit < 2:
        return []
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if is_prime[p]:
            for multiple in range(p * p, limit + 1, p):
                is_prime[multiple] = False
    return [i for i, prime in enumerate(is_prime) if prime]


def check_prime_or_composite() -> None:
    n = get_int("\n  Enter a counting number (1-10000): ", min_val=1, max_val=10000)
    factors = find_factors(n)
    print(f"\n--- Factor Check: {n} ---")
    print_step(1, f"All factors: {', '.join(map(str, factors))}")
    print_step(2, f"Total number of factors: {len(factors)}")

    if n == 1:
        print_step(3, "1 is NEITHER prime NOR composite (it has only 1 factor).\n")
    elif len(factors) == 2:
        print_step(3, f"{n} is a PRIME number (exactly 2 factors: 1 and {n}).\n")
    else:
        print_step(3, f"{n} is a COMPOSITE number (more than 2 factors).\n")


def show_prime_factorization() -> None:
    n = get_int("\n  Enter a number to factorize (2-10000): ", min_val=2, max_val=10000)
    pf = prime_factorization(n)
    print(f"\n--- Prime Factorization of {n} ---")
    print_step(1, f"Prime factors: {' × '.join(map(str, pf))}")
    if len(pf) == 1:
        print_step(2, f"{n} is already prime!\n")
    else:
        current = n
        print_step(2, "Division ladder:")
        for p in pf:
            print(f"          {current} ÷ {p} = {current // p}")
            current //= p
        print()


def explore_sieve() -> None:
    limit = get_int("\n  Find all primes up to (2-200): ", min_val=2, max_val=200)
    primes = sieve_primes(limit)
    print(f"\n--- Sieve of Eratosthenes (1 to {limit}) ---")
    print_step(1, f"Found {len(primes)} prime numbers:")
    print(f"          {', '.join(map(str, primes))}\n")


def check_common_factors_and_coprime() -> None:
    a = get_int("\n  Enter first number (1-1000): ", min_val=1, max_val=1000)
    b = get_int("  Enter second number (1-1000): ", min_val=1, max_val=1000)
    fa = set(find_factors(a))
    fb = set(find_factors(b))
    common = sorted(fa & fb)
    hcf = max(common)

    print(f"\n--- Common Factors: {a} and {b} ---")
    print_step(1, f"Common factors: {', '.join(map(str, common))}")
    print_step(2, f"Highest Common Factor (HCF): {hcf}")
    if hcf == 1:
        print_step(3, f"{a} and {b} ARE co-prime (their only common factor is 1).\n")
    else:
        print_step(3, f"{a} and {b} are NOT co-prime.\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 5",
        "Prime Time (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose an activity:")
        print("    1. Check Prime or Composite (with all factors)")
        print("    2. Prime Factorization (with division ladder)")
        print("    3. Generate Primes (Sieve of Eratosthenes)")
        print("    4. Common Factors, HCF & Co-prime Check")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-4): ", min_val=0, max_val=4)
        if choice == 0:
            print("\n  Keep hunting for primes! Goodbye.\n")
            break
        if choice == 1:
            check_prime_or_composite()
        elif choice == 2:
            show_prime_factorization()
        elif choice == 3:
            explore_sieve()
        elif choice == 4:
            check_common_factors_and_coprime()


if __name__ == "__main__":
    main()