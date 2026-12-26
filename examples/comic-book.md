# Example — "Make it like a comic book"

## User says
> "Make the landing page look like a comic book."

## Literal misreading (what NOT to do)
Split the page into a grid of comic panels and put a superhero image on top.

## Decoded intent
A *hypothesis*, not a fixed theme: the user means the visual language of comics — line quality, colour energy, lettering/typography, texture, page rhythm. Which of those matters for **this** product is discovered by research and the user's words; then the agent invents 2–3 directions and shows the best two.

## What the skill does (method — no preset looks)
1. **Triage:** visual → `demo=yes`, `ask=yes`, `ui_plan` if it is a build; refs = playbook, ui-craft, design-references, fuzzy-terms, questioning.
2. **Memory:** `resolve "comic book" --domain web`; `profile` for working-style preferences.
3. **Research (≤3 searches):** the product category, real comics/print/editorial references, and a wildcard; open them; screenshot if vision is available; write a 5-line reference board (what it does / why it works / quality to borrow / not to copy).
4. **Invent 2–3 direction cards** (name, idea, audience fit, palette roles, type, layout rhythm, shape/elevation, motion signature, borrowed from, risk). Pick the 2 best that differ on ≥4 of 6 axes.
5. **Blank scaffold:** `python scripts/demo.py "<headline>" --subtitle "<same copy>"` → `demo-a.html`, `demo-b.html` unstyled. Design each fully as its direction; same copy in both.
6. **Ask via structured question tool:** Option A — invented name / Option B — invented name / Try again / Something else.
7. **AI-slop audit** the chosen build, check contrast/focus/keyboard and 360/390/768/1024/1440, report verified / not verified.
8. **Learn after confirmation**, e.g.:

```bash
python scripts/memory.py set "comic book" \
  --means "the comic qualities the user confirmed from demo A (e.g. line weight, colour energy, lettering)" \
  --avoid "a grid of comic panels; superhero stock art pasted on" \
  --domain web \
  --evidence "user confirmed the chosen comic direction" \
  --confidence 0.85
```

If the user confirms a way of working (e.g. "always show me two options"), save it as `--kind preference`.
