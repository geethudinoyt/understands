# Example — "Make it like a comic book"

## User says
> "Make the landing page look like a comic book."

## Literal misreading (what NOT to do)
Split the page into a grid of comic panels and put a superhero image on top.

## Decoded intent
A **comic-cover visual language**: bold ink outlines (2–4px near-black), flat saturated colors, halftone dot patterns, hard offset shadows without blur, speed lines or burst shapes, speech-bubble/caption shapes for callouts, a hand-lettered/comic display face, high-energy diagonals. Not "panels" unless the user explicitly asks for a panels layout.

## What the skill does
1. **Memory:** `resolve "comic book" --domain web` → none yet.
2. **Classify:** whole visual identity → high stakes.
3. **Two tiny HTML demos, same copy:**
   - A — **Comic cover:** cream paper, ink borders, red/yellow/blue flat blocks, halftone overlay, offset shadows, "POW" burst used once as a focal point, comic display face (licensed).
   - B — **Manga ink:** black/white with one red accent, screentone shading, speed lines behind the hero, stricter grid.
4. **Ask:** "Comic cover (colorful, pop) / Manga ink (b&w + red) / something else?" via the question tool.
5. **Build chosen direction:** apply the ink/halftone/shadow system through tokens; keep body text readable (avoid comic fonts for paragraphs); keep buttons and focus states accessible; use one burst as focal point, not everywhere.
6. **Verify:** screenshot desktop + mobile; check text contrast over halftone; keyboard focus; hover/press states feel "comic" but remain visible.
7. **Learn after confirmation:**

```bash
python scripts/memory.py set "comic book" \
  --means "bold ink outlines, flat saturated colors, halftone dots, hard offset shadows, speed lines, comic display type, energetic layout" \
  --avoid "a grid of comic panels; superhero stock art pasted on" \
  --domain web \
  --evidence "user confirmed comic-cover demo A" \
  --confidence 0.85
```
