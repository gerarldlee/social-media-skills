# Social Media Skills

Thirty-two skills for Codex and Claude Code covering social media posts, ads, Instagram content, and YouTube content. Each skill is an instruction package that helps an agent prepare scoped work, review it with you, and report what actually happened.

## Install

From this directory, run the installer to install all 32 skills for both Codex and Claude Code:

```sh
python3 install-skills.py
```

The installer requires Python 3. It copies skills to `$CODEX_HOME/skills` (or `~/.codex/skills` when `CODEX_HOME` is unset) and `~/.claude/skills`. It checks all destinations before copying, leaves identical installations in place, and refuses to overwrite a different existing skill. If a copy or verification fails, inspect the reported destination before retrying.

Use `python3 install-skills.py --check` to check the sources and destination conflicts without installing. To install for only one assistant, add `--target codex` or `--target claude`. Use the installed skills on your next session or turn.

If you previously installed `x-account-manager`, remove that old skill from your Codex and Claude Code skills directories after installing the two replacement X skills. The installer does not remove existing skills.

If you previously installed the YouTube skills under `yt-*` names, remove those old copies after installing the renamed `youtube-*` skills.

Claude Code can also load the collection for one session with `claude --plugin-dir .`. Local personal skills are not automatically available in Cowork or cloud sessions; see the [Claude Code skills documentation](https://code.claude.com/docs/en/skills) for those environments.

## The skills

| Skill | What it does |
| --- | --- |
| [instagram-organic-posting](instagram-organic-posting/SKILL.md) | Prepare Instagram feed posts, carousels, Reels, supported Stories, drafts, schedules, and post verification. |
| [instagram-ads-manager](instagram-ads-manager/SKILL.md) | Plan and review Instagram ad campaigns, reporting, updates, pauses, resumes, and optimization. |
| [instagram-audit](instagram-audit/SKILL.md) | Review past content performance and prioritize improvements. |
| [instagram-caption](instagram-caption/SKILL.md) | Draft and check captions. |
| [instagram-carousel](instagram-carousel/SKILL.md) | Plan carousel slides and copy. |
| [instagram-comment](instagram-comment/SKILL.md) | Draft comments for other accounts' posts. |
| [instagram-dm](instagram-dm/SKILL.md) | Draft direct messages and follow-ups. |
| [instagram-human](instagram-human/SKILL.md) | Review and revise writing style. |
| [instagram-plan](instagram-plan/SKILL.md) | Plan a week of Instagram content. |
| [instagram-profile](instagram-profile/SKILL.md) | Review a profile using a rubric. |
| [instagram-reel](instagram-reel/SKILL.md) | Draft Reels and score hooks. |
| [instagram-reply](instagram-reply/SKILL.md) | Triage and draft replies to comments. |
| [instagram-repurpose](instagram-repurpose/SKILL.md) | Turn longer material into Instagram content ideas. |
| [instagram-story](instagram-story/SKILL.md) | Plan Story sequences. |
| [instagram-viral](instagram-viral/SKILL.md) | Analyze collected Reel performance and hooks. |
| [reddit-organic-posting](reddit-organic-posting/SKILL.md) | Prepare Reddit community posts, drafts, supported schedules, and submission verification. |
| [reddit-ads-manager](reddit-ads-manager/SKILL.md) | Plan and review Reddit ad campaigns, reporting, updates, pauses, resumes, and optimization. |
| [tiktok-organic-posting](tiktok-organic-posting/SKILL.md) | Prepare TikTok video posts, drafts, schedules, and post verification. |
| [tiktok-ads-manager](tiktok-ads-manager/SKILL.md) | Plan and review TikTok ad campaigns, reporting, updates, pauses, resumes, and optimization. |
| [x-organic-posting](x-organic-posting/SKILL.md) | Plan X posts, threads, and replies. |
| [x-ads-manager](x-ads-manager/SKILL.md) | Plan and review X ad campaigns, reporting, changes, and optimization. |
| [youtube-script](youtube-script/SKILL.md) | Write scripts and score hooks. |
| [youtube-package](youtube-package/SKILL.md) | Develop and check titles and thumbnail text together. |
| [youtube-edit](youtube-edit/SKILL.md) | Turn transcripts into edit decisions. |
| [youtube-comment](youtube-comment/SKILL.md) | Triage comments and draft replies. |
| [youtube-plan](youtube-plan/SKILL.md) | Plan a practical publishing schedule. |
| [youtube-viral](youtube-viral/SKILL.md) | Compare collected videos against their channels' typical views. |
| [youtube-retention](youtube-retention/SKILL.md) | Analyze audience-retention exports. |
| [youtube-shorts](youtube-shorts/SKILL.md) | Find short-video ideas in long-form content. |
| [youtube-seo](youtube-seo/SKILL.md) | Prepare descriptions, tags, and search queries. |
| [youtube-chapters](youtube-chapters/SKILL.md) | Generate and validate chapters from a transcript. |
| [youtube-audit](youtube-audit/SKILL.md) | Review a channel and prioritize a fix. |

## How to use them

Ask Codex or Claude Code to use the skill and provide the exact account and desired action. Use `$skill-name` in Codex, `/skill-name` for a copied Claude Code skill, or `/social-media-skills:skill-name` for the Claude Code plugin. For ads, include the advertising account ID; the relevant skill will ask for any other details it needs. For example:

> Use $instagram-organic-posting to prepare a dry-run caption and posting plan for a new product on @example.

> Use $reddit-ads-manager to review a proposed campaign for my ads account and prepare a dry-run plan with a finite budget and end date.

> Use $x-organic-posting to draft a post and reply for @example announcing our new seasonal menu.

> Use $x-ads-manager to review a campaign export and prepare dry-run optimization recommendations for @example.

The original posting and ads skills contain request contracts and editable examples in their `references/` and `assets/` directories. The imported Instagram and YouTube skills include local Python tools and prepare content for you to publish; they do not post or upload it for you.

For a personalized YouTube voice, copy [the voice template](templates/voice.md) to `~/.claude/youtube/voice.md` and fill it in. The imported skills use this path in both Codex and Claude Code. The YouTube hook score is a heuristic, not a performance prediction.

For the imported Instagram skills, copy [the Instagram voice template](templates/instagram-voice.md) to `~/.claude/instagram/voice.md` and fill it in. This shared path is used in both Codex and Claude Code. Their scores and recommendations are heuristics, not guarantees.

For X, specify the exact account handle; Ads work also requires the Ads account ID. Ads spend or delivery changes require approval of the specific changes. Both X skills use a shared local ledger before live execution or manual action handoff; their request examples show supported actions and parameters.

## How the skills work

The original Instagram, Reddit, TikTok, and X posting and ads skills default to a **dry run**: plans and materials are prepared locally, with no platform-side writes. Moving beyond a dry run requires an explicit execution request and the approvals specified by the applicable skill, including review of final content or concrete ad changes. These skills also describe local audit records and verification of outcomes.

Manual browser handoff is the default when platform rules or permissions do not allow agent-operated browser actions. The skills require checking current platform rules and permission for the specific action; user approval alone does not grant platform permission. X's [automation rules](https://help.x.com/en/rules-and-policies/x-automation) prohibit non-API website automation without applicable permission, so the X skill defaults to a user-operated browser handoff.

These are instructions for an assistant, not standalone bots or technical enforcement systems. Platform capabilities and rules can change, and the user remains responsible for reviewing the proposed work and its results.

## Files

```text
instagram-ads-manager/       Instagram Ads skill
instagram-organic-posting/   Instagram posting skill
instagram-*/                 Instagram content skills
reddit-ads-manager/          Reddit Ads skill
reddit-organic-posting/      Reddit posting skill
tiktok-ads-manager/          TikTok Ads skill
tiktok-organic-posting/      TikTok posting skill
x-ads-manager/               X Ads skill
x-organic-posting/           X posting and replies skill
youtube-*/                        YouTube skills and tools
templates/voice.md           YouTube voice profile template
templates/instagram-voice.md Instagram voice profile template
.claude-plugin/plugin.json   Claude Code plugin manifest
install-skills.py            Installer for Codex and Claude Code
tests/                       Installer and plugin checks
LICENSE
```

Run the checks with `python3 -m unittest discover -s tests -v`.

## License

[MIT](LICENSE). 

The YouTube skills and voice template are adapted from [youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill), commit `a2feb2104981a375ffd4f87ee04f4f5344ac43c6`, copyright 2026 Jake Schincariol. The upstream MIT license is included in each `youtube-*` directory and in [templates/LICENSE](templates/LICENSE).

The additional Instagram content skills and voice template are adapted from [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill), commit `d03c56bb598be770c60b201f94237e5d1a4268a6`, copyright 2026 Jake Schincariol. The upstream MIT license is included in each imported skill and in [templates/INSTAGRAM-LICENSE](templates/INSTAGRAM-LICENSE).
