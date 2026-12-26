/* understands — site interactions (no dependencies) */
(() => {
  "use strict";

  /* ------------------------------------------------------------------ *
   * Triage playground — outputs mirror scripts/triage.py (standard mode)
   * ------------------------------------------------------------------ */
  const CASES = {
    slop: {
      prompt: "It's purple everywhere. Don't make it look AI slop, use more colors.",
      flags: { ask: true, demo: true, research: false, learn: false, ui_plan: false, capability: false },
      budget: "questions ≤ 3 · demos ≤ 2 · searches 0 · ui_searches 0 · cap_searches 0",
      refs: ["reference/playbook.md", "reference/ui-craft.md", "reference/fuzzy-terms.md"],
      next: [
        "Research references → invent 2–3 directions, keep the best 2",
        "demo.py \"<headline>\" --kind page --count 2 → design each yourself → ask: this / that / try again / something else",
        "Wait for your pick before building"
      ]
    },
    editor: {
      prompt: "Build an online video editor website for creators.",
      flags: { ask: true, demo: true, research: false, learn: false, ui_plan: true, capability: false },
      budget: "questions ≤ 3 · demos ≤ 2 · searches 0 · ui_searches ≤ 4 · cap_searches 0",
      refs: ["reference/playbook.md", "reference/ui-craft.md"],
      next: [
        "Product form: app / tool screen — app-shell demos, never a landing-page stack",
        "Product + feature research → interaction map → 5–7 references → directions + audits",
        "Roles: research → build → review · vision + click-through QA → research notes → retro"
      ]
    },
    seo: {
      prompt: "Improve SEO for my portfolio, best practice today.",
      flags: { ask: false, demo: false, research: true, learn: false, ui_plan: false, capability: false },
      budget: "questions 0 · demos 0 · searches ≤ 2 · ui_searches 0 · cap_searches 0",
      refs: ["reference/playbook.md", "reference/fuzzy-terms.md", "reference/research.md"],
      next: [
        "Default + one-line assumption — no questions, no demos",
        "Research first: ≤ 2 searches, official sources, pages opened, date checked",
        "Report finding + implication"
      ]
    },
    reel: {
      prompt: "Look at this reel and make something similar: https://instagram.com/reel/…",
      flags: { ask: false, demo: false, research: false, learn: false, ui_plan: false, capability: true },
      budget: "questions ≤ 1 · demos 0 · searches 0 · ui_searches 0 · cap_searches ≤ 3",
      refs: ["reference/playbook.md", "reference/capability-research.md"],
      next: [
        "doctor.py + existing tools first — nothing installed yet",
        "If missing: one free/trusted candidate; explain what changes for the output",
        "Policy ask → consent → install via mcp_config.py → verify → re-plan"
      ]
    },
    correction: {
      prompt: "No, I meant multiple colors, not rainbow flashing.",
      flags: { ask: true, demo: true, research: false, learn: true, ui_plan: false, capability: false },
      budget: "questions ≤ 3 · demos ≤ 2 · searches 0 · ui_searches 0 · cap_searches 0",
      refs: ["reference/playbook.md", "reference/ui-craft.md", "reference/fuzzy-terms.md", "reference/memory.md"],
      next: [
        "Apply the corrected meaning immediately",
        "Save only meaning + avoid + short evidence — never the prompt"
      ]
    }
  };

  const chips = Array.from(document.querySelectorAll("#triageChips .chip"));
  const promptEl = document.getElementById("triagePrompt");
  const resultEl = document.getElementById("triageResult");

  const esc = (s) =>
    String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

  function renderCase(key) {
    const c = CASES[key];
    if (!c || !promptEl || !resultEl) return;
    promptEl.textContent = "“" + c.prompt + "”";
    const flags = Object.keys(c.flags)
      .map((k) => `<span class="flag ${c.flags[k] ? "on" : "off"}">${k}=${c.flags[k] ? "yes" : "no"}</span>`)
      .join("");
    const refs = c.refs
      .map((r) => `<span class="ref" title="${esc(r)}">${esc(r.replace("reference/", ""))}</span>`)
      .join(" ");
    const next = c.next.map((n) => `<li>${esc(n)}</li>`).join("");
    resultEl.innerHTML =
      `<div class="flag-row">${flags}</div>` +
      `<div class="triage-line"><span class="tl-key">budget</span>${esc(c.budget)}</div>` +
      `<div class="triage-line"><span class="tl-key">refs</span>${refs}</div>` +
      `<ul class="triage-next">${next}</ul>`;
    resultEl.classList.remove("swap");
    void resultEl.offsetWidth;
    resultEl.classList.add("swap");
  }

  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      chips.forEach((other) => {
        other.classList.toggle("is-active", other === chip);
        other.setAttribute("aria-selected", other === chip ? "true" : "false");
      });
      renderCase(chip.dataset.case);
    });
  });
  if (chips.length) renderCase(chips[0].dataset.case);

  /* ------------------------------------------------------------------ *
   * Scroll reveal (JS-gated via .js class added in <head>)
   * ------------------------------------------------------------------ */
  const reveals = Array.from(document.querySelectorAll(".reveal"));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reveals.length) {
    /* nothing */
  } else if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -7% 0px", threshold: 0.08 }
    );
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("is-visible"));
  }

  /* ------------------------------------------------------------------ *
   * Install tabs + copy
   * ------------------------------------------------------------------ */
  const INSTALLS = {
    opencode: {
      hint: "Windows PowerShell · skills + commands + verify",
      code:
        "$skill = \"$env:USERPROFILE\\.config\\opencode\\skills\\understands\"\n" +
        "$cmd = \"$env:USERPROFILE\\.config\\opencode\\command\"\n" +
        "git clone https://github.com/geethudinoyt/understands.git $skill\n" +
        "New-Item -ItemType Directory -Force $cmd | Out-Null\n" +
        "Copy-Item \"$skill\\commands\\opencode\\*.md\" $cmd\n" +
        "python \"$skill\\scripts\\verify.py\""
    },
    claude: {
      hint: "macOS / Linux · skills + commands + verify",
      code:
        "skill=~/.claude/skills/understands\n" +
        "git clone https://github.com/geethudinoyt/understands.git \"$skill\"\n" +
        "mkdir -p ~/.claude/commands && cp \"$skill\"/commands/claude-code/*.md ~/.claude/commands/\n" +
        "python \"$skill\"/scripts/verify.py"
    },
    prompt: {
      hint: "Paste into OpenCode · Claude Code · Antigravity · Command Code · Codex · Cursor · Gemini CLI · any agent with shell access",
      code:
        'Install the "understands" agent skill into this agent, then start using it.\n\n' +
        "Repo: https://github.com/geethudinoyt/understands\n\n" +
        "1. Clone the repo to a local tools folder:\n" +
        "   git clone https://github.com/geethudinoyt/understands.git ~/.understands-repo\n" +
        '   (Windows PowerShell: git clone https://github.com/geethudinoyt/understands.git "$env:USERPROFILE/.understands-repo")\n\n' +
        "2. Run the installer for the agent you are:\n" +
        "   - OpenCode (default): python ~/.understands-repo/scripts/install.py --host opencode\n" +
        "   - Claude Code:         python ~/.understands-repo/scripts/install.py --host claude\n" +
        "   - Antigravity:         python ~/.understands-repo/scripts/install.py --host antigravity\n" +
        "   - Command Code:        python ~/.understands-repo/scripts/install.py --host commandcode\n" +
        "   - Codex:               python ~/.understands-repo/scripts/install.py --host codex\n" +
        "   - Cursor:              python ~/.understands-repo/scripts/install.py --host cursor\n" +
        "   - Gemini CLI:          python ~/.understands-repo/scripts/install.py --host gemini\n" +
        "   - Other (AGENTS.md):   python ~/.understands-repo/scripts/install.py --host generic\n" +
        '   On Windows use "$env:USERPROFILE/.understands-repo/scripts/install.py".\n' +
        "   Add --scope project to install into the current repo instead of your user profile.\n\n" +
        "3. Run the verify command the installer prints:\n" +
        '   python "<installed-skill-dir>/scripts/verify.py"\n' +
        '   It must end with "ALL AUTOMATED CHECKS PASSED".\n\n' +
        "4. Load the installed SKILL.md from the path the installer printed and follow it from now on.\n" +
        '   For every non-trivial task run python "<installed-skill-dir>/scripts/triage.py" "<my request>" first;\n' +
        '   if it prints "understands: off", skip the skill.\n\n' +
        "5. Reply in 3 short lines: the installed path, the commands available where your host supports them\n" +
        "   (/understands to toggle, /tellme to explain in plain words, /tools to find missing tools),\n" +
        "   and the verify result."
    }
  };
  const tabs = Array.from(document.querySelectorAll(".tabs .tab"));
  const codeEl = document.getElementById("installCode");
  const hintEl = document.getElementById("installHint");
  let currentTab = "opencode";

  function setTab(name) {
    if (!INSTALLS[name] || !codeEl || !hintEl) return;
    currentTab = name;
    codeEl.textContent = INSTALLS[name].code;
    hintEl.textContent = INSTALLS[name].hint;
    tabs.forEach((tab) => {
      const active = tab.dataset.tab === name;
      tab.classList.toggle("is-active", active);
      tab.setAttribute("aria-selected", active ? "true" : "false");
    });
  }
  tabs.forEach((tab) => tab.addEventListener("click", () => setTab(tab.dataset.tab)));
  if (tabs.length) setTab("opencode");

  const copyBtn = document.querySelector(".copy-btn");
  async function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(text);
        return true;
      } catch (err) {
        /* fall through to legacy path */
      }
    }
    try {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      const ok = document.execCommand("copy");
      document.body.removeChild(ta);
      return ok;
    } catch (err) {
      return false;
    }
  }

  if (copyBtn && codeEl) {
    const label = copyBtn.querySelector("span");
    const reset = () => {
      copyBtn.classList.remove("is-copied");
      if (label) label.textContent = "Copy";
    };
    copyBtn.addEventListener("click", async () => {
      const ok = await copyText(codeEl.textContent || "");
      copyBtn.classList.toggle("is-copied", ok);
      if (label) label.textContent = ok ? "Copied ✓" : "Press Ctrl+C";
      window.setTimeout(reset, 1800);
    });
  }
})();
