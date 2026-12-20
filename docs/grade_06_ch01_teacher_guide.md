# Teacher's Guide: Class 6 — Chapter 1: Patterns in Mathematics
*(GanitaPy Supplementary Resource | NCERT Ganita Prakash)*

## Purpose
This guide helps teachers introduce **Patterns in Mathematics** without needing any programming background. Students can run the companion interactive activity (`grade_06/ch01_patterns.py`) to test rules, verify predictions, and visualize how sequences grow.

## Core Learning Outcomes
By the end of this chapter, students should be able to:
- Identify the rule behind a given number sequence.
- Distinguish between **additive growth** (counting, odd, even) and **multiplicative/recursive growth** (powers of 2, Virahanka/Fibonacci).
- Relate visual dot arrangements to **triangular numbers** and **square numbers**.
- Discover connections between patterns (for example, adding consecutive odd numbers always produces a square number).

## Classroom Transaction (No-Code / Low-Tech Flow)
1. **Warm-up (5 min):** Write `1, 3, 5, 7, __, __` on the board. Ask students what comes next and *why*.
2. **Predict Before Running (10 min):** Divide the class into pairs. Give each pair one pattern from the list below and ask them to predict the 6th and 7th terms before checking:
   - Counting numbers (`1, 2, 3, 4...`)
   - Odd numbers (`1, 3, 5, 7...`)
   - Even numbers (`2, 4, 6, 8...`)
   - Triangular numbers (`1, 3, 6, 10...`)
   - Square numbers (`1, 4, 9, 16...`)
   - Powers of 2 (`1, 2, 4, 8...`)
   - Virahanka / Fibonacci numbers (`1, 2, 3, 5, 8...`)
3. **Hands-on Discovery (10 min):** Use pebbles, chalk dots, or the companion tool to display the first 5 terms. Ask students to physically rearrange the dots of consecutive triangular numbers to form a square.
4. **Reflection Question (5 min):** *"If you add the first 10 odd numbers together, what will the sum be without adding them one by one?"* (Answer: $10^2 = 100$.)

## Quick Reference for Teachers
| Pattern | First 6 Terms | Simple Rule |
| :--- | :--- | :--- |
| Counting | 1, 2, 3, 4, 5, 6 | Add 1 |
| Odd | 1, 3, 5, 7, 9, 11 | Start at 1, add 2 |
| Even | 2, 4, 6, 8, 10, 12 | Start at 2, add 2 |
| Triangular | 1, 3, 6, 10, 15, 21 | Add 2, then 3, then 4... |
| Square | 1, 4, 9, 16, 25, 36 | Multiply a number by itself |
| Powers of 2 | 1, 2, 4, 8, 16, 32 | Double the previous term |
| Virahanka | 1, 2, 3, 5, 8, 13 | Add the previous two terms |

## Common Student Misconceptions
- **Confusing the rule with the term:** Some students think `1, 4, 9, 16` increases by `3` because the first jump is `3`. Remind them to check *every* consecutive pair.
- **Skipping the starting rule:** When asked for the rule of `1, 3, 5, 7`, students often say "add 2" without specifying "start at 1" (which distinguishes it from even numbers).