# Preference Learning

Use this contract when the user adopts, modifies, rejects, finalizes, or asks 小付master to learn from an asset or prompt.

## Two independent evidence tracks

- **preference learning** records what the user chose, the confirmed reason, and where that choice should apply. It may be valid before rendering.
- **effect learning** records whether a prompt produced the intended result. It requires an actual rendered video and must cite visible evidence.

Never treat a preference as proof of generation quality. If no video exists, mark effect evidence `unverified`.

## Artifact identity

Each item carries:

- `artifact_id`: stable identity across revisions;
- `format_id`: independent format version, such as `9x16`, `16x9`, or `4x3`;
- `segment_id`: Seedance segment within that format;
- `version`: monotonically increasing item version;
- `decision`: `adopted`, `modified`, or `rejected`;
- `final_status`: `working` or `final`.

A full video may be 60 or 90 seconds, but each Seedance segment remains at most 30 seconds.

## Feedback loop

For each modification, generate an objective diff first. Then infer a likely reason, label it as inference, and ask the user to confirm or correct both reason and scope. Batch multiple changes in one table. The allowed scopes are:

- `project`: current project only;
- `domain`: current business namespace only;
- `global-personal`: cross-business working or expression preference only.

After confirmation, the habit is immediately active for the next revision. A specific business creative rule cannot become `global-personal` from one case; cross-business promotion still requires the evidence and approval in `knowledge-contract.md`.

Apply guidance in this order:

`current explicit instruction > approved script and authoritative assets > project habit > domain habit > global personal habit > skill defaults`

List applied habits in every revision. If higher-priority evidence conflicts, skip the habit and state why. To change a habit, create a `superseded` record or adjust its scope; do not erase prior evidence.

## Finalization and archive fields

The exact phrase `适用小付master收录/学习` freezes the currently adopted versions and directly authorizes archiving already-confirmed content. It does not confirm pending reasons or scopes.

Legacy learning records remain valid without a `learning_kind`. Once any specialized finalization, preference, or effect field appears, `learning_kind` is mandatory; do not accept a finalization phrase or final artifact field by itself. A `learning_kind: finalized-package` record must identify the adopted final package:

```yaml
learning_kind: finalized-package
final_artifact: "[[wiki/02-资产/品牌内容/最终制作包-manifest.md]]"
finalization_phrase: "适用小付master收录/学习"
target_pages:
  - "[[wiki/01-项目/品牌内容/项目复盘.md]]"
final_decisions:
  - "asset|asset-character|all|na|v4|adopted|final|na"
  - "seedance-prompt|prompt-main|9x16|S01|v3|adopted|final|30"
  - "seedance-prompt|prompt-main|16x9|S01|v2|adopted|final|29.5"
```

`final_artifact` is the authoritative package manifest, not an arbitrary individual prompt. It must resolve inside the same business namespace under `wiki/02-资产`. Each `final_decisions` item is `artifact_kind|artifact_id|format_id|segment_id|version|decision|final_status|duration_seconds`; `artifact_kind` is exactly `asset` or `seedance-prompt`, all identifiers are required, and only `adopted|final` items may be frozen. A static asset uses `artifact_kind=asset`, `segment_id=na`, and `duration_seconds=na`. A `seedance-prompt` requires a real segment ID and numeric duration `>0` and `≤30`; an asset cannot be labeled as a prompt to bypass duration validation. Reusing a segment name across formats is valid because `format_id` is part of the independent identity.

To promote a habit in a finalized package, add `confirmed_reason`, `reason_status: confirmed`, and `habit_scope: project|domain|global-personal` together. A `learning_kind: preference` record always requires all three. If the reason or scope is still pending, omit all three: archive only the final result and objective diff, never a habit. All links must resolve to real files within their declared vault root after path normalization; lexical prefixes such as `raw/../wiki/` are invalid. Raw sources may contain extra hierarchy, but their resolved path segments must contain exactly the record's one known domain and no other known domain. `target_pages` must be same-domain content pages inside `wiki/`; indexes and `wiki/log.md` are updated separately and are not target content pages. Before writing, stop if the business domain, durable Raw source, or named target pages are missing.

An effect record uses the actual render rather than the finalization fields:

```yaml
learning_kind: effect
render_evidence: "[[raw/02-资产/品牌内容/final-render.mp4]]"
visible_evidence: "直接观察到的成片证据与 QA 结论依据"
qa_result: pass
```

`render_evidence` must resolve inside the same-domain Raw root and have both a supported extension and recognizable container signature: MP4/MOV `ftyp`, WebM/MKV EBML, or AVI `RIFF...AVI`. This is a minimal evidence-type check, not proof that the file fully decodes. `visible_evidence` is required, and `qa_result` is `pass`, `fail`, or `mixed`. A renamed text file, prompt, lint report, image, or approval statement is not video evidence.

Archive placement:

- `02-资产`: only frozen, adopted final assets and prompts;
- `01-项目`: version decisions, confirmed reasons, final choice, and outcomes;
- `04-辅助`: confirmed reusable habits and useful counterexamples.

Rejected full versions are not official assets. Retain only the minimum diff and confirmed reason needed for audit or a useful counterexample.
