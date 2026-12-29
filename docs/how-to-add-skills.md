# How to Add a Skill

General rules, including the source requirement, are in [CONTRIBUTING.md](../CONTRIBUTING.md).

## Structure

```
skills/
└── your-skill-name/
    ├── SKILL.md          required
    └── references/       optional
        └── topic.md
```

People install skills one at a time, so a skill must not depend on files outside its own folder.

## SKILL.md

```markdown
---
name: your-skill-name
description: >
  What the skill does. Use when the user asks for X or Y (Arabic phrases people really
  type). Do not use for Z.
---

# Skill Title

**Status of this guidance:** what is sourced and what is judgement.

## Inputs
## Workflow
## Output
## Quality Check
## References
- `references/topic.md`: what it contains and when to read it
```

- `name`: kebab-case, the same as the folder
- `description`: under 1024 characters, no angle brackets. Say when **not** to use the skill, and
  avoid "always use", which makes skills start on unrelated requests
- Describe the task. Do not give Claude invented credentials or years of experience
- Every file in `references/` must exist and be mentioned in the skill

## Before the Pull Request

1. Try the skill on several realistic requests, and on two that should **not** trigger it.
2. Compare with the same request without the skill. Report what you saw, including failures.
3. Have a fluent reader check the Arabic. For a dialect, ask a native speaker of it.
4. Run `python3 scripts/validate_skills.py`.
5. Add the skill to the tables in [README.md](../README.md) and [README.ar.md](../README.ar.md), and
   add a line to [CHANGELOG.md](../CHANGELOG.md).
