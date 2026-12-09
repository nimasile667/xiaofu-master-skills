# 依赖与来源

基础文字工作流需要一个能读取 Skill 的 Codex 宿主和随包的 `shortvideo-growth-agent`。安装器与离线检查使用 Python 3.10 或更高版本的标准库。首次运行可直接用 README 的文字示例。

逐项清单列出 171 个技能、子模块和有名的外部适配入口。每项包含用途、调用关系、来源和版本证据、许可、安装方式、原入口及本包位置。当前有 74 个入口随包，含主入口。所有扩展按任务选择。[机器可读清单](dependency-manifest.json) · [第三方分发说明](THIRD_PARTY.md)

## 选择路线

| 目标 | 按需使用 | 条件 |
| --- | --- | --- |
| 文字简报、脚本、素材绑定、反馈与复盘 | 主 Skill 与包内 references | 使用文字宿主即可执行 |
| 参考片测量和解释 | video-shots、precise-video-description、video-description-oversight、storyboard-shot-breakdown、reference-media-analysis | 自动测量依赖 Node 18+、FFmpeg、ffprobe；其他方法可根据实际观看范围给出时间码 |
| 角色、故事、分镜、短剧 | 漫剧和编导目录列出的 34 个入口，或 director-desk 等单项专家 | 每种交付只取匹配分支；scene-construction 需要 creative-writing-craft 的场景资料 |
| 单图制作角色或宠物四视图 | [资产设定](skills/asset-design/SKILL.md) | 一张能辨认主体的参考图即可。出图时使用宿主图像生成工具，只写提示词时使用文字宿主。 |
| 角色图或视频提示 | visual-skills-image、visual-skills-video 以及 O-Side 所需子项 | 视频 2.5 专用 lint 使用 seedance-25/scripts/lint_prompt.py；没有适配器时标注未执行 |
| 平台内容研究 | creator-buddy 与选中平台查询子项 | 受限查询需要相应已授权后端；已有公开来源可直接阅读 |
| 可选 B-roll 和渲染 | Creator Buddy 的视频入口可转交 HyperFrames 或其它宿主适配器 | 选中实际制作分支时才准备工具、素材与服务 |

## 来源与版本

| 来源 | 对照基线 | 范围 |
| --- | --- | --- |
| [visual-skills](https://github.com/smixs/visual-skills) | `61a60d317f0f` · CC BY 4.0 | 清单 2 项，随包 2 项 |
| [higgsfield-ai-prompt-skill](https://github.com/OSideMedia/higgsfield-ai-prompt-skill) | `6a6a5dd105d2` · MIT | 清单 36 项，随包 5 项 |
| [creator-buddy](https://github.com/SpaceZephyr/creator-buddy) | `edf46c567ff5` · MIT（主仓；附带素材按其各自声明） | 清单 33 项，随包 33 项 |
| [shuohao-skills](https://github.com/eternityspring/shuohao-skills) | `5612d2a0bd5f` · Apache-2.0 | 清单 7 项，随包 7 项 |
| [drama-skills](https://github.com/zenstory-ai/drama-skills) | `33eb7fece523` · MIT | 清单 11 项，随包 11 项 |
| [manju-laoli-skill](https://github.com/lixiaoxiao9888-create/manju-laoli-skill) | `6f16955c5705` · MIT | 清单 13 项，随包 13 项 |
| [content-skills](https://github.com/vyralcontent/content-skills) | `349e495d9702` · MIT | 清单 1 项，随包 1 项 |
| [Seedance2-Storyboard-Generator](https://github.com/liangdabiao/Seedance2-Storyboard-Generator) | `aceab4e277aa` · 许可未由所查安装证据确认 | 清单 1 项，随包 0 项 |
| [shanyin-screenwriting-master](https://github.com/Shanyin-ai/shanyin-screenwriting-master) | `ca20ce245ae0` · 许可未由所查安装证据确认 | 清单 1 项，随包 0 项 |
| [shanyin-director-master](https://github.com/Shanyin-ai/shanyin-director-master) | `30f0daecaf07` · 许可未由所查安装证据确认 | 清单 1 项，随包 0 项 |
| [hyperframes](https://github.com/heygen-com/hyperframes) | 见单项记录，未核实统一发行提交 · 许可未由所查安装证据确认 | 清单 21 项，随包 0 项 |

`video-shots` 的原安装入口声明 1.0.0 和 Apache-2.0。其 README 提及的方法来源不足以证明整个本地目录可再分发。缺少许可证、完整发布来源或版本证据的工具，在 JSON 对应字段标为 `null`。仓库地址用于定位，具体分发授权见第三方说明。

## 路径、重名与检测结果

- `public_entry_paths` 给出实际发行相对路径。`entry_locator` 与 `referenced_by.evidence` 给出原安装中可重建的逻辑路径。重写后的公开版文件行号可能不同。`installed_in_inspected_registries` 描述原审核环境。
- 原索引优先按项目明确指定位置解析，随后查 Codex 用户注册根、其他已注册用户根和技能的实际目标。同一真实目标合并。`cinematic-shot-direction` 在另一用户注册根可找到。指定单一搜索根运行检查时，缺失报告仅适用于该根。
- `visual-skills-image`、`visual-skills-video` 使用项目指定名称。历史独立的 `image`、`video` 仅在名称冲突说明中出现。Higgsfield 官方宿主工具和 O-Side 提示词套件各自配置。`general-video`、`media-use` 和 HyperFrames 域技能如有多份，先用承载当前项目的同套件版本；历史快照选择的注册域由 JSON 记录。
- Creator Buddy 的 `gzh-Skills/xhs-hotnotes` 注册为 `xiaohongshu-search`。O-Side 的 `skills/shared` 存放共用规则文件。只有带 `SKILL.md` 的实际入口计入套件子项。
- 各技能自己的安装说明、测试、更新日志、示例、第三方库名、平台 API、宿主命令和注册目录中的无关邻居均单独判读。`gsap`、`animejs`、`three`、`lottie`、`waapi`、`css-animations` 是上游列出的技术或同名适配名，单列为 `technology-or-adapter`。旧验证脚本对 skill-creator 的依赖标为 `legacy-validation-only`。
- 旧名称或可选外部接口如 `hyperframes-media`、`shot-recipes`、`creative-director` 保留调用出处。按需外置工具的存在、版本与授权均由部署者在自己的宿主核对。`douyin-daily-hot` 在原接入约定中明确排除。

## 逐项索引

下表按原集成用途分组。机器清单支持按 `name` 查找某个入口，核对调用文件、行号、许可和是否随包。组合件在 `skills/` 下保留从属路径。裁剪适配版的子功能与上游完整版可能有差异。[逐项 JSON](dependency-manifest.json)

| 项目 | 原集成或本包入口 |
| --- | --- |
| 小说和角色资产 | `character-refs`、`novel-art`、`novel-characters`、`novel-outline`、`novel-script`、`novel-staging`、`novel-storyboard` |
| 短剧流程 | `short-drama`、`short-drama-assets`、`short-drama-develop`、`short-drama-edit`、`short-drama-image-prompts`、`short-drama-novel-analyze`、`short-drama-produce`、`short-drama-review`、`short-drama-storyboard`、`short-drama-video-prompts`、`short-drama-write` |
| 漫剧导演与专项引擎 | `sd-asset-engine`、`sd-combat-engine`、`sd-decision-engine`、`sd-feed-engine`、`sd-jieshuo-engine`、`sd-overseas-engine`、`sd-qc-engine`、`sd-real-engine`、`sd-recon-engine`、`sd-script-engine`、`sd-storyboard-engine`、`sd-xuanhuan-engine`、`short-drama-director` |
| 平台内容套件 | `baokuan-article-analysis`、`baokuan-title-generator`、`creator-buddy`、`global-content-search`、`gzh-explosive-content-detector`、`gzh-longform-writer`、`gzh-positioning`、`gzh-short-post`、`space-chart-image`、`space-gzh-cover`、`space-text-logic-diagram`、`space-video`、`space-video-audio`、`space-video-broll`、`space-video-broll-sketch`、`space-video-cover`、`space-video-edit`、`space-video-script`、`space-video-subtitle`、`space-video-topic`、`space-video-transcript`、`space-wechat-layout`、`space-xhs-account-audit`、`space-xhs-buddy`、`space-xhs-cover`、`space-xhs-hotspot`、`space-xhs-image`、`space-xhs-note-analytics`、`space-xhs-positioning`、`space-xhs-title`、`space-xhs-writer`、`xhs-html`、`xiaohongshu-search` |
| Higgsfield 提示套件 | `higgsfield-3d`、`higgsfield-acting`、`higgsfield-apps`、`higgsfield-assist`、`higgsfield-audio`、`higgsfield-camera`、`higgsfield-canvas`、`higgsfield-character-design`、`higgsfield-cinema`、`higgsfield-content-factory`、`higgsfield-facs`、`higgsfield-gpt-image-2`、`higgsfield-image-shots`、`higgsfield-marketing-studio`、`higgsfield-mixed-media`、`higgsfield-models`、`higgsfield-moodboard`、`higgsfield-motion`、`higgsfield-motion-design`、`higgsfield-pipeline`、`higgsfield-prompt`、`higgsfield-recall`、`higgsfield-recipes`、`higgsfield-repurpose`、`higgsfield-scene-engine`、`higgsfield-seedance`、`higgsfield-seedance-2-5`、`higgsfield-seedance-vfx`、`higgsfield-shotlist-director`、`higgsfield-soul`、`higgsfield-stack`、`higgsfield-style`、`higgsfield-troubleshoot`、`higgsfield-vibe-motion`、`higgsfield-workspaces`、`oside-higgsfield` |
| HyperFrames 延伸分支 | `embedded-captions`、`faceless-explainer`、`figma`、`general-video`、`hyperframes`、`hyperframes-animation`、`hyperframes-audio`、`hyperframes-cli`、`hyperframes-core`、`hyperframes-creative`、`hyperframes-keyframes`、`hyperframes-registry`、`hyperframes-studio`、`media-use`、`motion-graphics`、`music-to-video`、`pr-to-video`、`product-launch-video`、`remotion-to-hyperframes`、`slideshow`、`talking-head-recut` |
| 其它直接扩展 | `asset-design`、`cinematic-shot-direction`、`creative-writing-craft`、`director-desk`、`director-master`、`generated-media-qa`、`precise-video-description`、`promptor`、`reference-media-analysis`、`scene-construction`、`screenwriting-master`、`script-format`、`seedance-25`、`seedance-storyboard-generator`、`story-planning`、`story-review`、`storyboard-previsualization`、`storyboard-shot-breakdown`、`video-description-oversight`、`video-shots`、`viral-short-form`、`visual-skills-image`、`visual-skills-video` |
| 其它外置延伸入口 | `content-digest`、`creative-director`、`data-analysis`、`frontend-design`、`hyperframes-media`、`image-studio`、`imagegen`、`libtv-skill`、`motion-doctrine`、`podcast-script-generator`、`remotion-video`、`space-article-cover-and-batch-illustration`、`topic-collector`、`topic-generator`、`x-post`、`xhs-content-research`、`xhs-ops-copilot`、`xiaohongshu-content-tools` |
| 动画技术适配 | `animejs`、`css-animations`、`gsap`、`lottie`、`three`、`waapi` |
| 旧安装验证 | `skill-creator` |
| 可选卡库 | `shot-recipes` |
