# Teacher's Guide: Class 6 — Chapter 3: Number Play
*(GanitaPy Supplementary Resource | NCERT Ganita Prakash)*

## Purpose
This guide helps teachers run **Number Play** as an engaging discovery lesson with zero coding required. Students can use the companion script (`grade_06/ch03_number_play.py`) to test palindromes, verify Kaprekar's magic number `6174`, trace Collatz sequences, and check supercells.

## Core Learning Outcomes
By the end of this chapter, students should be able to:
- Identify **supercells** in a row or grid by comparing each number with its immediate neighbors.
- Recognize and construct **palindromic numbers** (numbers that read the same forward and backward).
- Apply **Kaprekar's routine** (largest digit arrangement minus smallest digit arrangement) to reach `6174`.
- Follow iterative rules like the **Collatz conjecture** ($n/2$ for even, $3n+1$ for odd) carefully without arithmetic slips.

## Classroom Transaction (No-Code / Low-Tech Flow)
1. **Warm-up — Supercell Line (5 min):** Write a row of 6 numbers on the board, e.g., `12, 45, 30, 30, 50, 18`. Ask students to circle every number that is strictly bigger than the numbers right next to it (`45` and `50`).
2. **Palindrome Hunt (5 min):** Ask students to write down a 3-digit palindrome (like `121`, `343`, or `909`) and compare with their partner.
3. **The 6174 Mystery (15 min):** Have each student pick any 4-digit number where not all digits are identical. Tell them to:
   - Arrange the digits from **largest to smallest**.
   - Arrange the digits from **smallest to largest**.
   - Subtract the smaller from the larger, then repeat with the result.
   Ask the class what number everyone eventually hits (`6174`), then verify tricky cases using Option 2 in the companion tool.
4. **Reflection Question (5 min):** *"Can a row of 5 numbers have two supercells right next to each other?"* (Answer: No—if two neighbors are compared, the smaller one cannot be greater than the larger one.)

## Quick Reference for Teachers
| Concept | Simple Rule | Example |
| :--- | :--- | :--- |
| Palindrome | Same forward and backward | `1331` reversed is `1331` |
| Supercell | Greater than immediate neighbor(s) | In `4, 9, 2`, `9` is a supercell |
| Kaprekar (6174) | Largest − smallest digits, repeat | `3524 → 5432 − 2345 = 3087 → ... → 6174` |
| Collatz | Even → `÷2`; Odd → `×3 + 1` | `6 → 3 → 10 → 5 → 16 → 8 → 4 → 2 → 1` |

## Common Student Misconceptions
- **Forgetting leading zeros in Kaprekar's routine:** For numbers like `0999` (from `1000 − 0001`), students sometimes drop the leading zero and treat it as a 3-digit number. Remind them to always keep all 4 digit places.
- **Boundary errors with supercells:** Students often skip the first and last numbers in a row, thinking they lack a neighbor. Clarify that edge numbers only need to beat their *single* neighbor.