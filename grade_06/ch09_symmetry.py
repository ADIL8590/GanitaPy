"""
GanitaPy - Class 6, Chapter 9: Symmetry (NCERT Ganita Prakash)
Interactive explorer for reflectional (line) symmetry, rotational symmetry,
and a browser-based live symmetry studio (NEP 2020 & NCF-SE 2023 aligned).
"""

import math
import sys
import tempfile
import webbrowser
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils import get_float, get_int, print_header, print_step


def test_word_reflection() -> None:
    """Check if a word or shape string has vertical reflection symmetry."""
    word = input("\n  Enter a word in CAPITAL LETTERS (e.g., MOM, DEED, HAH): ").strip().upper()
    if not word.isalpha():
        print("  Please enter letters only.\n")
        return

    # Check if string matches reversed string
    is_sym = word == word[::-1]
    print(f"\n--- Word Symmetry: {word} ---")
    print_step(1, f"Forward:  {word}")
    print_step(2, f"Backward: {word[::-1]}")
    if is_sym:
        print_step(3, f"YES! '{word}' has vertical reflection symmetry (mirror image).")
    else:
        print_step(3, f"NO. '{word}' does not read the same in a mirror.\n")


def rotational_symmetry_explorer() -> None:
    """Calculate angles of rotational symmetry and order from smallest angle."""
    print("\n--- Rotational Symmetry Calculator ---")
    smallest_angle = get_float("  Enter smallest angle of rotation (e.g., 90, 60, 45, 120): ", min_val=5, max_val=360)

    # Check if it divides 360 cleanly
    if abs(360 % smallest_angle) > 0.001:
        print(f"\n  Note: {smallest_angle:g}° does not divide 360° into a whole number ({360/smallest_angle:.2f}).")
        print("  Real regular shapes must have an integer order.")
        return

    order = round(360 / smallest_angle)
    angles = [round(smallest_angle * i) for i in range(1, order + 1)]

    print_step(1, f"Order of rotational symmetry (matches in one full turn): {order}")
    print_step(2, f"Smallest angle of rotation: {smallest_angle:g}°")
    print_step(3, f"All angles of symmetry in 360° turn: {', '.join(f'{a}°' for a in angles)}\n")


def open_live_symmetry_lab() -> None:
    """Launch an offline interactive HTML/SVG symmetry studio in the browser."""
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>GanitaPy — Live Symmetry Studio (Class 6, Ch 9)</title>
<style>
  body { font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f1f5f9; max-width: 900px; margin: 24px auto; padding: 0 20px; }
  h1 { color: #38bdf8; margin-bottom: 4px; }
  .sub { color: #94a3b8; margin-top: 0; margin-bottom: 18px; }
  .card { background: #1e293b; border-radius: 14px; padding: 20px; box-shadow: 0 8px 24px rgba(0,0,0,0.35); }
  .tabs { display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 16px; }
  button { background: #334155; color: #e2e8f0; border: 1px solid #475569; padding: 8px 14px; border-radius: 8px; cursor: pointer; font-weight: 600; }
  button.active { background: #0ea5e9; border-color: #38bdf8; color: #0f172a; }
  .controls { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; align-items: center; margin-bottom: 14px; }
  label { font-size: 0.9rem; color: #cbd5e1; display: block; margin-bottom: 4px; }
  input[type=range] { width: 100%; accent-color: #38bdf8; }
  .canvas-wrap { display: flex; flex-direction: column; align-items: center; gap: 14px; background: #0b1120; padding: 20px; border-radius: 10px; border: 1px solid #334155; }
  svg { width: 340px; height: 340px; background: #0f172a; border-radius: 8px; box-shadow: inset 0 0 12px rgba(0,0,0,0.5); }
  .info-box { background: rgba(56,189,248,0.1); border-left: 4px solid #38bdf8; padding: 12px 16px; border-radius: 0 8px 8px 0; width: 100%; font-size: 0.95rem; color: #e2e8f0; }
  .grid-cell { stroke: #334155; stroke-width: 0.5; cursor: pointer; }
  .grid-cell.active { fill: #4ade80; }
  .mirror-line { stroke: #fb7185; stroke-width: 2; stroke-dasharray: 6,4; }
</style>
</head>
<body>
  <h1>GanitaPy Live Symmetry Studio</h1>
  <p class="sub">NCERT Ganita Prakash · Class 6, Chapter 9: Symmetry (NEP 2020 &amp; NCF-SE 2023)</p>
  <div class="card">
    <div class="tabs">
      <button id="tab-refl" class="active" onclick="setMode('refl')">Reflection (Line) Symmetry</button>
      <button id="tab-rot" onclick="setMode('rot')">Rotational Symmetry &amp; Angle</button>
    </div>
    <div class="controls" id="controls">
      <div>
        <label>Show Symmetry Lines:</label>
        <select id="lineOption" onchange="draw()">
          <option value="none">None</option>
          <option value="vert" selected>Vertical Mirror Line</option>
          <option value="horiz">Horizontal Mirror Line</option>
          <option value="both">Both Vertical &amp; Horizontal</option>
        </select>
      </div>
      <div id="rot-control" style="display:none;">
        <label>Rotation Angle: <strong id="rotDeg">0</strong>°</label>
        <input type="range" id="rotSlider" min="0" max="360" value="0" oninput="updateAngle(this.value)">
      </div>
    </div>
    <div class="canvas-wrap">
      <svg id="canvas" viewBox="0 0 10 10"></svg>
      <div class="info-box" id="info">Toggle grid squares to build a symmetric pattern across the mirror line.</div>
    </div>
  </div>
<script>
  let mode = 'refl';
  // 10x10 grid states
  let grid = Array.from({length: 10}, () => Array(10).fill(false));

  function setMode(m) {
    mode = m;
    document.getElementById('tab-refl').classList.toggle('active', m === 'refl');
    document.getElementById('tab-rot').classList.toggle('active', m === 'rot');
    document.getElementById('rot-control').style.display = m === 'rot' ? 'block' : 'none';
    if (m === 'rot') {
      document.getElementById('lineOption').value = 'none';
    } else {
      document.getElementById('lineOption').value = 'vert';
    }
    draw();
  }

  function updateAngle(val) {
    document.getElementById('rotDeg').textContent = val;
    const g = document.getElementById('svg-group');
    if (g) g.setAttribute('transform', `rotate(${val} 5 5)`);
  }

  function toggleCell(r, c) {
    grid[r][c] = !grid[r][c];
    if (mode === 'refl') {
      const modeVal = document.getElementById('lineOption').value;
      if (modeVal === 'vert' || modeVal === 'both') grid[r][9-c] = grid[r][c];
      if (modeVal === 'horiz' || modeVal === 'both') grid[9-r][c] = grid[r][c];
    }
    draw();
  }

  function draw() {
    const svg = document.getElementById('canvas');
    const lineOpt = document.getElementById('lineOption').value;
    const rot = document.getElementById('rotDeg').textContent;

    let html = `
      <defs>
        <pattern id="grid" width="1" height="1" patternUnits="userSpaceOnUse">
          <path d="M 1 0 L 0 0 0 1" fill="none" class="grid-cell"/>
        </pattern>
      </defs>
      <rect width="10" height="10" fill="url(#grid)" />
      <g id="svg-group" transform="rotate(${rot} 5 5)">
    `;

    for (let r = 0; r < 10; r++) {
      for (let c = 0; c < 10; c++) {
        if (grid[r][c]) {
          html += `<rect x="${c}" y="${r}" width="1" height="1" fill="#4ade80" onclick="toggleCell(${r},${c})" style="cursor:pointer"/>`;
        } else {
          html += `<rect x="${c}" y="${r}" width="1" height="1" fill="transparent" onclick="toggleCell(${r},${c})" style="cursor:pointer"/>`;
        }
      }
    }
    html += `</g>`;

    // Draw mirror lines
    if (lineOpt === 'vert' || lineOpt === 'both') {
      html += `<line x1="5" y1="0" x2="5" y2="10" class="mirror-line" stroke="#fb7185"/>`;
    }
    if (lineOpt === 'horiz' || lineOpt === 'both') {
      html += `<line x1="0" y1="5" x2="10" y2="5" class="mirror-line" stroke="#38bdf8"/>`;
    }

    svg.innerHTML = html;
    const info = document.getElementById('info');
    if (mode === 'refl') {
      info.textContent = "Click any square to toggle paint. Watch how the mirror line forces exact symmetry on the opposite side!";
    } else {
      info.textContent = `Rotated by ${rot}°. A square has rotational symmetry order 4 (matches at 90°, 180°, 270°, 360°).`;
    }
  }

  draw();
</script>
</body>
</html>
"""
    out_path = Path(tempfile.gettempdir()) / "ganitapy_ch09_symmetry_lab.html"
    out_path.write_text(html, encoding="utf-8")
    webbrowser.open(out_path.as_uri())
    print(f"\n  Opened Live Interactive Symmetry Studio in your browser:\n  {out_path}\n")


def main() -> None:
    print_header(
        "GanitaPy | Class 6 - Chapter 9",
        "Symmetry (NCERT Ganita Prakash)",
    )

    while True:
        print("  Choose an activity:")
        print("    1. Test Word Reflection Symmetry (Vertical Mirror)")
        print("    2. Rotational Symmetry Calculator (Angles & Order)")
        print("    3. Launch Live Interactive HTML/SVG Symmetry Studio (Browser)")
        print("    0. Exit")

        choice = get_int("\n  Enter your choice (0-3): ", min_val=0, max_val=3)
        if choice == 0:
            print("\n  Keep noticing balance around us! Goodbye.\n")
            break
        if choice == 1:
            test_word_reflection()
        elif choice == 2:
            rotational_symmetry_explorer()
        elif choice == 3:
            open_live_symmetry_lab()


if __name__ == "__main__":
    main()