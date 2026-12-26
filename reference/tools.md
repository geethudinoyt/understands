# /tools — Find Missing Tools/MCPs for This Project

Triggered by the `/tools` command. A short, consent-first capability audit.

1. **Doctor:** run `scripts/doctor.py --json` (read-only). Read `.understands/project.md` if present for project context; otherwise use the current workspace.
2. **Pick the top gaps:** from doctor output + project context (or the command's focus text), choose the **1–2 capabilities whose absence matters most** for this project. Don't list everything missing — only what would change the output. Skip things already available (executables, python modules, MCP servers already configured).
3. **Research one candidate each (≤2 searches):** prefer free/open-source/local; check it's current, has a licence, least-privilege permissions, and say whether it's local or cloud. See `capability-research.md`.
4. **Check policy:** `python scripts/toggle.py policy` — `ask` (default) or `auto-low-risk`. In `ask` mode, ask via the structured question tool with short options: *Install both · Install only #1 · Install only #2 · Neither — skip installs*. In `auto-low-risk`, you may install only a candidate that is free + open-source + local + needs no account/API key + standard install + easily reversible; still state what you installed and how to remove it.
5. **Keep the screen clean:** the message before the question is **≤ 6 short lines** — candidate name + source, one line on what changes for the output, one line on the caveat/risk, then the question tool. Do not repeat the same details in both prose and question.
6. **Install only after permission:** use current host mechanics; for OpenCode MCP configs use `scripts/mcp_config.py add ...` (backs up config, prints remove/restore commands; `restore <backup>` to undo), never print secrets. Verify on a tiny sample.
7. **Reply briefly:** what's already available, what you recommend (not installed), what you asked, outcome. Do not install when the user says skip.
