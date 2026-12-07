# Workflow

Machine-readable stage map: [production.workflow.json](production.workflow.json). The conditions on edges preserve approvals; the map does not run tasks automatically.

## Capability selection

Stage order records production and approval state, not a fixed sequence of Skill calls. At each requested stage, select the smallest suitable set from the [public skill entry](../SKILL.md) and [optional specialist directory](drama-skills-integration.md). Reuse the current project files and confirmed inputs; a specialist change does not reopen an approved stage. New and existing skills are peers, and no package is mandatory merely because it is installed. Explicit production, archive and actual-media evidence boundaries still apply.

## State model

Track one state in the response: `intake`, `topics-awaiting-selection`, `script-awaiting-approval`, `script-reference-intake`, `script-reference-alignment`, `asset-prompt-draft`, `asset-prompt-review`, `seedance-prompt-draft`, `seedance-prompt-review`, `production-package`, `package-review`, `feedback-confirmation`, `revision`, `finalized-package`, `render-review`, `learning-proposal`, `reference-intake`, `reference-analysis`, `reference-archived`, `knowledge-intake`, `knowledge-review`, or `knowledge-proposal`. Treat a user-approved artifact as the input truth for the next state; do not restart approved work unless asked. `package-review` is the legacy umbrella for the two new item reviews, not a third approval gate.

## 1. Intake and project identification

Collect or infer:

- one business domain;
- publishing objective and platform;
- aspect ratio, duration constraint, and audience;
- available characters, props, environments, reference media, and authoritative files;
- must-keep elements and exclusions.

If format is unspecified and the brief gives no contrary clues, use Chinese and 9:16 as reversible working assumptions. A full video may be 30, 60, or 90 seconds as required. Do not silently invent missing canon, asset identity, provider limits, or current platform facts. Mark unsupported material `未验证`.

## 2. Topic selection

For requested hotspot, competitor, or platform research, use [creator-buddy-integration.md](creator-buddy-integration.md). An available research specialist or the host's own research capability gathers evidence; 小付master applies the selected business style and existing topic/production gates. Research alone may end with findings; an already approved script does not return to topic selection.

Return five candidate cards. Ground project facts in the matching business namespace. If the user explicitly asks for current trends, browse current public sources, record URL and retrieval time, and keep observed facts separate from creative inference. Do not collect cookies, private account data, or unofficial internal endpoints.

Score comparatively rather than claiming an algorithmic truth: hook strength, audience tension, IP fit, available-asset fit, production feasibility, differentiation, and risk. Wait for one selection.

Search the selected business first, then `通用灵感` as an optional abstract inspiration pool. Match the task to the reference highlight categories in `reference-intake.md`; cite the matching timecode, source video, evidence status, and transferable function. Do not inherit its cast, exact shot order, music, brand language, or another business's assets. A general reference is not a cross-business rule.

If a case library or prior approved case is used, follow `evidence-case-retrieval.md`: select one closest 锚点案例, show its evidence and reuse boundary, and treat its structure as a candidate rather than a template that outranks the approved script. Prefer accepted local business evidence, then approved `通用灵感`; use current public cases only when the user requests external/current research or local evidence is insufficient and browsing is authorized.

## Independent reference intake

When the user supplies a video or public URL and says `拆解并收录`, use `reference-intake → reference-analysis → reference-archived`. It bypasses topic, script, and package gates. Follow `reference-intake.md`: preserve the exact original in Raw with matching hash before Wiki archiving. If the original cannot be saved, deliver an unarchived analysis and wait for the file. Objective analysis may be archived directly; inferred reusable methods remain candidates until the user confirms them. Do not generate a production package by default.

## Independent knowledge intake

When the user periodically supplies videos, files, text, screenshots, or mixed material to improve the agent, use `knowledge-intake → knowledge-review → knowledge-proposal` and follow `knowledge-intake.md`. Analyze and propose scoped improvements without entering topic or script approval. Archive, activate a habit, or change a Skill only under the separate authorization and evidence gates in that reference.

## Script-plus-reference fast lane

When the user provides their script and reference video for same-type production, use `script-reference-intake → script-reference-alignment → asset-prompt-draft` and follow `script-reference-fastlane.md`. Skip the five-topic selection; examine reference structure and pacing, then provide one alignment/conflict table. The user script outranks reference expression. Wait for one confirmation of the script and necessary changes, even if the script seems complete. After that, join the same asset-prompt review and Seedance-prompt review sequence as the ordinary route. The reference stays project-only unless `拆解并收录` is explicitly requested.

## 3. Script approval

Turn the selected topic into the script contract in `output-contract.md`. Use one visible causal chain: hook, escalation, turn, payoff, end state. Fit dialogue to duration. Preserve user-edited hierarchy and exact approved lines. For multiple requested formats such as 9:16, 16:9, and 4:3, create independently versioned scripts that may use different shots, pacing, and structure. Present them side by side in one approval response, but track each format's decision independently. Wait for explicit approval of each script or named revision.

## 4. Two-stage production package

After script approval, enter `asset-prompt-draft` and deliver:

1. shot plan with one principal action and one principal camera purpose per shot;
2. asset registry and gap analysis;
3. neutral asset specifications and requested image-provider adapters, with authority and exclusions.

Enter `asset-prompt-review`: record adopted, modified, or rejected decisions, revise only affected assets, and repeat until the user confirms the current asset prompt versions. If no new asset prompt is needed, mark `无需新资产提示词` and confirm existing asset authority; do not force an empty review. Approved prompt text is not proof that a generated image exists.

资产提示词确认后 enter `seedance-prompt-draft`: produce upload order, bindings, chronological Seedance 2.5 prompts, sound, continuity, settings, exclusions, structural verification, and unverified boundaries. Planned but ungenerated images remain marked `待生成/未核验`, never as existing references. Enter `seedance-prompt-review`: record adopted, modified, or rejected prompt decisions, revise affected segments, and repeat until accepted. Then assemble `production-package` from accepted versions without a third blanket approval.

When case evidence was used, attach one `案例依据卡` from `evidence-case-retrieval.md`. It explains why the case was chosen and what was not inherited; it is not proof that the current prompt will render successfully.

Every supplied reference receives one authority and an explicit exclusion. Every shot states an initial state and observable end state. Use the approved previous end state to plan visual continuity. Bind an actual prior frame only for an explicitly requested continuation supported by the chosen interface. Segment timing may be recalibrated after an accepted render, with each prompt still `≤30秒`.

Split a long format version at natural narrative or action boundaries. Every Seedance segment is identified by `format_id` and `segment_id`, and every segment is **每段严格 `≤30秒`**. The next segment's opening description should account for the preceding observable end state; do not compress a 60- or 90-second full video into one prompt.

## 5. Feedback confirmation and revision

Use the same feedback contract within both `asset-prompt-review` and `seedance-prompt-review`. For every asset and prompt, collect `adopted`, `modified`, or `rejected`. When the user changes an item:

1. generate an objective before/after diff without assigning motive;
2. infer a likely reason and mark it as inference;
3. enter `feedback-confirmation` and ask the user to confirm or correct the reason and proposed `project`, `domain`, or `global-personal` scope;
4. make a confirmed habit effective immediately for the next revision and list it under `本次已应用习惯`;
5. enter `revision`, issue a new version, and return to the same item's review stage. An asset revision that changes reference identity or authority may invalidate downstream Seedance prompts; revise only the affected segments before accepting them.

Batch multiple changes into one confirmation table. An unconfirmed reason may remain an objective difference but must not become a habit. Supersede or narrow/expand a habit's scope; never delete its history.

## 6. Finalized package

The exact phrase `适用小付master收录/学习` enters `finalized-package`: freeze only the currently adopted asset and prompt versions. It directly authorizes a Wiki write for already-confirmed reasons and habits without a second approval prompt. Before mutation, require one domain, durable Raw evidence, and named target pages; if any is missing, stop and report the missing requirement. Rejected full versions do not enter the asset library.

## 7. Render review

Enter only when an actual video is available. Establish metadata, extract candidate cuts, build a contact sheet, then reconcile false cuts and VFX transitions. Report each issue as:

`失败变量 → 可见证据 → 最小修改`

Preserve approved elements and rewrite only the failed binding, action, camera instruction, audio instruction, or continuity constraint.

## 8. Learning proposal

Separate preference learning from effect learning. Preference learning uses confirmed user decisions and reasons. Effect learning uses actual rendered-video evidence only. Summarize the approved final artifact and actual evidence. Propose exact target pages and a diff-level description; do not write yet unless the exact finalization phrase already authorized the confirmed content. Follow `knowledge-contract.md`, validate every created or updated ordinary page, update indexes, and append the log.

## Stop conditions

- Domain ambiguous: ask before business retrieval.
- Topic not selected in the ordinary route: do not draft the production script; this does not block the script-plus-reference fast lane.
- Script not approved: do not create production asset or Seedance prompts.
- Asset prompt versions not confirmed: do not create Seedance prompts using them.
- Seedance prompt versions not accepted: do not freeze the complete production package.
- No actual video: do not claim render quality or performance.
- Learning proposal not explicitly approved and exact finalization phrase absent: do not modify the Wiki.
- Finalization requested without domain, durable Raw evidence, or target pages: do not modify the Wiki.
- Required source is outside Raw and has no approved durable location: keep the result conversational and do not learn it.
- Reference URL cannot be saved by a public normal method: keep analysis unarchived and request the original file.
