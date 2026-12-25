# Example — "Don't make it AI slop, use more colors"

## User says
> "It's purple everywhere. Don't make it look like slop, make it better, use more colors."

## Literal misreading (what NOT to do)
Add a second purple, swap Inter for another neutral font, sprinkle some emoji icons, and call it "colorful".

## Decoded intent
The site has the generic AI-template look: one purple/indigo hue everywhere, default typography, emoji icons, flat equal-weight sections, vague copy. "Colorful" means a palette with roles, not rainbow flashing (unless the user's memory says otherwise).

## What the skill does
1. **Check memory:** `resolve "colorful" --domain web` → if nothing stored yet, note "new term".
2. **Classify:** visual identity, high stakes → show, don't just ask.
3. **Research if "design" is fast-moving / user asked for trend:** not needed here; the fix is structural.
4. **Make two tiny HTML demos** with the same copy:
   - A — **Editorial warm:** ink `#14110F` on paper `#FAF6EE`, accent red `#D7263D`, secondary teal `#1B9AAA`, display serif + neutral text face, Lucide icons, asymmetric layout.
   - B — **Neo-brutalist:** white surfaces, thick black borders, hard offset shadows, one acid-yellow accent `#F2E205` + electric blue `#2F6BFF`, chunky display face.
5. **Ask (structured question tool):**
   - "Editorial warm — ink + paper + red/teal"
   - "Neo-brutalist — bold borders, yellow + blue"
   - "Something else — paste a reference"
6. **Apply the chosen direction consistently:** tokens for palette/type/spacing; real SVG icons; states (hover/focus/empty); fix the copy.
7. **Verify:** look at desktop + mobile previews, click buttons, check contrast, check no section is still mono-purple.
8. **Learn (after confirmation):**

```bash
python scripts/memory.py set "colorful" \
  --means "multi-accent palette: primary + secondary + 1-2 accents, real icon set, intentional layout" \
  --avoid "rainbow flashing, single-hue everywhere" \
  --domain web \
  --evidence "user: 'not purple everywhere, don't make it AI slop, use more colors'" \
  --confidence 0.9
```

## Deliverable summary to the user
- Replaced mono-purple with primary/secondary/2 accents and documented roles.
- Swapped emoji for Lucide SVGs; set one display + one text type family.
- Fixed hierarchy: one primary action per view; added hover/focus/empty states.
- Assumption: "better" = visual system + hierarchy + copy, not new features.
- Saved: "colorful" for web = multi-accent palette (not rainbow).
