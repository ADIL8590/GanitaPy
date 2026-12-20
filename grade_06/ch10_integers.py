"""
GanitaPy - Class 6, Chapter 10: The Other Side of Zero (NCERT Ganita Prakash)
Interactive explorer for integers, number line visualizations, additive inverses,
step-by-step operations, and an offline HTML/SVG lab (NEP 2020 & NCF-SE 2023 aligned).
"""

import sys
import tempfile
import webbrowser
from pathlib import Path

# Allow importing utils.py from the parent GanitaPy folder when run standalone
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_int, print_header, print_step


def draw_number_line(position: int, window: int = 10) -> None:
    """Render an ASCII number line showing an integer relative to zero."""
    start = min(-window, position - 2)
    end = max(window, position + 2)

    markers = "   "
    labels = "   "
    for i in range(start, end + 1):
        if i == position:
            markers += " ★ "
        elif i == 0:
            markers += " ‖ "
        else:
            markers += " · "
        labels += f"{i:^3d}"

    print("\n  Number Line Visual (★ = target, ‖ = zero):")
    print(markers)
    print(labels + "\n")


def integer_explorer() -> None:
    """Classify an integer, show its additive inverse, and compute distance from zero."""
    val = get_int("\n  Enter any integer (-50 to 50): ", min_val=-50, max_val=50)
    inverse = -val

    print(f"\n--- Integer Explorer: {val} ---")
    if val > 0:
        kind = "Positive Integer (greater than zero; right/above zero)"
    elif val < 0:
        kind = "Negative Integer (less than zero; left/below zero)"
    else:
        kind = "Zero (neither positive nor negative; the origin)"

    print_step(1, f"Classification: {kind}")
    print_step(2, f"Additive Inverse: {val} + ({inverse}) = 0")
    print_step(3, f"Distance from Zero (Absolute Value): |{val}| = {abs(val)}")
    draw_number_line(val)


def add_subtract_integers() -> None:
    """Walk through integer addition or subtraction as a shift on the number line."""
    start = get_int("\n  Starting integer (-20 to 20): ", min_val=-20, max_val=20)
    op = get_int("  Choose operation (1 = Add, 2 = Subtract): ", min_val=1, max_val=2)
    step = get_int("  Second integer (-20 to 20): ", min_val=-20, max_val=20)

    if op == 1:
        result = start + step
        net_shift = step
        expr = f"{start} + ({step})" if step < 0 else f"{start} + {step}"
    else:
        result = start - step
        net_shift = -step
        expr = f"{start} - ({step})" if step < 0 else f"{start} - {step}"

    print(f"\n--- Compute: {expr} ---")
    print_step(1, f"Start at {start} on the number line.")
    if op == 2 and step < 0:
        print_step(2, f"Subtracting a negative ({step}) is the same as adding +{abs(step)}.")
    elif op == 1 and step < 0:
        print_step(2, f"Adding a negative ({step}) moves {abs(step)} unit(s) to the LEFT.")

    direction = "RIGHT" if net_shift > 0 else ("LEFT" if net_shift < 0 else "NO MOVE")
    if net_shift != 0:
        print_step(3, f"Shift {abs(net_shift)} unit(s) to the {direction}.")
    else:
        print_step(3, "Net shift is 0; stay at the starting point.")
    print_step(4, f"Final position: {result}")
    draw_number_line(result)


def open_live_integer_lab() -> None:
    """Launch an offline interactive HTML integer number line lab in the browser."""
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>GanitaPy — Live Integer Number Line Lab (Class 6, Ch 10)</title>
<style>
  body { font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f1f5f9; max-width: 860px; margin: 28px auto; padding: 0 20px; }
  h1 { color: #38bdf8; margin-bottom: 4px; }
  .sub { color: #94a3b8; margin-top: 0; margin-bottom: 20px; }
  .card { background: #1e293b; border-radius: 14px; padding: 24px; box-shadow: 0 8px 24px rgba(0,0,0,0.35); }
  .controls { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 20px; }
  label { display: flex; justify-content: space-between; font-size: 0.95rem; color: #cbd5e1; margin-bottom: 8px; }
  input[type=range] { width: 100%; accent-color: #fde047; }
  .line-box { position: relative; height: 130px; background: #0b1120; border: 1px solid #334155; border-radius: 10px; margin: 16px 0; }
  .axis { position: absolute; top: 68px; left: 24px; right: 24px; height: 3px; background: #94a3b8; }
  .tick { position: absolute; top: 60px; transform: translateX(-50%); text-align: center; font-size: 0.72rem; color: #64748b; }
  .tick-line { width: 2px; height: 16px; background: #475569; margin: 0 auto 4px; }
  .tick-zero .tick-line { height: 26px; background: #fde047; margin-top: -5px; }
  .tick-zero { color: #fde047; font-weight: 700; font-size: 0.85rem; }
  .marker { position: absolute; top: 24px; transform: translateX(-50%); font-size: 1.4rem; transition: left 0.25s ease; }
  .stats { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 16px; }
  .stat { background: #334155; padding: 12px; border-radius: 8px; text-align: center; }
  .stat small { display: block; color: #94a3b8; margin-bottom: 4px; }
  .stat strong { color: #4ade80; font-size: 1.15rem; }
</style>
</head>
<body>
  <h1>GanitaPy Live Integer Lab</h1>
  <p class="sub">NCERT Ganita Prakash · Class 6, Chapter 10: The Other Side of Zero (NEP 2020 &amp; NCF-SE 2023)</p>
  <div class="card">
    <div class="controls">
      <div>
        <label><span>Start Position:</span> <strong id="sVal">-3</strong></label>
        <input id="start" type="range" min="-10" max="10" value="-3">
      </div>
      <div>
        <label><span>Shift (Add / Subtract):</span> <strong id="dVal">+5</strong></label>
        <input id="delta" type="range" min="-10" max="10" value="5">
      </div>
    </div>
    <div class="line-box" id="line"></div>
    <div class="stats">
      <div class="stat"><small>Expression</small><strong id="exprText">-3 + 5 = 2</strong></div>
      <div class="stat"><small>Additive Inverse of Result</small><strong id="invText">-2</strong></div>
      <div class="stat"><small>Distance from Zero</small><strong id="distText">2</strong></div>
    </div>
  </div>
<script>
  const startEl = document.getElementById('start');
  const deltaEl = document.getElementById('delta');
  const line = document.getElementById('line');
  const MIN = -20, MAX = 20;

  function pct(v) { return 4 + ((v - MIN) / (MAX - MIN)) * 92; }

  function render() {
    const s = parseInt(startEl.value, 10);
    const d = parseInt(deltaEl.value, 10);
    const r = s + d;
    document.getElementById('sVal').textContent = s;
    document.getElementById('dVal').textContent = (d >= 0 ? '+' : '') + d;
    const expr = d >= 0 ? `${s} + ${d} = ${r}` : `${s} - ${Math.abs(d)} = ${r}`;
    document.getElementById('exprText').textContent = expr;
    document.getElementById('invText').textContent = -r;
    document.getElementById('distText').textContent = Math.abs(r);

    let html = '<div class="axis"></div>';
    for (let i = MIN; i <= MAX; i++) {
      const showNum = (i % 5 === 0 || i === 0);
      html += `<div class="tick ${i === 0 ? 'tick-zero' : ''}" style="left:${pct(i)}%">
        <div class="tick-line"></div>${showNum ? i : ''}
      </div>`;
    }
    html += `<div class="marker" style="left:${pct(s)}%; opacity:0.45;" title="Start">●</div>`;
    html += `<div class="marker" style="left:${pct(r)}%; color:#4ade80;" title="Result">★</div>`;
    line.innerHTML = html;
  }
  startEl.addEventListener('input', render);
  deltaEl.addEventListener('input', render);
  render();
</script>
</body>
</html>
"""
    out_path = Path(tempfile.gettempdir()) / "ganitapy_ch10_integers_lab.html"
    out_path.write_text(html, encoding="utf-8")
    webbrowser.open(out_path.as_uri())
    print(f"\n  Opened Live Integer Number Line Lab in your browser:\n  {out_path}\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 10",
        "The Other Side of Zero (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose an activity:")
        print("    1. Integer Explorer (Classification, Inverse & Number Line)")
        print("    2. Add or Subtract Integers (Step-by-Step Shift)")
        print("    3. Launch Live Interactive HTML Integer Lab (Browser)")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-3): ", min_val=0, max_val=3)
        if choice == 0:
            print("\n  Keep exploring beyond zero! Goodbye.\n")
            break
        if choice == 1:
            integer_explorer()
        elif choice == 2:
            add_subtract_integers()
        elif choice == 3:
            open_live_integer_lab()


if __name__ == "__main__":
    main()