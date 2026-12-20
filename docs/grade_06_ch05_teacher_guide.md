# Teacher's Guide: Class 6 — Chapter 5: Prime Time
*(GanitaPy Supplementary Resource | NCERT Ganita Prakash)*

## Purpose
This guide helps teachers teach **Prime Time** using simple factor lists and the classic Sieve of Eratosthenes—no coding background needed. Students can use the companion script (`grade_06/ch05_prime_time.py`) to verify factor trees, generate prime lists, and test co-prime pairs.

## Core Learning Outcomes
By the end of this chapter, students should be able to:
- Distinguish between **prime numbers** (exactly 2 factors), **composite numbers** (more than 2 factors), and **1** (neither).
- Find all prime numbers up to 100 using the **Sieve of Eratosthenes**.
- Express any composite number as a product of its **prime factors** (factor tree / division ladder).
- Identify **co-prime** pairs (numbers whose only common factor is `1`).

## Classroom Transaction (No-Code / Low-Tech Flow)
1. **Warm-up — Array Challenge (5 min):** Ask students how many different rectangles they can make with `12` tiles (`1×12`, `2×6`, `3×4` $\rightarrow$ composite) versus `7` tiles (only `1×7` $\rightarrow$ prime).
2. **Sieve of Eratosthenes (12 min):** Hand out or draw a 1–50 grid on the board:
   - Cross out `1` (neither prime nor composite).
   - Circle `2`, cross out all other multiples of `2`.
   - Circle `3`, cross out all other multiples of `3`.
   - Repeat for `5` and `7`.
   Verify the remaining circled numbers using Option 3 in the companion tool.
3. **Factor Tree Race (8 min):** Write `24`, `36`, and `60` on the board. Have two groups split `24` differently (`4×6` vs `3×8`) and notice that both end up with the exact same prime building blocks (`2 × 2 × 2 × 3`).
4. **Co-prime Check (5 min):** Ask: *"Can two composite numbers be co-prime?"* (Answer: Yes! For example, `8` and `9` are both composite, yet their only common factor is `1`.)

## Quick Reference for Teachers
| Term | Definition | Example |
| :--- | :--- | :--- |
| Prime | Exactly 2 factors (1 and itself) | `2, 3, 5, 7, 11, 13` |
| Composite | More than 2 factors | `4, 6, 8, 9, 10, 12` |
| Special Number | Only 1 factor | `1` (neither prime nor composite) |
| Prime Factorization | Writing a number as a product of primes | $36 = 2 \times 2 \times 3 \times 3$ |
| Co-prime Pair | Two numbers with HCF = 1 | `8` and `15` |

## Common Student Misconceptions
- **Thinking `1` is prime:** Emphasize the strict definition—a prime must have **exactly two** distinct factors.
- **Thinking all odd numbers are prime:** Point to `9` ($3 \times 3$), `15` ($3 \times 5$), and `21` ($3 \times 7$), and remind students that **`2`** is the only even prime.