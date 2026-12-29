# Arabic Content Studio

[العربية](./README.ar.md) · [Examples](./examples/README.md) · [Changelog](./CHANGELOG.md)

Eight open-source [skills for Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
that help with Arabic content work: scripts, hooks, brand voice, dialect adaptation, search,
podcasts, repurposing and logo concepts.

**Who it is for:** Arabic-speaking writers, editors, podcasters and small content teams.

**Status: early-stage.** The skills contain editorial guidance, not research findings. Factual
claims link to a source, or are marked as general knowledge or judgement. The dialect material
still needs review by native speakers of each dialect. Always have a person check the output.

## Skills

| Skill | Use it to |
|-------|-----------|
| [`arabic-content-producer`](./skills/arabic-content-producer/SKILL.md) | Draft or edit scripts, articles, posts and captions |
| [`arabic-hooks-library`](./skills/arabic-hooks-library/SKILL.md) | Write and improve opening lines and titles |
| [`arabic-brand-voice`](./skills/arabic-brand-voice/SKILL.md) | Define or audit how a brand sounds in Arabic |
| [`arabic-culture-guide`](./skills/arabic-culture-guide/SKILL.md) | Adapt content to a country, dialect and calendar |
| [`arabic-seo-distributor`](./skills/arabic-seo-distributor/SKILL.md) | Research keywords, write titles and plan distribution |
| [`podcast-production`](./skills/podcast-production/SKILL.md) | Plan, record, brief and publish an episode |
| [`content-repurposing`](./skills/content-repurposing/SKILL.md) | Turn one finished piece into other formats |
| [`logo-designer`](./skills/logo-designer/SKILL.md) | Explore logo ideas and prepare a designer brief |

## Install

Get the files with **Code → Download ZIP** on the repository page, or clone them:

```bash
git clone https://github.com/smeseik-ai/arabic-content-studio.git
cd arabic-content-studio
```

### Claude apps

Each skill is uploaded separately.

1. Turn on code execution and file creation in **Settings → Capabilities**. On Team and
   Enterprise plans, an owner controls this and may restrict uploads.
2. Compress **one skill folder**, for example `skills/arabic-hooks-library`, not the whole
   repository:
   ```bash
   cd skills && zip -r arabic-hooks-library.zip arabic-hooks-library
   ```
3. In Claude, open **Plugins → Add → Upload plugin** and choose the ZIP. If your sidebar shows
   **Customize** instead, use **Customize → Skills → + → Create skill → Upload a skill**.
4. Check that the skill is switched on, then ask for something it covers.

Menus change; see [Claude's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
if yours look different.

### Claude Code

Copy the skills you want into your personal folder, available in all projects:

```bash
mkdir -p ~/.claude/skills
cp -R skills/arabic-hooks-library ~/.claude/skills/
```

For one project only, use `.claude/skills/` inside that project. Claude loads a skill when it is
relevant, or you can type `/arabic-hooks-library`. If it does not appear, run `/reload-skills`.
See the [Claude Code documentation](https://code.claude.com/docs/en/skills).

The skills and examples were written with Claude.

## Contributing

Corrections from native speakers are especially useful. Read [CONTRIBUTING.md](./CONTRIBUTING.md),
or report your experience, good or bad, with the issue template.

## License

[MIT](./LICENSE). This is an independent project, not affiliated with or endorsed by Anthropic.
