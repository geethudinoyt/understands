---
description: Find missing tools or MCPs for this project and suggest free ones (asks before installing)
---
Run the `understands` doctor, then suggest the 1-2 missing capabilities most valuable for this project. Do not install anything without consent (unless the install policy allows a low-risk install, see step 4).

Focus / question (may be empty): $ARGUMENTS

1. Run the doctor (read-only) and read its JSON output:
   - Windows (PowerShell): `python "$env:USERPROFILE\.config\opencode\skills\understands\scripts\doctor.py" --json`
   - macOS/Linux: `python ~/.config/opencode/skills/understands/scripts/doctor.py --json`
   Also read `.understands/project.md` if present, to know what this project needs.
2. From the doctor output + project context (or `$ARGUMENTS` if given), identify the 1–2 capabilities whose absence matters most (e.g. browser/screenshot for UI review, ffmpeg for media, a PDF/OCR/spreadsheet library, an MCP for a service the project uses). Don't list everything missing — only what would change the output.
3. For each gap: research ONE free, trusted candidate (<= 2 searches; GitHub/registries; `reference/capability-research.md`), check it is current, has a licence, least-privilege permissions, and say whether it is local or cloud.
4. Check the current install policy: `python scripts/toggle.py policy` (default `ask`; `auto-low-risk` allows installing without asking ONLY when the candidate is free + open-source + local + needs no account/API key + standard install + easily reversible). In all other cases ask via the structured question tool:
   - Gap: what you cannot do now.
   - Candidate: name + source link; what it does.
   - What changes for the output: concrete effect on the result.
   - Without it: your fallback and what quality is lost.
   - Cost / permissions / risk; then: "May I install it?" with options Install / Skip / Tell me more.
5. Only after permission: install using the host's current mechanics. For OpenCode MCP servers prefer `python scripts/mcp_config.py add <name> --command "..."` (or `--url ...`), which backs up the config and prints the remove command; for packages use the project's package manager. Verify on a tiny sample, then tell the user in simple words what changed and how to undo it.
6. Reply briefly: what is already available, what you recommend, what you asked.
