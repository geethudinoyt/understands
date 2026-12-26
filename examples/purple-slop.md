# Example — "Don't make it AI slop, use more colors"

## User says
> "It's purple everywhere. Don't make it look like slop, make it better, use more colors."

## Literal misreading (what NOT to do)
Add a second purple, swap the font for another neutral one, sprinkle emoji icons, and call it "colorful".

## Decoded intent
The site has the generic AI-template look: one purple/indigo hue everywhere, default typography, emoji icons, flat equal-weight sections, vague copy. "Colorful" means a palette with roles, not rainbow flashing (unless the user's memory says otherwise).

## What the skill does (method — no preset looks)
1. **Triage:** visual + vague → `demo=yes`, `ask=yes`, `ui_plan` if it is a build; refs = playbook, ui-craft, design-references, fuzzy-terms, questioning.
2. **Check memory:** `resolve "colorful" --domain web`; `profile` for working-style preferences. If nothing saved yet, treat it as a new term.
3. **Research (≤3 searches):** category leaders for this kind of product, an adjacent best-in-class product, and a wildcard (editorial/print/illustration/type); open them, screenshot if vision is available; write a 5-line reference board.
4. **Invent 2–3 direction cards** for this brief (name · idea · audience fit · palette roles · type pairing · layout rhythm · shape/elevation · motion signature · borrowed-from · risk). Keep the 2 best-fitting that differ on ≥4 of 6 axes. Do not reuse a default look from an earlier task.
5. **Blank scaffold:** `python scripts/demo.py "<headline>" --subtitle "<same copy>"` → `demo-a.html` + `demo-b.html` (unstyled wireframe). Design each file fully as its direction — same copy, different structure/type/palette roles/feel.
6. **Ask via structured question tool:** Option A — invented name (one-line description) / Option B — invented name / **Try again** / Something else.
7. **AI-slop audit** the chosen build; fix the system; verify at 360/390/768/1024/1440 + states + contrast; report verified / not verified.
8. **Learn after confirmation/correction**, e.g.:

```bash
python scripts/memory.py set "colorful" \
  --means "multi-accent palette: primary + secondary + 1-2 accents, real icon set, intentional layout" \
  --avoid "rainbow flashing, single-hue everywhere" \
  --domain web \
  --evidence "user: 'not purple everywhere, don't make it AI slop, use more colors'" \
  --confidence 0.9
```

If the user confirms a way of working (e.g. "show me two options first"), save it as `--kind preference`.

## Deliverable summary to the user
- What direction was chosen and why it fit the brief/audience.
- What you took (qualities) from which references, and what you avoided.
- Assumptions you made; what was verified / not verified.
- Saved memory only if the user corrected or confirmed something.
