# Evidence-led case retrieval

Use this reference when an approved topic or script would benefit from a prior production pattern. It distills the evidence-led retrieval method from [LearnPrompt/awesome-seedance](https://github.com/LearnPrompt/awesome-seedance) and its [Seedance prompt library](https://github.com/LearnPrompt/awesome-seedance/tree/main/agents/skills/seedance-prompt-library). No source prompt or media is copied into this Skill.

## Selection contract

1. Search accepted evidence in this order: current project, current business, approved `通用灵感`, then authorized current public research.
2. 只选一个锚点案例. Rank by production mode, narrative function, subject/action physics, duration, aspect ratio, and reference roles. Do not average several cases into an unauditable recipe.
3. Record: source URL or Wiki link, retrieval date, model/version, original-evidence status, 复测状态, and rights/reuse note. Use `unknown` instead of guessing.
4. Extract only the 可迁移结构, failure boundary, and verification questions. List the 不可照搬表达: cast, brand, dialogue, exact shot order, signature composition, music, logos, and copyrighted/IP-specific details.
5. The approved script and authoritative assets remain primary. The case can shape shot grammar or risk checks; it cannot silently change story, identity, claims, or business canon.

## Evidence labels

| Label | Meaning | Allowed claim |
| --- | --- | --- |
| `local-render-accepted` | Current user supplied the render and accepted it after QA | Worked for the recorded business, assets, prompt version, and provider context only |
| `external-retested` | Public case has an attributable source and a separately reported reproduction result | Externally retested; not verified for the current task |
| `source-verified` | Prompt/case was checked against its original public post but lacks a usable retest | Source traced; effect remains unverified |
| `unverified-example` | Missing original source, model/version, result, or inspectable media | Inspiration only; no effectiveness claim |

A star count, install count, heat score, or author statement is metadata, not render evidence. Without an accepted local render or clearly identified external retest, 不得声称已验证.

## Distilled retrieval examples

Use these as retrieval cues, not mandatory formulas:

- `战斗/动作`: prefer an ordered action chain with visible contact points, body mechanics, direction of travel, and a landed end state; generic words such as “史诗” do not substitute for physics.
- `奇幻大场面`: define each major entity separately; establish scale through reference objects, blocking, and camera height rather than adjectives alone.
- `3D角色短片`: lock identity as a parts list and measurable material/render traits; give each beat one action goal so motion does not collapse into a slideshow.

## Required output

Return one `案例依据卡` using the table in `output-contract.md`. Mark every unsupported field `unknown/未验证`. State what changed because of the case and what remained governed by the approved script and assets.

This lookup does not install the source library, call an external API, download media, or authorize paid generation. It does not automatically write to the knowledge base. 不自动写入知识库; any durable case or method still follows `knowledge-contract.md` and its approval boundary.
