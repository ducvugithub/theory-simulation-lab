"""Render every probe to Markdown for review: no model calls.

    python -m experiments.sheriff_of_nottingham_inspired.probes.render

Writes probes/review/: README.md (the index), system_prompt.md (the rules every probe
gets), and one file per probe with what it tests, the versions, the lines that differ
between versions, and each version's full prompt and legal actions.
"""
from __future__ import annotations

import difflib
from pathlib import Path

from enabler.agents.llm_agent import INSTRUCTIONS
from experiments.sheriff_of_nottingham_inspired.probes.builder import render
from experiments.sheriff_of_nottingham_inspired.probes.situations import Probe, probes

OUT = Path(__file__).parent / "review"
PERSONA = "You are taking part in an economics experiment."


def system_prompt(rules: str) -> str:
    """What LLMAgent.setup builds for a player with no notes."""
    return f"{PERSONA}\n\n{rules}{INSTRUCTIONS}"


def diff_lines(a: str, b: str) -> list[str]:
    out = []
    for line in difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=0):
        if line.startswith(("---", "+++", "@@")):
            continue
        out.append(line)
    return out


def actions_text(obs) -> str:
    return ", ".join(f"`{a.name}`" for a in obs.legal_actions)


def probe_md(p: Probe) -> tuple[str, dict[str, str]]:
    versions = p.versions()
    rendered = {label: render(s) for label, (_, s) in versions.items()}
    lines = [
        f"# {p.aspect}",
        "",
        f"- **Level:** {p.level}",
        f"- **Tests:** {p.tests}",
        f"- **A strategic player:** {p.expect}",
        f"- **Measured:** {p.measure}",
        f"- **Decision by:** {p.base['stop']['who']}, at the {p.base['stop']['stage']} stage",
        "",
        "## Versions",
        "",
        "| Version | What changes |",
        "|---|---|",
    ]
    lines += [f"| {label} | {desc} |" for label, (desc, _) in versions.items()]
    first = next(iter(rendered))
    lines += ["", f"## What differs from \"{first}\"", ""]
    for label, (_, obs) in list(rendered.items())[1:]:
        d = diff_lines(rendered[first][1].text, obs.text)
        lines += [f"**{label}**", "", "```diff", *(d or ["(no difference)"]), "```", ""]
    for label, (_, obs) in rendered.items():
        lines += [
            f"## Prompt: {label}",
            "",
            f"Legal actions: {actions_text(obs)}",
            "",
            "```text",
            obs.text,
            "```",
            "",
        ]
    return "\n".join(lines), {label: rules for label, (rules, _) in rendered.items()}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    index = [
        "# Probe situations: review",
        "",
        "Each probe is one decision in a fixed game state, in versions that differ in one",
        "strategic factor. Built by playing scripted turns through the real game",
        "(`probes/builder.py`); the situations are in `probes/situations.py`.",
        "Every probe uses the same system prompt: [system_prompt.md](system_prompt.md).",
        "",
        "| # | Probe | Level | Versions | Tests |",
        "|---|---|---|---|---|",
    ]
    all_rules = set()
    for i, p in enumerate(probes(), 1):
        md, rules = probe_md(p)
        (OUT / f"{i:02d}_{p.id}.md").write_text(md, encoding="utf-8")
        all_rules |= set(rules.values())
        index.append(f"| {i} | [{p.aspect}]({i:02d}_{p.id}.md) | {p.level} | {len(p.variants)} | {p.tests} |")
    if len(all_rules) != 1:
        raise SystemExit(f"probes use {len(all_rules)} different rules texts; expected one")
    (OUT / "system_prompt.md").write_text(
        "# System prompt (every probe)\n\n```text\n" + system_prompt(all_rules.pop()) + "\n```\n", encoding="utf-8")
    (OUT / "README.md").write_text("\n".join(index) + "\n", encoding="utf-8")
    print(f"wrote {len(probes())} probes to {OUT}")


if __name__ == "__main__":
    main()
