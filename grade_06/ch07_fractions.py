"""
GanitaPy - Class 6, Chapter 7: Fractions (NCERT Ganita Prakash)
Interactive explorer with boxed color-coded terminal strips and an offline
HTML/SVG live visualizer (NEP 2020 & NCF-SE 2023 aligned).
"""

import math
import sys
import tempfile
import webbrowser
from pathlib import Path

# Allow importing utils.py from the parent GanitaPy folder when run standalone
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_int, print_header, print_step

# ANSI terminal colors (supported natively in VS Code PowerShell terminal)
GREEN_BG = "\033[42;97m"   # Shaded part: white text on green background
GRAY_BG = "\033[100;37m"   # Unshaded part: light text on dark gray background
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def draw_boxed_strip(num: int, den: int, label: str = "Bar") -> None:
    """Render clearly separated, numbered, color-coded fraction boxes."""
    whole_parts = num // den
    rem = num % den

    if whole_parts > 3 or den > 15:
        print(f"    {label}: {whole_parts} full whole(s) + {rem}/{den} (use Option 4 for large visuals)")
        return

    bars = []
    for _ in range(whole_parts):
        bars.append((den, den))
    if rem > 0 or whole_parts == 0:
        bars.append((rem, den))

    print(f"\n    {CYAN}{label} ({num}/{den}){RESET}")
    for idx, (shaded, total) in enumerate(bars, start=1):
        border = "    " + ("+-----" * total) + "+"
        cells = "    "
        for i in range(1, total + 1):
            if i <= shaded:
                cells += f"|{GREEN_BG}  {i:<2} {RESET}"
            else:
                cells += f"|{GRAY_BG}  {i:<2} {RESET}"
        cells += "|"

        tag = " (1 whole)" if shaded == total else f" ({shaded} shaded, {total - shaded} unshaded)"
        if len(bars) > 1:
            print(f"    Whole #{idx}{tag}:")
        print(border)
        print(cells)
        print(border)
    print(f"    Legend: {GREEN_BG}  {RESET} Shaded ({num})   {GRAY_BG}  {RESET} Unshaded ({max(0, len(bars)*den - num)})\n")


def simplify_and_visualize() -> None:
    """Simplify a fraction, show mixed-number form, and draw boxed visual strips."""
    num = get_int("\n  Enter numerator (0-100): ", min_val=0, max_val=100)
    den = get_int("  Enter denominator (1-20): ", min_val=1, max_val=20)

    g = math.gcd(num, den)
    s_num, s_den = num // g, den // g

    print(f"\n--- Fraction Explorer: {num}/{den} ---")
    if num < den:
        kind = "Proper Fraction (less than 1 whole)"
    elif num == den:
        kind = "Equal to 1 Whole"
    else:
        kind = "Improper Fraction (greater than 1 whole)"

    print_step(1, f"Classification: {kind}")
    print_step(2, f"HCF of {num} and {den} is {g}.")
    print_step(3, f"Simplest form: {s_num}/{s_den}")

    if num > den:
        whole, rem = divmod(num, den)
        if rem == 0:
            print_step(4, f"Whole number form: {whole}")
        else:
            print_step(4, f"Mixed fraction form: {whole} {rem}/{den}")

    draw_boxed_strip(num, den, f"Original Fraction {num}/{den}")
    if g > 1:
        draw_boxed_strip(s_num, s_den, f"Equivalent Simplest Form {s_num}/{s_den}")


def compare_two_fractions() -> None:
    """Compare two fractions visually and using a common denominator (LCM)."""
    print("\n  First Fraction:")
    n1 = get_int("    Numerator (0-100): ", min_val=0, max_val=100)
    d1 = get_int("    Denominator (1-20): ", min_val=1, max_val=20)

    print("  Second Fraction:")
    n2 = get_int("    Numerator (0-100): ", min_val=0, max_val=100)
    d2 = get_int("    Denominator (1-20): ", min_val=1, max_val=20)

    lcm = math.lcm(d1, d2)
    eq1 = n1 * (lcm // d1)
    eq2 = n2 * (lcm // d2)

    print(f"\n--- Comparing {n1}/{d1} and {n2}/{d2} ---")
    print_step(1, f"LCM of denominators ({d1}, {d2}) = {lcm}")
    print_step(2, f"Like fractions: {n1}/{d1} = {eq1}/{lcm}  and  {n2}/{d2} = {eq2}/{lcm}")

    if eq1 > eq2:
        verdict = f"{n1}/{d1} > {n2}/{d2}"
    elif eq1 < eq2:
        verdict = f"{n1}/{d1} < {n2}/{d2}"
    else:
        verdict = f"{n1}/{d1} = {n2}/{d2} (Equivalent fractions!)"

    print_step(3, f"Result: {YELLOW}{verdict}{RESET}")
    draw_boxed_strip(n1, d1, f"First: {n1}/{d1}")
    draw_boxed_strip(n2, d2, f"Second: {n2}/{d2}")


def add_or_subtract_fractions() -> None:
    """Add or subtract two fractions step by step with visual output."""
    op_choice = get_int("\n  Choose operation (1 = Add, 2 = Subtract): ", min_val=1, max_val=2)
    op_sym = "+" if op_choice == 1 else "-"

    print("  First Fraction:")
    n1 = get_int("    Numerator (0-100): ", min_val=0, max_val=100)
    d1 = get_int("    Denominator (1-20): ", min_val=1, max_val=20)

    print("  Second Fraction:")
    n2 = get_int("    Numerator (0-100): ", min_val=0, max_val=100)
    d2 = get_int("    Denominator (1-20): ", min_val=1, max_val=20)

    lcm = math.lcm(d1, d2)
    eq1 = n1 * (lcm // d1)
    eq2 = n2 * (lcm // d2)

    res_num = eq1 + eq2 if op_choice == 1 else eq1 - eq2
    print(f"\n--- Compute: {n1}/{d1} {op_sym} {n2}/{d2} ---")
    print_step(1, f"Find LCM({d1}, {d2}) = {lcm}")
    print_step(2, f"Convert to like fractions: {eq1}/{lcm} {op_sym} {eq2}/{lcm}")
    print_step(3, f"Combine numerators: ({eq1} {op_sym} {eq2})/{lcm} = {res_num}/{lcm}")

    if res_num == 0:
        print_step(4, "Simplified answer: 0\n")
        return

    sign = "-" if res_num < 0 else ""
    abs_num = abs(res_num)
    g = math.gcd(abs_num, lcm)
    s_num, s_den = abs_num // g, lcm // g

    if g > 1:
        print_step(4, f"Divide top & bottom by HCF ({g}): {sign}{s_num}/{s_den}")
    else:
        print_step(4, f"Already in simplest form: {sign}{s_num}/{s_den}")

    if s_num > s_den:
        whole, rem = divmod(s_num, s_den)
        print_step(5, f"Mixed fraction form: {sign}{whole} {rem}/{s_den}" if rem else f"Whole number: {sign}{whole}")

    if res_num >= 0:
        draw_boxed_strip(s_num, s_den, f"Answer: {s_num}/{s_den}")


def open_live_html_visualizer() -> None:
    """Launch an interactive, offline HTML fraction strip lab in the default browser."""
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>GanitaPy — Live Fraction Strip Explorer (Class 6, Ch 7)</title>
<style>
  body { font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f1f5f9; max-width: 820px; margin: 32px auto; padding: 0 20px; }
  h1 { color: #38bdf8; margin-bottom: 4px; }
  .sub { color: #94a3b8; margin-top: 0; margin-bottom: 24px; }
  .card { background: #1e293b; border-radius: 14px; padding: 20px 24px; box-shadow: 0 8px 24px rgba(0,0,0,0.35); margin-bottom: 20px; }
  .controls { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 16px; }
  label { display: block; font-size: 0.9rem; color: #cbd5e1; margin-bottom: 6px; }
  input[type=range] { width: 100%; accent-color: #22c55e; }
  .big-frac { font-size: 2rem; font-weight: 700; color: #4ade80; text-align: center; margin: 12px 0; }
  .strip-wrap { display: flex; flex-direction: column; gap: 10px; margin: 16px 0; }
  .strip { display: flex; border: 2px solid #e2e8f0; border-radius: 8px; overflow: hidden; height: 64px; }
  .cell { flex: 1; display: flex; align-items: center; justify-content: center; font-weight: 700; border-right: 2px solid #e2e8f0; transition: background 0.25s; }
  .cell:last-child { border-right: none; }
  .shaded { background: linear-gradient(135deg, #22c55e, #16a34a); color: #fff; }
  .unshaded { background: #334155; color: #94a3b8; }
  .legend { display: flex; gap: 20px; font-size: 0.95rem; color: #cbd5e1; margin-top: 8px; }
  .dot { display: inline-block; width: 14px; height: 14px; border-radius: 4px; vertical-align: middle; margin-right: 6px; }
  .meta { color: #fde047; font-weight: 600; text-align: center; }
</style>
</head>
<body>
  <h1>GanitaPy Live Fraction Strip Lab</h1>
  <p class="sub">NCERT Ganita Prakash · Class 6, Chapter 7: Fractions (NEP 2020 &amp; NCF-SE 2023)</p>
  <div class="card">
    <div class="controls">
      <div>
        <label>Numerator (Shaded parts): <strong id="nVal">5</strong></label>
        <input id="num" type="range" min="0" max="24" value="5">
      </div>
      <div>
        <label>Denominator (Equal parts per whole): <strong id="dVal">7</strong></label>
        <input id="den" type="range" min="1" max="12" value="7">
      </div>
    </div>
    <div class="big-frac" id="fracText">5 / 7</div>
    <div class="meta" id="metaText"></div>
    <div class="strip-wrap" id="strips"></div>
    <div class="legend">
      <span><span class="dot" style="background:#22c55e"></span>Shaded parts</span>
      <span><span class="dot" style="background:#334155; border:1px solid #94a3b8"></span>Unshaded parts</span>
    </div>
  </div>
<script>
  const gcd = (a, b) => b === 0 ? a : gcd(b, a % b);
  const numEl = document.getElementById('num');
  const denEl = document.getElementById('den');
  function render() {
    const n = parseInt(numEl.value, 10);
    const d = parseInt(denEl.value, 10);
    document.getElementById('nVal').textContent = n;
    document.getElementById('dVal').textContent = d;
    const g = gcd(n, d);
    const sn = n / g, sd = d / g;
    let info = n < d ? "Proper Fraction" : (n === d ? "Equal to 1 Whole" : `Improper Fraction = ${Math.floor(n/d)} ${n%d ? (n%d)+'/'+d : ''}`);
    if (g > 1) info += `  |  Simplest form: ${sn}/${sd}`;
    document.getElementById('fracText').textContent = `${n} / ${d}  =  ${(n/d*100).toFixed(1)}%`;
    document.getElementById('metaText').textContent = info;
    const wrap = document.getElementById('strips');
    wrap.innerHTML = '';
    const wholes = Math.max(1, Math.ceil(n / d));
    let remaining = n;
    for (let w = 0; w < wholes; w++) {
      const strip = document.createElement('div');
      strip.className = 'strip';
      for (let i = 1; i <= d; i++) {
        const cell = document.createElement('div');
        const isShaded = remaining > 0;
        cell.className = 'cell ' + (isShaded ? 'shaded' : 'unshaded');
        cell.textContent = isShaded ? `${i}` : '';
        if (isShaded) remaining--;
        strip.appendChild(cell);
      }
      wrap.appendChild(strip);
    }
  }
  numEl.addEventListener('input', render);
  denEl.addEventListener('input', render);
  render();
</script>
</body>
</html>
"""
    out_path = Path(tempfile.gettempdir()) / "ganitapy_ch07_fractions_lab.html"
    out_path.write_text(html, encoding="utf-8")
    webbrowser.open(out_path.as_uri())
    print(f"\n  Opened live interactive Fraction Strip Lab in your browser:\n  {out_path}\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 7",
        "Fractions (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose an activity:")
        print("    1. Explore, Simplify & Visualize (Color-Coded Boxed Strip)")
        print("    2. Compare Two Fractions (Visual + LCM)")
        print("    3. Add or Subtract Two Fractions (Step-by-Step)")
        print("    4. Launch Live Interactive HTML Fraction Strip Lab (Browser)")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-4): ", min_val=0, max_val=4)
        if choice == 0:
            print("\n  Keep splitting wholes equally! Goodbye.\n")
            break
        if choice == 1:
            simplify_and_visualize()
        elif choice == 2:
            compare_two_fractions()
        elif choice == 3:
            add_or_subtract_fractions()
        elif choice == 4:
            open_live_html_visualizer()


if __name__ == "__main__":
    main()