import json
import streamlit as st
import streamlit.components.v1 as components

CHOREOGRAPHY = [
    [0.5, 0.25, "burst", "normal",  [255, 80, 70]],
    [1.0, 0.50, "burst", "normal",  [70, 210, 255]],
    [1.5, 0.75, "burst", "normal",  [255, 195, 70]],
    [2.4, 0.34, "ring",  "strobe",  [190, 115, 255]],
    [2.7, 0.66, "ring",  "strobe",  [95, 255, 175]],
    [4.1, 0.50, "heart", "strobe",  [255, 95, 165]],
    [5.4, 0.28, "burst", "crackle", [255, 195, 70]],
    [5.9, 0.72, "burst", "crackle", [80, 215, 255]],
    [7.1, 0.38, "willow","willow",  [255, 205, 105]],
    [7.6, 0.62, "willow","willow",  [255, 205, 105]],
    [9.1, 0.22, "ring",  "crackle", [195, 110, 255]],
    [9.5, 0.50, "heart", "crackle", [255, 90, 110]],
    [9.9, 0.78, "ring",  "crackle", [110, 255, 175]],
    [11.8, 0.20, "willow", "willow", [255, 205, 105]],
    [12.0, 0.80, "willow", "willow", [255, 205, 105]],
    [12.4, 0.35, "ring",   "strobe", [255, 85, 85]],
    [12.4, 0.65, "ring",   "strobe", [80, 215, 255]],
    [12.8, 0.50, "heart",  "crackle",[255, 195, 70]],
    [13.2, 0.28, "burst",  "crackle",[195, 110, 255]],
    [13.2, 0.72, "burst",  "crackle",[110, 255, 175]],
    [13.7, 0.50, "willow", "willow", [255, 205, 105]],
]

HEIGHT = 860
POPUP_MESSAGE = "Happiee new years y'all 🥳👽✨🗣️"


def build_html(choreography: list, height: int, popup_message: str) -> str:
    choreo_json = json.dumps(choreography)
    popup_json = json.dumps(popup_message)
    return f"""<!doctype html>
<html>
<head>
  <meta charset="utf-8" />
  <style>
    html, body {{
      margin: 0;
      padding: 0;
      width: 100%;
      height: {height}px;
      overflow: hidden;
      background: #040814;
      font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
    }}
    canvas {{
      display: block;
      width: 100%;
      height: {height}px;
    }}
    .popup-backdrop {{
      position: fixed;
      inset: 0;
      display: flex;
      align-items: center;
      justify-content: center;
      background: rgba(3, 6, 16, 0.35);
      backdrop-filter: blur(3px);
      z-index: 20;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.35s ease;
    }}
    .popup-backdrop.show {{
      opacity: 1;
      pointer-events: auto;
    }}
    .popup-card {{
      max-width: min(90vw, 480px);
      padding: 26px 30px;
      border-radius: 20px;
      background: linear-gradient(155deg, rgba(16, 24, 48, 0.92), rgba(8, 12, 26, 0.94));
      border: 1px solid rgba(165, 198, 255, 0.32);
      box-shadow: 0 24px 70px rgba(0, 0, 0, 0.65), 0 0 40px rgba(95, 155, 255, 0.18);
      text-align: center;
      color: #f4f7ff;
      transform: translateY(14px) scale(0.96);
      transition: transform 0.35s cubic-bezier(0.2, 0.9, 0.25, 1);
    }}
    .popup-backdrop.show .popup-card {{
      transform: translateY(0) scale(1);
    }}
    .popup-text {{
      margin: 0 0 18px;
      font-size: clamp(1.25rem, 3.2vw, 1.8rem);
      font-weight: 700;
      line-height: 1.3;
      letter-spacing: 0.01em;
      text-shadow: 0 2px 18px rgba(120, 185, 255, 0.35);
    }}
    .popup-btn {{
      appearance: none;
      border: 1px solid rgba(255, 220, 145, 0.55);
      background: linear-gradient(135deg, rgba(255, 195, 85, 0.26), rgba(110, 175, 255, 0.22));
      color: #fff8e6;
      font-size: 0.92rem;
      font-weight: 600;
      padding: 9px 22px;
      border-radius: 999px;
      cursor: pointer;
    }}
    .popup-btn:hover {{
      background: linear-gradient(135deg, rgba(255, 205, 105, 0.38), rgba(125, 190, 255, 0.32));
    }}
    .reopen-btn {{
      position: fixed;
      right: 16px;
      bottom: 16px;
      z-index: 15;
      appearance: none;
      border: 1px solid rgba(170, 200, 255, 0.28);
      background: rgba(10, 16, 34, 0.72);
      color: #e7efff;
      font-size: 0.8rem;
      padding: 7px 13px;
      border-radius: 999px;
      cursor: pointer;
      backdrop-filter: blur(6px);
    }}
  </style>
</head>
<body>
  <canvas id="c"></canvas>

  <div id="popup" class="popup-backdrop" role="dialog" aria-modal="true">
    <div class="popup-card">
      <p id="popupText" class="popup-text"></p>
      <button id="closePopup" class="popup-btn" type="button">Let's go</button>
    </div>
  </div>
  <button id="reopenPopup" class="reopen-btn" type="button">Show greeting</button>

  <script>
    const POPUP_MESSAGE = {popup_json};
    const popupEl = document.getElementById("popup");
    const popupTextEl = document.getElementById("popupText");
    const closeBtn = document.getElementById("closePopup");
    const reopenBtn = document.getElementById("reopenPopup");
    popupTextEl.textContent = POPUP_MESSAGE;

    function openPopup() {{ popupEl.classList.add("show"); }}
    function closePopup() {{ popupEl.classList.remove("show"); }}

    closeBtn.addEventListener("click", closePopup);
    reopenBtn.addEventListener("click", openPopup);
    popupEl.addEventListener("click", (e) => {{ if (e.target === popupEl) closePopup(); }});
    setTimeout(openPopup, 700);

    const canvas = document.getElementById("c");
    const ctx = canvas.getContext("2d");

    // Offscreen layers: static sky + persistent trail buffer
    const skyCanvas = document.createElement("canvas");
    const skyCtx = skyCanvas.getContext("2d");
    const trailCanvas = document.createElement("canvas");
    const trailCtx = trailCanvas.getContext("2d");

    let stars = [];
    let buildings = [];

    function seedSky(w, h) {{
      stars = Array.from({{ length: Math.min(240, Math.floor((w * h) / 4200)) }}, () => ({{
        x: Math.random() * w,
        y: Math.random() * h * 0.78,
        r: Math.random() * 1.45 + 0.35,
        phase: Math.random() * Math.PI * 2,
        speed: Math.random() * 2.2 + 0.8,
        tint: Math.random() < 0.2 ? [195, 220, 255] : (Math.random() < 0.15 ? [255, 236, 200] : [245, 248, 255]),
      }}));

      const horizonY = h * 0.90;
      buildings = [];
      let bx = -20;
      while (bx < w + 40) {{
        const bw = 26 + Math.random() * 58;
        const bh = 28 + Math.random() * 115;
        const lit = Math.random() < 0.65;
        const winCols = Math.max(1, Math.floor((bw - 10) / 11));
        const winRows = Math.max(1, Math.floor((bh - 14) / 14));
        const windows = [];
        if (lit) {{
          for (let r = 0; r < winRows; r++) {{
            for (let c = 0; c < winCols; c++) {{
              if (Math.random() < 0.24) {{
                windows.push({{
                  wx: bx + 6 + c * 11,
                  wy: horizonY - bh + 8 + r * 14,
                  warm: Math.random() < 0.78,
                }});
              }}
            }}
          }}
        }}
        buildings.push({{ x: bx, y: horizonY - bh, w: bw, h: bh, windows }});
        bx += bw + (Math.random() < 0.25 ? 8 : 1);
      }}

      // Render sky gradient, Milky Way band, and moon into skyCanvas
      skyCanvas.width = w;
      skyCanvas.height = h;
      const grad = skyCtx.createLinearGradient(0, 0, 0, h);
      grad.addColorStop(0.00, "#030612");
      grad.addColorStop(0.36, "#081229");
      grad.addColorStop(0.72, "#101f3d");
      grad.addColorStop(0.92, "#1b2846");
      grad.addColorStop(1.00, "#0b111e");
      skyCtx.fillStyle = grad;
      skyCtx.fillRect(0, 0, w, h);

      // Subtle diagonal Milky Way band
      skyCtx.save();
      skyCtx.translate(w * 0.5, h * 0.34);
      skyCtx.rotate(-0.38);
      const mw = skyCtx.createRadialGradient(0, 0, 20, 0, 0, Math.max(w, h) * 0.55);
      mw.addColorStop(0.0, "rgba(135, 165, 225, 0.08)");
      mw.addColorStop(0.5, "rgba(95, 125, 190, 0.035)");
      mw.addColorStop(1.0, "rgba(0, 0, 0, 0)");
      skyCtx.fillStyle = mw;
      skyCtx.fillRect(-w, -h * 0.5, w * 2, h);
      skyCtx.restore();

      // Soft crescent/full moon with atmospheric halo
      const mx = w * 0.84, my = h * 0.17, mr = 24;
      const halo = skyCtx.createRadialGradient(mx, my, mr * 0.6, mx, my, mr * 5.2);
      halo.addColorStop(0.0, "rgba(235, 244, 255, 0.28)");
      halo.addColorStop(0.45, "rgba(165, 195, 245, 0.08)");
      halo.addColorStop(1.0, "rgba(0, 0, 0, 0)");
      skyCtx.fillStyle = halo;
      skyCtx.beginPath();
      skyCtx.arc(mx, my, mr * 5.2, 0, Math.PI * 2);
      skyCtx.fill();

      skyCtx.fillStyle = "rgba(246, 249, 255, 0.92)";
      skyCtx.beginPath();
      skyCtx.arc(mx, my, mr, 0, Math.PI * 2);
      skyCtx.fill();

      // Horizon atmospheric glow
      const hGlow = skyCtx.createLinearGradient(0, h * 0.68, 0, h);
      hGlow.addColorStop(0.0, "rgba(38, 58, 96, 0.0)");
      hGlow.addColorStop(0.75, "rgba(52, 72, 112, 0.22)");
      hGlow.addColorStop(1.0, "rgba(10, 14, 24, 0.85)");
      skyCtx.fillStyle = hGlow;
      skyCtx.fillRect(0, h * 0.68, w, h * 0.32);
    }}

    function resize() {{
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = canvas.clientWidth || window.innerWidth;
      const h = {height};
      canvas.width = Math.floor(w * dpr);
      canvas.height = Math.floor(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      trailCanvas.width = w;
      trailCanvas.height = h;
      seedSky(w, h);
      return {{ w, h }};
    }}
    let {{ w: W, h: H }} = resize();
    window.addEventListener("resize", () => ({{ w: W, h: H }} = resize()));

    const GOLD = [255, 202, 102];
    const PALETTE = [
      [255, 82, 72],
      [255, 192, 68],
      [75, 212, 255],
      [196, 112, 255],
      [105, 255, 172],
      [255, 115, 185],
    ];
    const CHOREOGRAPHY = {choreo_json};

    let rockets = [], sparks = [], flashes = [];
    let startTime = performance.now();
    let cueIdx = 0;
    let last = performance.now();

    const rand = (a, b) => a + Math.random() * (b - a);
    const pick = (arr) => arr[Math.floor(Math.random() * arr.length)];

    function makeGlowSprite(rgb, size = 48) {{
      const g = document.createElement("canvas");
      g.width = g.height = size;
      const gc = g.getContext("2d");
      const r = size / 2;
      const grad = gc.createRadialGradient(r, r, 0, r, r, r);
      grad.addColorStop(0.0, "rgba(255, 252, 240, 0.95)");
      grad.addColorStop(0.22, `rgba(${{rgb[0]}}, ${{rgb[1]}}, ${{rgb[2]}}, 0.65)`);
      grad.addColorStop(0.6, `rgba(${{rgb[0]}}, ${{rgb[1]}}, ${{rgb[2]}}, 0.16)`);
      grad.addColorStop(1.0, `rgba(${{rgb[0]}}, ${{rgb[1]}}, ${{rgb[2]}}, 0.0)`);
      gc.fillStyle = grad;
      gc.fillRect(0, 0, size, size);
      return g;
    }}

    const glowSprites = new Map();
    function getGlow(rgb) {{
      const key = rgb.join(",");
      if (!glowSprites.has(key)) glowSprites.set(key, makeGlowSprite(rgb));
      return glowSprites.get(key);
    }}

    class Spark {{
      constructor(x, y, vx, vy, color, life, effect = "normal", size = 2.0, isSub = false) {{
        this.x = x; this.y = y;
        this.vx = vx; this.vy = vy;
        this.color = color;
        this.life = life; this.maxLife = life;
        this.effect = effect;
        this.size = size;
        this.isSub = isSub;
        this.phase = rand(0, Math.PI * 2);
        this.cracked = false;
        this.history = [[x, y]];
      }}
      update(scale, subOut) {{
        const isWillow = this.effect === "willow";
        const drag = isWillow ? 0.958 : (this.isSub ? 0.91 : 0.976);
        const grav = isWillow ? 0.068 : (this.isSub ? 0.15 : 0.115);

        this.vx = this.vx * Math.pow(drag, scale) + rand(-0.025, 0.025) * scale;
        this.vy = this.vy * Math.pow(drag, scale) + grav * scale;
        this.x += this.vx * scale;
        this.y += this.vy * scale;
        this.life -= scale;

        this.history.push([this.x, this.y]);
        const maxHist = isWillow ? 16 : (this.isSub ? 4 : 9);
        if (this.history.length > maxHist) this.history.shift();

        if (this.effect === "crackle" && !this.isSub && !this.cracked && this.life <= this.maxLife * 0.25) {{
          this.cracked = true;
          flashes.push({{ x: this.x, y: this.y, r: 28, alpha: 0.45, color: [255, 245, 210] }});
          for (let i = 0; i < 6; i++) {{
            const a = rand(0, Math.PI * 2);
            const s = rand(1.1, 3.8);
            subOut.push(new Spark(
              this.x, this.y,
              Math.cos(a) * s, Math.sin(a) * s,
              [255, 248, 215], rand(9, 16), "normal", 1.2, true
            ));
          }}
        }}
        return this.life > 0;
      }}
      draw(tSec, targetCtx) {{
        const t = Math.max(0, this.life / this.maxLife);
        let alpha = Math.pow(t, 0.72);
        if (this.effect === "strobe") {{
          alpha *= (0.2 + 0.8 * Math.pow(0.5 + 0.5 * Math.sin(tSec * 42 + this.phase), 2));
        }}
        if (alpha < 0.02) return;

        const [r, g, b] = this.color;
        const heat = Math.pow(t, 2.4);
        const cr = Math.min(255, Math.round(r + (255 - r) * heat * 0.75));
        const cg = Math.min(255, Math.round(g + (255 - g) * heat * 0.75));
        const cb = Math.min(255, Math.round(b + (255 - b) * heat * 0.75));

        if (this.history.length > 1) {{
          for (let i = 1; i < this.history.length; i++) {{
            const frac = i / this.history.length;
            targetCtx.strokeStyle = `rgba(${{cr}},${{cg}},${{cb}},${{(alpha * frac * 0.78).toFixed(3)}})`;
            targetCtx.lineWidth = Math.max(0.6, this.size * frac * (this.effect === "willow" ? 1.15 : 0.95));
            targetCtx.lineCap = "round";
            targetCtx.beginPath();
            targetCtx.moveTo(this.history[i - 1][0], this.history[i - 1][1]);
            targetCtx.lineTo(this.history[i][0], this.history[i][1]);
            targetCtx.stroke();
          }}
        }}

        if (!this.isSub && alpha > 0.25) {{
          const sprite = getGlow(this.color);
          const sz = (this.effect === "willow" ? 26 : 18) * (0.6 + 0.5 * alpha);
          targetCtx.globalAlpha = Math.min(0.55, alpha * 0.45);
          targetCtx.drawImage(sprite, this.x - sz / 2, this.y - sz / 2, sz, sz);
          targetCtx.globalAlpha = 1;
        }}
      }}
    }}

    function explode(x, y, color, pattern, effect) {{
      flashes.push({{ x, y, r: 105, alpha: 0.34, color }});
      if (pattern === "ring") {{
        const n = 68, baseSpeed = rand(4.2, 5.4);
        for (let i = 0; i < n; i++) {{
          const a = (i / n) * Math.PI * 2 + rand(-0.02, 0.02);
          const spd = baseSpeed * rand(0.92, 1.06);
          sparks.push(new Spark(x, y, Math.cos(a) * spd, Math.sin(a) * spd, color, rand(48, 72), effect, 2.0));
        }}
      }} else if (pattern === "heart") {{
        const n = 90;
        for (let i = 0; i < n; i++) {{
          const t = (i / n) * Math.PI * 2;
          const hx = 16 * Math.pow(Math.sin(t), 3);
          const hy = -(13 * Math.cos(t) - 5 * Math.cos(2 * t) - 2 * Math.cos(3 * t) - Math.cos(4 * t));
          const jitter = rand(0.94, 1.06);
          sparks.push(new Spark(x, y, hx * 0.25 * jitter, hy * 0.25 * jitter, color, rand(56, 82), effect, 2.1));
        }}
      }} else if (pattern === "willow" || effect === "willow") {{
        const n = 135;
        for (let i = 0; i < n; i++) {{
          const a = rand(0, Math.PI * 2);
          const spd = Math.pow(rand(0.25, 1.0), 0.55) * rand(3.5, 6.2);
          sparks.push(new Spark(x, y, Math.cos(a) * spd, Math.sin(a) * spd, GOLD, rand(85, 130), "willow", 2.1));
        }}
      }} else {{
        const n = 115;
        for (let i = 0; i < n; i++) {{
          const a = rand(0, Math.PI * 2);
          const spd = Math.pow(rand(0.15, 1.0), 0.5) * rand(2.2, 7.2);
          sparks.push(new Spark(x, y, Math.cos(a) * spd, Math.sin(a) * spd, color, rand(42, 76), effect, 2.0));
        }}
      }}
    }}

    class Rocket {{
      constructor(x, pattern = "burst", effect = "normal", color = null) {{
        this.x = x ?? rand(W * 0.14, W * 0.86);
        this.y = H * 0.90;
        this.vx = rand(-1.0, 1.0);
        this.vy = -Math.sqrt(2 * 0.145 * (H * rand(0.50, 0.72)));
        this.color = color || pick(PALETTE);
        this.pattern = pattern;
        this.effect = effect;
        this.trail = [];
      }}
      update(scale) {{
        this.trail.push([this.x, this.y]);
        if (this.trail.length > 14) this.trail.shift();
        this.x += this.vx * scale + rand(-0.08, 0.08) * scale;
        this.y += this.vy * scale;
        this.vy += 0.145 * scale;
        if (this.vy >= -0.6) {{
          explode(this.x, this.y, this.color, this.pattern, this.effect);
          return false;
        }}
        return true;
      }}
      draw(targetCtx) {{
        for (let i = 1; i < this.trail.length; i++) {{
          const f = i / this.trail.length;
          targetCtx.strokeStyle = `rgba(255, 225, 175, ${{(f * 0.55).toFixed(3)}})`;
          targetCtx.lineWidth = Math.max(1, f * 2.4);
          targetCtx.beginPath();
          targetCtx.moveTo(this.trail[i - 1][0], this.trail[i - 1][1]);
          targetCtx.lineTo(this.trail[i][0], this.trail[i][1]);
          targetCtx.stroke();
        }}
        const g = getGlow(this.color);
        targetCtx.globalAlpha = 0.7;
        targetCtx.drawImage(g, this.x - 9, this.y - 9, 18, 18);
        targetCtx.globalAlpha = 1;
      }}
    }}

    canvas.addEventListener("pointerdown", (e) => {{
      const rect = canvas.getBoundingClientRect();
      const pat = pick(["burst", "ring", "heart", "willow"]);
      const eff = pat === "willow" ? "willow" : pick(["normal", "crackle", "strobe"]);
      rockets.push(new Rocket(e.clientX - rect.left, pat, eff));
    }});

    function loop(now) {{
      const scale = Math.min(2, (now - last) / (1000 / 60));
      last = now;
      const elapsed = (now - startTime) / 1000;

      // 1. Base night sky
      ctx.globalCompositeOperation = "source-over";
      ctx.drawImage(skyCanvas, 0, 0, W, H);

      // 2. Twinkling stars
      for (const s of stars) {{
        const tw = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(elapsed * s.speed + s.phase));
        ctx.fillStyle = `rgba(${{s.tint[0]}}, ${{s.tint[1]}}, ${{s.tint[2]}}, ${{tw.toFixed(3)}})`;
        ctx.beginPath();
        ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
        ctx.fill();
      }}

      // 3. Schedule choreography & ambient bursts
      while (cueIdx < CHOREOGRAPHY.length && elapsed >= CHOREOGRAPHY[cueIdx][0]) {{
        const [, xr, pat, eff, col] = CHOREOGRAPHY[cueIdx++];
        rockets.push(new Rocket(W * xr, pat, eff, col));
      }}
      if (elapsed > 15.5 && Math.random() < 0.025 * scale) {{
        const pat = pick(["burst", "ring", "heart", "willow"]);
        const eff = pat === "willow" ? "willow" : pick(["normal", "crackle", "strobe"]);
        rockets.push(new Rocket(null, pat, eff));
      }}

      const nextSub = [];
      rockets = rockets.filter(r => r.update(scale));
      sparks = sparks.filter(s => s.update(scale, nextSub)).concat(nextSub);

      // 4. Decay transparent trail buffer & draw additive fireworks into it
      trailCtx.globalCompositeOperation = "destination-out";
      trailCtx.fillStyle = "rgba(0, 0, 0, 0.22)";
      trailCtx.fillRect(0, 0, W, H);

      trailCtx.globalCompositeOperation = "lighter";
      flashes = flashes.filter(f => {{
        const g = getGlow(f.color);
        trailCtx.globalAlpha = f.alpha;
        trailCtx.drawImage(g, f.x - f.r, f.y - f.r, f.r * 2, f.r * 2);
        trailCtx.globalAlpha = 1;
        f.alpha *= Math.pow(0.84, scale);
        f.r *= Math.pow(1.04, scale);
        return f.alpha > 0.02;
      }});
      rockets.forEach(r => r.draw(trailCtx));
      sparks.forEach(s => s.draw(elapsed, trailCtx));

      ctx.globalCompositeOperation = "lighter";
      ctx.drawImage(trailCanvas, 0, 0, W, H);

      // 5. Distant city skyline silhouette
      ctx.globalCompositeOperation = "source-over";
      for (const b of buildings) {{
        ctx.fillStyle = "#060b16";
        ctx.fillRect(b.x, b.y, b.w, b.h + 120);
        for (const w of b.windows) {{
          ctx.fillStyle = w.warm ? "rgba(255, 214, 130, 0.52)" : "rgba(155, 205, 255, 0.35)";
          ctx.fillRect(w.wx, w.wy, 4, 6);
        }}
      }}

      requestAnimationFrame(loop);
    }}
    requestAnimationFrame(loop);
  </script>
</body>
</html>"""


st.set_page_config(
    page_title="Fireworks",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      [data-testid="stSidebar"],
      [data-testid="collapsedControl"],
      header[data-testid="stHeader"] {
        display: none !important;
      }
      .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(build_html(CHOREOGRAPHY, HEIGHT, POPUP_MESSAGE), height=HEIGHT, scrolling=False)