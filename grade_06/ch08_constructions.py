"""
GanitaPy - Class 6, Chapter 8: Playing with Constructions (NCERT Ganita Prakash)
Interactive explorer for compass-and-ruler constructions: circles, rectangles,
squares, and an offline HTML/SVG live construction lab (NEP 2020 & NCF-SE 2023 aligned).
"""

import math
import sys
import tempfile
import webbrowser
from pathlib import Path

# Allow importing utils.py from the parent GanitaPy folder when run standalone
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_float, get_int, print_header, print_step


def circle_and_arcs() -> None:
    """Explore circle properties and compass-setting steps."""
    r = get_float("\n  Enter compass opening / radius (in cm, 0.5 to 20): ", min_val=0.5, max_val=20)
    d = 2 * r
    c = 2 * math.pi * r

    print(f"\n--- Circle Construction (Radius = {r:g} cm) ---")
    print_step(1, f"Fix the pointer on a ruler at 0 cm and open the pencil tip to {r:g} cm.")
    print_step(2, "Mark a centre point O on your notebook.")
    print_step(3, "Place the pointer firmly at O and rotate the pencil one full turn (360°).")
    print_step(4, f"Diameter = 2 × r = {d:g} cm  |  Circumference ≈ {c:.2f} cm")
    print_step(5, f"Note: Every point on the circle is at the exact same distance ({r:g} cm) from O.\n")


def square_and_rectangle_steps() -> None:
    """Walk through compass-and-ruler construction steps for a rectangle or square."""
    choice = get_int("\n  Choose shape (1 = Square, 2 = Rectangle): ", min_val=1, max_val=2)

    if choice == 1:
        side = get_float("  Enter side length (in cm, 1 to 15): ", min_val=1, max_val=15)
        diag = side * math.sqrt(2)
        print(f"\n--- Constructing a Square (Side = {side:g} cm) ---")
        print_step(1, f"Draw a base line segment AB = {side:g} cm using a ruler.")
        print_step(2, "Construct a 90° right angle at A and at B using a protractor or set square.")
        print_step(3, f"Mark D on the ray from A and C on the ray from B such that AD = BC = {side:g} cm.")
        print_step(4, f"Join C to D. Verify: CD should equal {side:g} cm and all four angles = 90°.")
        print_step(5, f"Diagonal check: AC = BD ≈ {diag:.2f} cm (both diagonals are equal).\n")
    else:
        length = get_float("  Enter length (in cm, 1 to 20): ", min_val=1, max_val=20)
        breadth = get_float("  Enter breadth (in cm, 1 to 15): ", min_val=1, max_val=15)
        diag = math.sqrt(length**2 + breadth**2)
        print(f"\n--- Constructing a Rectangle ({length:g} cm × {breadth:g} cm) ---")
        print_step(1, f"Draw base line segment AB = {length:g} cm using a ruler.")
        print_step(2, "At A and B, construct perpendicular rays (90° angles).")
        print_step(3, f"Cut arcs of radius {breadth:g} cm on the rays to mark D (above A) and C (above B).")
        print_step(4, f"Join D to C. Check: opposite sides are equal (CD = {length:g} cm).")
        print_step(5, f"Diagonal check: AC = BD ≈ {diag:.2f} cm.\n")


def wavy_and_petal_check() -> None:
    """Explore equilateral triangle / intersecting-circle geometry from the chapter."""
    r = get_float("\n  Enter radius for two equal intersecting circles (cm, 1 to 15): ", min_val=1, max_val=15)
    print(f"\n--- Intersecting Circles Construction (Radius = {r:g} cm) ---")
    print_step(1, f"Draw a line segment AB = {r:g} cm.")
    print_step(2, f"With centre A and radius {r:g} cm, draw a circle (or arc above AB).")
    print_step(3, f"With centre B and the SAME radius {r:g} cm, draw another circle passing through A.")
    print_step(4, "Label the intersection point above AB as C.")
    print_step(5, f"Join A–C and B–C. You get an equilateral triangle: AB = BC = CA = {r:g} cm.")
    print_step(6, "Each interior angle of triangle ABC is exactly 60°!\n")


def open_live_html_lab() -> None:
    """Launch an interactive offline HTML/SVG construction studio in the browser."""
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>GanitaPy — Live Construction Lab (Class 6, Ch 8)</title>
<style>
  body { font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f1f5f9; max-width: 860px; margin: 28px auto; padding: 0 20px; }
  h1 { color: #38bdf8; margin-bottom: 4px; }
  .sub { color: #94a3b8; margin-top: 0; margin-bottom: 20px; }
  .card { background: #1e293b; border-radius: 14px; padding: 20px 24px; box-shadow: 0 8px 24px rgba(0,0,0,0.35); }
  .tabs { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 18px; }
  button { background: #334155; color: #e2e8f0; border: 1px solid #475569; padding: 8px 16px; border-radius: 8px; cursor: pointer; font-weight: 600; }
  button.active { background: #0ea5e9; border-color: #38bdf8; color: #0f172a; }
  .controls { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; margin-bottom: 14px; }
  label { font-size: 0.9rem; color: #cbd5e1; display: block; margin-bottom: 4px; }
  input[type=range] { width: 100%; accent-color: #38bdf8; }
  svg { width: 100%; height: 340px; background: #0b1120; border: 1px solid #334155; border-radius: 10px; }
  .note { margin-top: 12px; color: #fde047; font-size: 0.95rem; font-weight: 500; }
</style>
</head>
<body>
  <h1>GanitaPy Live Construction Lab</h1>
  <p class="sub">NCERT Ganita Prakash · Class 6, Chapter 8: Playing with Constructions (NEP 2020 &amp; NCF-SE 2023)</p>
  <div class="card">
    <div class="tabs">
      <button id="btn-circle" class="active" onclick="setMode('circle')">Circle (Compass)</button>
      <button id="btn-rect" onclick="setMode('rect')">Rectangle &amp; Diagonals</button>
      <button id="btn-bisect" onclick="setMode('bisect')">Intersecting Circles (Equilateral Δ)</button>
    </div>
    <div class="controls" id="controls"></div>
    <svg id="canvas" viewBox="0 0 600 320"></svg>
    <div class="note" id="note"></div>
  </div>
<script>
  let mode = 'circle';
  let state = { r: 90, w: 240, h: 140, d: 140 };

  function setMode(m) {
    mode = m;
    document.querySelectorAll('.tabs button').forEach(b => b.classList.remove('active'));
    document.getElementById('btn-' + m).classList.add('active');
    renderControls();
    draw();
  }

  function renderControls() {
    const c = document.getElementById('controls');
    if (mode === 'circle') {
      c.innerHTML = `<div><label>Radius: <strong id="v1">${(state.r/20).toFixed(1)}</strong> cm</label>
        <input type="range" min="30" max="130" value="${state.r}" oninput="state.r=+this.value;document.getElementById('v1').textContent=(state.r/20).toFixed(1);draw()"></div>`;
    } else if (mode === 'rect') {
      c.innerHTML = `
        <div><label>Length (AB): <strong id="v1">${(state.w/30).toFixed(1)}</strong> cm</label>
          <input type="range" min="90" max="360" value="${state.w}" oninput="state.w=+this.value;document.getElementById('v1').textContent=(state.w/30).toFixed(1);draw()"></div>
        <div><label>Breadth (AD): <strong id="v2">${(state.h/30).toFixed(1)}</strong> cm</label>
          <input type="range" min="60" max="220" value="${state.h}" oninput="state.h=+this.value;document.getElementById('v2').textContent=(state.h/30).toFixed(1);draw()"></div>`;
    } else {
      c.innerHTML = `<div><label>Distance AB = Radius: <strong id="v1">${(state.d/25).toFixed(1)}</strong> cm</label>
        <input type="range" min="80" max="160" value="${state.d}" oninput="state.d=+this.value;document.getElementById('v1').textContent=(state.d/25).toFixed(1);draw()"></div>`;
    }
  }

  function draw() {
    const svg = document.getElementById('canvas');
    const note = document.getElementById('note');
    if (mode === 'circle') {
      const r = state.r, cx = 300, cy = 160;
      svg.innerHTML = `
        <circle cx="${cx}" cy="${cy}" r="${r}" fill="rgba(56,189,248,0.12)" stroke="#38bdf8" stroke-width="2.5"/>
        <line x1="${cx}" y1="${cy}" x2="${cx+r}" y2="${cy}" stroke="#4ade80" stroke-width="2.5"/>
        <circle cx="${cx}" cy="${cy}" r="4.5" fill="#fde047"/>
        <circle cx="${cx+r}" cy="${cy}" r="4" fill="#4ade80"/>
        <text x="${cx-16}" y="${cy-8}" fill="#fde047" font-size="14" font-weight="700">O</text>
        <text x="${cx + r/2 - 22}" y="${cy-8}" fill="#4ade80" font-size="13" font-weight="600">r = ${(r/20).toFixed(1)} cm</text>`;
      note.textContent = `Every point on the blue circle is exactly ${(r/20).toFixed(1)} cm from centre O. Diameter = ${(r/10).toFixed(1)} cm.`;
    } else if (mode === 'rect') {
      const w = state.w, h = state.h, x = (600-w)/2, y = (320-h)/2;
      const diag = (Math.hypot(w/30, h/30)).toFixed(2);
      svg.innerHTML = `
        <rect x="${x}" y="${y}" width="${w}" height="${h}" fill="rgba(74,222,128,0.1)" stroke="#4ade80" stroke-width="2.5"/>
        <line x1="${x}" y1="${y}" x2="${x+w}" y2="${y+h}" stroke="#f472b6" stroke-width="2" stroke-dasharray="6,4"/>
        <line x1="${x+w}" y1="${y}" x2="${x}" y2="${y+h}" stroke="#f472b6" stroke-width="2" stroke-dasharray="6,4"/>
        <rect x="${x}" y="${y+h-12}" width="12" height="12" fill="none" stroke="#fde047" stroke-width="1.5"/>
        <rect x="${x+w-12}" y="${y+h-12}" width="12" height="12" fill="none" stroke="#fde047" stroke-width="1.5"/>
        <text x="${x-16}" y="${y+h+14}" fill="#e2e8f0" font-size="14">A</text>
        <text x="${x+w+6}" y="${y+h+14}" fill="#e2e8f0" font-size="14">B</text>
        <text x="${x+w+6}" y="${y-4}" fill="#e2e8f0" font-size="14">C</text>
        <text x="${x-16}" y="${y-4}" fill="#e2e8f0" font-size="14">D</text>`;
      const isSq = Math.abs(w - h) < 2;
      note.textContent = `${isSq ? 'SQUARE' : 'RECTANGLE'}: Equal diagonals AC = BD ≈ ${diag} cm. All 4 corner angles = 90°.`;
    } else {
      const d = state.d, ax = 300 - d/2, bx = 300 + d/2, ay = 205;
      const cx = 300, cy = ay - d * Math.sqrt(3) / 2;
      svg.innerHTML = `
        <circle cx="${ax}" cy="${ay}" r="${d}" fill="none" stroke="#38bdf8" stroke-width="1.8" stroke-dasharray="6,4"/>
        <circle cx="${bx}" cy="${ay}" r="${d}" fill="none" stroke="#a78bfa" stroke-width="1.8" stroke-dasharray="6,4"/>
        <polygon points="${ax},${ay} ${bx},${ay} ${cx},${cy}" fill="rgba(250,204,21,0.12)" stroke="#fde047" stroke-width="2.5"/>
        <circle cx="${ax}" cy="${ay}" r="4" fill="#38bdf8"/>
        <circle cx="${bx}" cy="${ay}" r="4" fill="#a78bfa"/>
        <circle cx="${cx}" cy="${cy}" r="4.5" fill="#fde047"/>
        <text x="${ax-16}" y="${ay+16}" fill="#38bdf8" font-size="14" font-weight="700">A</text>
        <text x="${bx+6}" y="${ay+16}" fill="#a78bfa" font-size="14" font-weight="700">B</text>
        <text x="${cx-5}" y="${cy-10}" fill="#fde047" font-size="14" font-weight="700">C</text>`;
      note.textContent = `Because both circles share radius AB = ${(d/25).toFixed(1)} cm, sides AB = BC = CA and each angle is 60°!`;
    }
  }
  renderControls();
  draw();
</script>
</body>
</html>
"""
    out_path = Path(tempfile.gettempdir()) / "ganitapy_ch08_constructions_lab.html"
    out_path.write_text(html, encoding="utf-8")
    webbrowser.open(out_path.as_uri())
    print(f"\n  Opened Live Construction Lab in your browser:\n  {out_path}\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 8",
        "Playing with Constructions (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose an activity:")
        print("    1. Circle & Compass Settings (Radius, Diameter, Steps)")
        print("    2. Square / Rectangle Construction Steps & Diagonal Check")
        print("    3. Intersecting Circles → Equilateral Triangle (60° each)")
        print("    4. Launch Live Interactive HTML/SVG Construction Lab (Browser)")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-4): ", min_val=0, max_val=4)
        if choice == 0:
            print("\n  Keep constructing accurately! Goodbye.\n")
            break
        if choice == 1:
            circle_and_arcs()
        elif choice == 2:
            square_and_rectangle_steps()
        elif choice == 3:
            wavy_and_petal_check()
        elif choice == 4:
            open_live_html_lab()


if __name__ == "__main__":
    main()