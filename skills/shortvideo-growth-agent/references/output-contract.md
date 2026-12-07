# Output Contract

Always begin with `当前阶段` and `待确认项`. End with `验证与未验证边界`. Include only the sections relevant to the active stage.

## 脚本＋参考视频直通

提交脚本与参考片后，不输出五个选题。先交付一次对齐审批表；逐画幅注明脚本版本与总时长：

| format_id / 脚本段落 | 脚本内容 | 参考片可借鉴功能 | 冲突与修改建议 | 不可照搬内容 | 处理决定 |
| --- | --- | --- | --- | --- | --- |

附参考片拉片依据（关键客观描述的时间码、复核状态和未复核范围）、脚本需保留的对白/人物/结局、素材权限或来源风险、缺失信息和待确认项。单人自检不得标成独立复核；无音频、误切点和未验证数据应明确标注。用户确认脚本及对齐表后，先交付资产提示词供审核；确认后再交付 `Seedance 2.5 production package` 供提示词审核。每段提示词不超过 30 秒。参考片默认只用于本项目，不自动收录到通用灵感。

## 优质视频拆解与收录

独立入口交付：`来源与保存状态`（原链接/本地来源、公开可查看性、获取时间、权利风险、Raw 路径、复制前后 SHA-256）、`客观拉片表`（候选切点、人工复核镜长、画面/运镜/动作/声音、误切修正）、`逐段客观描述与复核`（五方面覆盖、时间精度、描述初稿、可定位纠错、修订版、验收结论及未复核项）、`事实与推断分栏`、`可迁移手法候选`、`不可照搬内容`、`归档结果`。单人自检注明自检，不冒称独立验收。听不清对白和无法核验的播放表现写 `未验证`；“优质”仅注明为用户选择。无原片 Raw 时写 `未入库，等待原片`，不得给出 Wiki 已收录链接。确认前手法状态为 `candidate`，不进入有效 `04-辅助` 方法。默认不附脚本或 Seedance 提示词。

在拆解中另列可多选的逐段亮点卡，并把类别写入资源页 `tags` 便于检索；不为九类分别创建目录。每张卡按下表记录，类别只从 `reference-intake.md` 的九类中选择：

| 时间码 | 亮点类别 | 可见／可听做法 | 作用推断 | 可迁移方法候选 | 不可照搬元素 | 证据状态 |
| --- | --- | --- | --- | --- | --- | --- |

画幅、总时长、平台可作为视频级检索字段；亮点卡的时间码必须能回到原片核对。只有用户描述、没有可检查原片时，仅可在会话中示意并标 `用户描述／未核验`；不进入正式收录，不得伪称实测或已归档。

## 知识材料投喂与优化

视频、文件、文字、截图或混合材料用于提升小付master时，先列材料来源、可访问状态及业务归属，再输出：

| 材料与定位 | 可核验事实 | 候选改进 | 目标阶段或 Skill | 建议范围 | 冲突或风险 | 验证方式 | 建议动作 |
| --- | --- | --- | --- | --- | --- | --- | --- |

将事实、用户偏好、外部观点和经成片验证的效果分开。结尾明确 `仅分析未入库 / 候选待确认 / 已批准入库`；若建议修改 Skill，给出具体行为差异预览，但不在普通材料提交时直接修改。未经确认的材料不列入下一轮“本次已应用习惯”。

## Topic cards

Return five comparable cards by default; follow an explicit user-requested count:

| Field | Required content |
| --- | --- |
| 选题 | Working title and one-sentence concept |
| 0–3秒钩子 | First visible abnormality, stake, or promise |
| 用户情绪 | Intended tension, curiosity, delight, fear, or recognition |
| IP关联 | Verified product, audience, story-world or brand connection |
| 可用资产 | Existing authoritative assets and critical gaps |
| 制作难度 | Low, medium, or high with the concrete driver |
| 差异点 | How it differs from nearby cases |
| 风险 | Canon, platform, asset, text, or execution risk |
| 依据 | Wiki/Raw link, supplied brief, or current cited source; mark inference |

## Script

Use this order:

1. `项目信息`: domain, objective, platform, aspect ratio, duration.
2. `角色选择`: role, relationship, initial state, authoritative asset.
3. `整体方向`: hook, conflict, turn, payoff, final state, tone.
4. Per shot: `Visual`, `Action`, `Audio`.

Use the user's established script layout when supplied. Each shot includes time range, location, screen direction, composition or camera, one main action, reaction or state change, and observable end state. Assign every spoken line to a speaker and delivery.

When multiple formats are requested, return one independently versioned script per `format_id`, followed by one parallel approval table. A decision on one format must not regenerate or invalidate another approved format.

## Asset registry and prompt

| Asset | Status | Purpose | Authority | Must not transfer | Needed output |
| --- | --- | --- | --- | --- | --- |

Create a prompt only for a real identity, state, scale, geometry, or environment gap. First write a provider-neutral specification: subject identity, required views or pose, geometry, materials, composition, lighting, aspect ratio, and exclusions. Then add only the requested adapter:

- GPT Image 2: emphasize precise identity, layout, edit/reference authority, and concrete exclusions.
- For a requested model adapter, consult its installed documentation. Use `promptor` only if installed and applicable; otherwise deliver the neutral specification and label unverified platform features.

Do not call generation tools.

### 资产提示词审核

先交付分镜、资产引用/排除表和缺失资产提示词。审核表逐项列 `artifact_id / format_id / version / adopted|modified|rejected / 修改意见 / 当前状态`；用户修改后只重做受影响资产并记录客观差异。资产提示词审核通过后才制作依赖它的 Seedance 分段提示词。若无缺失资产，明确写 `无需新资产提示词`、列出既有权威资产，然后直接进入视频提示词阶段。批准资产提示词不等于图片已经生成或视觉质量通过。

## Seedance 2.5 production package

资产提示词已确认后，return in this order:

1. copy-ready prompt for each Seedance segment;
2. upload order and alias table;
3. one authority and exclusion per reference;
4. accepted asset-prompt versions or links, with ungenerated images marked `待生成/未核验`;
5. provider settings;
6. lint result if an adapter was available; otherwise report the manual check, pending platform lint and render review.
7. one `案例依据卡` when a prior or public case materially influenced the prompt.

Each chronological shot states initial frame, framing and camera move, action and physical contact, dialogue or sound, continuity handoff, and visible end state. Avoid generic cinematic adjectives without a viewer-facing purpose.

### 案例依据卡

| 锚点案例与来源 | 模型/版本与日期 | 复测状态 | 选择理由 | 可迁移结构 | 不可照搬表达 | 当前任务验证边界 |
| --- | --- | --- | --- | --- | --- | --- |

Only include this card when a case actually influenced the plan or prompt. A repository label, popularity score, or external reproduction does not prove the current business assets and prompt will work.

For a full video longer than 30 seconds, return a segment manifest. Every row identifies `artifact_id`, `format_id`, `segment_id`, `version`, time range, duration, previous end state, and next initial state. No Seedance prompt segment may exceed 30 seconds.

### 提示词审核

逐段列 `artifact_id / format_id / segment_id / version / duration_seconds / adopted|modified|rejected / 修改意见`。用户修改后只重做受影响片段，并检查与已确认资产提示词及前后段状态是否冲突。通过后把已采纳的资产和视频提示词合成最终制作包，不重复请求笼统的制作包批准。每段实际生成后标 `待生成 / 已生成待审 / 已采纳 / 需修订`；仅用已采纳片段的实际结束画面校准后续片段时长、开场状态与提示词，始终保持单段 `≤30秒`。

## Package feedback

### 版本决策表

| artifact_kind | artifact_id | format_id | segment_id | version | decision | final_status | duration_seconds |
| --- | --- | --- | --- | --- | --- | --- | --- |

Use `asset` or `seedance-prompt` for `artifact_kind`; only `adopted`, `modified`, or `rejected` for `decision`; and `working` or `final` for `final_status`. Assets use `segment_id=na` and `duration_seconds=na`. Seedance prompts require a real segment ID and duration no longer than 30 seconds.

### 修改原因确认表

| artifact_id | 客观差异 | Agent推断原因 | 用户确认原因 | 建议范围 | 确认范围 | 习惯状态 | 效果证据 |
| --- | --- | --- | --- | --- | --- | --- | --- |

Leave `用户确认原因` and `确认范围` visibly pending until confirmed. A confirmed reason becomes active for the next revision; an inference alone does not.

### 最终采用清单

List only the adopted versions frozen by the exact finalization phrase, with their final artifact links. Do not reproduce rejected full versions as official assets.

### 本次已应用习惯

List the habit, scope, evidence record, and whether it was applied or skipped due to a higher-priority current instruction.

## Render review

Separate measured facts, direct visual observations, production inferences, and marketing judgments. For every defect use `失败变量 → 可见证据 → 最小修改`. Do not use prompt intent as proof of rendered success.

## Learning proposal

Include:

- source and business scope;
- approved final version;
- render evidence or approval basis;
- successful pattern;
- failed pattern or counterexample;
- applicability and exclusions;
- proposed Wiki pages and index/log changes;
- concise diff preview;
- explicit note that no write occurs until approval, except the exact finalization phrase authorizing only already-confirmed content and the separate `拆解并收录` authorization for original video plus objective resource page (not inferred method).
