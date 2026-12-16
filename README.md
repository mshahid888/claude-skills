# Claude Skills — Muhammad Shahid Nawaz

A Claude Code plugin marketplace with my reusable skills. Install the marketplace once, then install each skill plugin you want.

## Install

In Claude Code:

```
/plugin marketplace add mshahid888/claude-skills
/plugin install aeo-seo@shahid-skills
```

Then use the skill with `/aeo-seo:aeo-seo`.

## Plugins

| Plugin | What it does |
| --- | --- |
| `aeo-seo` | Get a brand mentioned and cited in AI answers (ChatGPT, Perplexity, Google AI Overviews and AI Mode). Method distilled from 4 free videos: Ahrefs AEO course, Surfer SEO 30-day course, Floate/Dooley entity SEO, Goldie ChatGPT ranking. Includes full video transcripts, one playbook per video, and a combined 30-day plan. |

## Layout

```
.claude-plugin/
  marketplace.json          # marketplace catalog (name, owner, plugins)
plugins/
  aeo-seo/                  # one plugin per skill
    .claude-plugin/
      plugin.json           # plugin manifest
    skills/
      aeo-seo/
        SKILL.md            # the skill (with frontmatter)
        references/         # playbooks, 30-day plan, sources, transcripts
        scripts/            # transcript re-fetch script
```

## Add another skill

1. Create `plugins/<name>/` with `.claude-plugin/plugin.json` and `skills/<name>/SKILL.md` (frontmatter `name` and `description` required, `name` must match the folder).
2. Add an entry to `.claude-plugin/marketplace.json` with the same `name` and a `source` of `./plugins/<name>`.
3. Run `/plugin validate` on the marketplace, then install with `/plugin install <name>@shahid-skills`.

## License

MIT — see `LICENSE`.
