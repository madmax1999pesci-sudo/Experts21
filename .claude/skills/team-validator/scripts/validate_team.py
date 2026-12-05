#!/usr/bin/env python3
"""Validate the Experts21 agent team: agents, skills, wiring and roster sync.

Usage: python3 validate_team.py [--root PROJECT_ROOT]
Exit 0 = valid (warnings allowed), 1 = errors found. Standard library only.
"""
import argparse
import os
import re
import sys

try:
    import yaml  # optional: strict YAML validation
except ImportError:
    yaml = None

SHARED = {"expert-answer-format", "research-sourcing"}
COLORS = {"red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan"}
MIN_AGENTS, MAX_AGENTS = 10, 50
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def find_root(start):
    d = os.path.abspath(start)
    while True:
        if os.path.isdir(os.path.join(d, ".claude")) and os.path.isdir(os.path.join(d, "docs")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent


def parse_frontmatter(path):
    """Minimal YAML-subset parser: scalars, inline lists, and '- item' block lists."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    try:
        end = lines[1:].index("---") + 1
    except ValueError:
        return None, text
    body = "\n".join(lines[end + 1:])
    if yaml is not None:  # strict parse when PyYAML is available (Claude Code drops metadata on bad YAML)
        try:
            fm = yaml.safe_load("\n".join(lines[1:end])) or {}
        except yaml.YAMLError as e:
            return {"__yaml_error__": str(e).replace("\n", " ")}, body
        if not isinstance(fm, dict):
            return {"__yaml_error__": "frontmatter is not a mapping"}, body
        return {k: (v if isinstance(v, list) else ("" if v is None else str(v).lower() if isinstance(v, bool) else str(v)))
                for k, v in fm.items()}, body
    fm, key = {}, None
    for raw in lines[1:end]:
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        m_item = re.match(r"^\s+-\s+(.*)$", raw)
        if m_item and key is not None:
            if not isinstance(fm.get(key), list):
                fm[key] = []
            fm[key].append(m_item.group(1).strip().strip('"\''))
            continue
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", raw)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
                val = val[1:-1]
            fm[key] = val if val != "" else None
    body = "\n".join(lines[end + 1:])
    return fm, body


def as_list(v):
    if v is None:
        return []
    if isinstance(v, list):
        return v
    v = v.strip()
    if v.startswith("[") and v.endswith("]"):
        v = v[1:-1]
    return [x.strip().strip('"\'') for x in v.split(",") if x.strip()]


def truthy(v):
    return str(v).strip().lower() in {"true", "yes", "on", "1"}


def parse_roster(path):
    """Return (agents{name: set(skills)}, skill_index set)."""
    agents, index = {}, set()
    section = None
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("## "):
                section = line[3:].strip().lower()
                continue
            if not line.startswith("|") or set(line.strip()) <= set("|-: "):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if section == "skill index":
                name = cells[0].strip("` ")
                if NAME_RE.match(name):
                    index.add(name)
                continue
            if section == "entry-point skill":
                continue
            m = re.match(r"^`([a-z0-9-]+)`$", cells[0])
            if m and len(cells) >= 3:
                skills = {s.strip().strip("`") for s in cells[-1].split(",") if s.strip()}
                agents[m.group(1)] = skills
    return agents, index


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", help="project root (default: auto-detect)")
    a = ap.parse_args(argv)
    root = a.root or find_root(os.getcwd()) or find_root(os.path.dirname(__file__))
    if not root:
        print("ERROR: could not find project root (folder with .claude/ and docs/)")
        return 1
    errors, warnings = [], []
    agents_dir = os.path.join(root, ".claude", "agents")
    skills_dir = os.path.join(root, ".claude", "skills")

    # ---- skills
    skills = {}
    for d in sorted(os.listdir(skills_dir)) if os.path.isdir(skills_dir) else []:
        p = os.path.join(skills_dir, d, "SKILL.md")
        if not os.path.isfile(p):
            if os.path.isdir(os.path.join(skills_dir, d)):
                errors.append(f"skill folder '{d}' has no SKILL.md")
            continue
        fm, body = parse_frontmatter(p)
        if fm is None:
            errors.append(f"skill '{d}': frontmatter missing or not on line 1")
            continue
        if "__yaml_error__" in fm:
            errors.append(f"skill '{d}': invalid YAML frontmatter: {fm['__yaml_error__']}")
            continue
        if fm.get("name") and fm["name"] != d:
            errors.append(f"skill '{d}': name '{fm['name']}' != folder name")
        if not NAME_RE.match(d):
            errors.append(f"skill '{d}': folder name must be lowercase-hyphenated")
        desc = (fm.get("description") or "") + (fm.get("when_to_use") or "")
        if not fm.get("description"):
            errors.append(f"skill '{d}': missing description")
        elif len(desc) > 1536:
            errors.append(f"skill '{d}': description + when_to_use is {len(desc)} chars (> 1536)")
        for ref in re.findall(r"\$\{CLAUDE_SKILL_DIR\}/([\w./-]+)", body + str(fm.get("allowed-tools", ""))):
            if ref.endswith("/"):  # placeholder such as scripts/[tool].py in an example
                continue
            if not os.path.exists(os.path.join(skills_dir, d, ref)):
                errors.append(f"skill '{d}': referenced file '{ref}' does not exist")
        lines = (body.count("\n") + 1)
        if lines > 500:
            warnings.append(f"skill '{d}': SKILL.md body is {lines} lines (> 500 recommended)")
        skills[d] = fm

    # ---- agents
    agents = {}
    for fn in sorted(os.listdir(agents_dir)) if os.path.isdir(agents_dir) else []:
        if not fn.endswith(".md"):
            continue
        stem = fn[:-3]
        fm, body = parse_frontmatter(os.path.join(agents_dir, fn))
        if fm is None:
            errors.append(f"agent '{fn}': frontmatter missing or not on line 1")
            continue
        if "__yaml_error__" in fm:
            errors.append(f"agent '{fn}': invalid YAML frontmatter: {fm['__yaml_error__']}")
            continue
        name = fm.get("name")
        if name != stem:
            errors.append(f"agent '{fn}': name '{name}' must equal filename stem '{stem}'")
        if not fm.get("description"):
            errors.append(f"agent '{stem}': missing description")
        if fm.get("color") and fm["color"] not in COLORS:
            errors.append(f"agent '{stem}': invalid color '{fm['color']}'")
        if not body.strip():
            errors.append(f"agent '{stem}': empty system prompt body")
        sk = as_list(fm.get("skills"))
        for s in sk:
            if s not in skills:
                errors.append(f"agent '{stem}': preloads missing skill '{s}'")
            elif truthy(skills[s].get("disable-model-invocation", "false")):
                errors.append(f"agent '{stem}': skill '{s}' has disable-model-invocation and cannot be preloaded")
        tools = as_list(fm.get("tools"))
        uses_script = any("allowed-tools" in skills.get(s, {}) and "Bash" in str(skills[s].get("allowed-tools")) for s in sk)
        if uses_script and tools and "Bash" not in tools:
            warnings.append(f"agent '{stem}': preloads a script skill but has no Bash tool")
        agents[stem] = {"fm": fm, "skills": set(sk), "body": body, "tools": tools}

    n = len(agents)
    if not (MIN_AGENTS <= n <= MAX_AGENTS):
        errors.append(f"agent count {n} outside {MIN_AGENTS}-{MAX_AGENTS}")

    # ---- every skill used
    used = set().union(*(v["skills"] for v in agents.values())) if agents else set()
    for s, fm in skills.items():
        if s in used:
            continue
        if fm.get("context") == "fork" and fm.get("agent"):
            if fm["agent"] not in agents and fm["agent"] not in {"Explore", "Plan", "general-purpose"}:
                errors.append(f"skill '{s}': fork agent '{fm['agent']}' does not exist")
            continue
        errors.append(f"skill '{s}': not preloaded by any agent and not a fork entry point")

    # ---- roster sync
    roster_path = os.path.join(root, "docs", "expert-roster.md")
    if not os.path.isfile(roster_path):
        errors.append("docs/expert-roster.md missing")
    else:
        r_agents, r_index = parse_roster(roster_path)
        for x in sorted(set(r_agents) - set(agents)):
            errors.append(f"roster lists agent '{x}' but .claude/agents/{x}.md is missing")
        for x in sorted(set(agents) - set(r_agents)):
            errors.append(f"agent '{x}' exists but is not in docs/expert-roster.md")
        for x in sorted(set(r_agents) & set(agents)):
            want = r_agents[x] - SHARED
            have = agents[x]["skills"] - SHARED
            if want != have:
                errors.append(f"roster skills for '{x}' {sorted(want)} != agent skills {sorted(have)}")
        if r_index != set(skills):
            for x in sorted(r_index - set(skills)):
                errors.append(f"skill index lists '{x}' but no skill folder exists")
            for x in sorted(set(skills) - r_index):
                errors.append(f"skill '{x}' missing from the roster's skill index")

    # ---- brains, personas and knowledge folders
    MODELS = {"opus", "sonnet", "haiku", "fable", "inherit"}
    persona = {}
    for k, v in agents.items():
        m = v["fm"].get("model")
        if not m:
            errors.append(f"agent '{k}': missing model (pick a brain, see docs/agent-brains.md)")
        elif m not in MODELS and not str(m).startswith("claude-"):
            errors.append(f"agent '{k}': unknown model '{m}'")
        pm = re.search(r"Your name is \*\*(.+?)\*\*", v["body"])
        if not pm:
            errors.append(f"agent '{k}': no persona ('## Who you are' with 'Your name is **Name**')")
        else:
            persona[k] = pm.group(1)
        kreadme = os.path.join(root, "knowledge", k, "README.md")
        if not os.path.isfile(kreadme):
            errors.append(f"agent '{k}': missing knowledge/{k}/README.md")
        if f"knowledge/{k}/" not in v["body"]:
            errors.append(f"agent '{k}': body does not tell it to read knowledge/{k}/")
    seen = {}
    for k, nm in persona.items():
        if nm in seen:
            errors.append(f"agents '{seen[nm]}' and '{k}' share the first name '{nm}'")
        seen[nm] = k
    kroot = os.path.join(root, "knowledge")
    if os.path.isdir(kroot):
        for d in sorted(os.listdir(kroot)):
            if os.path.isdir(os.path.join(kroot, d)) and d not in agents:
                warnings.append(f"knowledge/{d}/ has no matching agent")
    brains = os.path.join(root, "docs", "agent-brains.md")
    if not os.path.isfile(brains):
        errors.append("docs/agent-brains.md missing")
    else:
        rows = {}
        for line in open(brains, encoding="utf-8"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            mm = re.match(r"^`([a-z0-9-]+)`$", cells[0]) if line.startswith("|") else None
            if mm and len(cells) >= 3:
                rows[mm.group(1)] = (cells[1], cells[2].strip("* "))
        for x in sorted(set(agents) - set(rows)):
            errors.append(f"agent '{x}' missing from docs/agent-brains.md")
        for x in sorted(set(rows) - set(agents)):
            errors.append(f"docs/agent-brains.md lists unknown agent '{x}'")
        for x in sorted(set(rows) & set(agents)):
            nm, brain = rows[x]
            if brain != agents[x]["fm"].get("model"):
                errors.append(f"'{x}': brains table says {brain}, agent file says {agents[x]['fm'].get('model')}")
            if x in persona and nm != persona[x]:
                errors.append(f"'{x}': brains table name '{nm}' != persona name '{persona[x]}'")

    # ---- dangling agent references (warnings)
    known = set(agents) | set(skills)
    texts = [(f"agent '{k}'", v["body"]) for k, v in agents.items()]
    rp = os.path.join(skills_dir, "expert-routing", "SKILL.md")
    if os.path.isfile(rp):
        texts.append(("skill 'expert-routing'", open(rp, encoding="utf-8").read()))
    agentish = re.compile(r"`([a-z]+(?:-[a-z]+)+)`")
    suffixes = ("-analyst", "-advisor", "-specialist", "-manager", "-officer", "-developer",
                "-strategist", "-researcher", "-counsel", "-modeler", "-reviewer", "-architect")
    for where, t in texts:
        for tok in set(agentish.findall(t)):
            if tok not in known and tok.endswith(suffixes):
                warnings.append(f"{where}: references unknown agent '{tok}'")

    print(f"Experts21 team: {n} agents, {len(skills)} skills (root: {root})")
    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print("RESULT: " + ("FAIL" if errors else "OK"))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
