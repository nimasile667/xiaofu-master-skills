# 第三方组件与复原

以下七个上游项目提供本发行的 36 个顶层技能目录。每个顶层技能目录附带许可文字。发布包根目录的 MIT 许可仅适用于本项目自行编写的部分。上游作者、版权声明和许可全文以相应 LICENSE、NOTICE 为准。解压后在本包运行 `python -B -X utf8 scripts/install.py` 安装已随附的文件。

| 上游及固定提交 | 授权与来源 | 本包内容 |
|---|---|---|
| Visual Skills · `61a60d317f0fa0c3dc98902e58a7cb178838ae3f` | Serge Shima，[上游快照](https://github.com/smixs/visual-skills/tree/61a60d317f0fa0c3dc98902e58a7cb178838ae3f) · [CC BY 4.0](licenses/visual-LICENSE.txt) · [作者与方法来源声明](licenses/visual-NOTICE.txt) | video、image 两个入口及全部配套参考。入口改名为 `visual-skills-video` 和 `visual-skills-image`，同包链接随目录调整。 |
| O-Side Media · v3.42.0 · `6a6a5dd105d285782dd6992692be4d8b3825ca13` | O-Side Media，[上游快照](https://github.com/OSideMedia/higgsfield-ai-prompt-skill/tree/6a6a5dd105d285782dd6992692be4d8b3825ca13) · [MIT](licenses/oside-LICENSE.txt) | `oside-higgsfield` 包含 prompt、acting、troubleshoot、Seedance 2.5 与其模式、合成手册，另含镜头词汇、约束和 YAML 参数快照。 |
| Creator Buddy · `edf46c567ff54b72ee2157d06f3a02dbd67aaa9c` | SpaceZephyr / Creator Buddy contributors，[上游快照及 MIT 声明](https://github.com/SpaceZephyr/creator-buddy/tree/edf46c567ff54b72ee2157d06f3a02dbd67aaa9c) · [本包所附 MIT 条款](licenses/creator-LICENSE.txt) | 总入口与公众号、小红书、视频三个子目录，共有 32 个子入口，含运行用脚本、页面模板及操作文档。 |
| drama-skills · `33eb7fece523fb705869dff3f4c95c58ce9b577d` | drama-skills contributors，[上游快照](https://github.com/zenstory-ai/drama-skills/tree/33eb7fece523fb705869dff3f4c95c58ce9b577d) · [MIT](licenses/drama-LICENSE.txt) | `short-drama` 及 develop、write、assets、image-prompts、storyboard、video-prompts、produce、edit、review、novel-analyze 十个子技能。 |
| Short-Drama Director Suite · v7.4.26 · `6f16955c57053d77ea0ffbdbbf3a7985a3e0080a` | Short-Drama Director Suite contributors，[上游快照](https://github.com/lixiaoxiao9888-create/manju-laoli-skill/tree/6f16955c57053d77ea0ffbdbbf3a7985a3e0080a) · [MIT](licenses/laoli-LICENSE.txt) | `short-drama-director` 及十二个 `sd-*-engine` 目录，含对应参考和校验脚本。 |
| shuohao-skills · `5612d2a0bd5f19d978c3ee19d1e42840335e3b4b` | 烁皓，[上游快照](https://github.com/eternityspring/shuohao-skills/tree/5612d2a0bd5f19d978c3ee19d1e42840335e3b4b) · [Apache 2.0](licenses/shuohao-LICENSE.txt) · [NOTICE](licenses/shuohao-NOTICE.txt) | character-refs、novel-art、novel-characters、novel-outline、novel-script、novel-staging、novel-storyboard 七个独立技能。 |
| content-skills · `349e495d97029a3e6303a7510e3f39c73f36d8fe` | Vyralcontent，[上游快照](https://github.com/vyralcontent/content-skills/tree/349e495d97029a3e6303a7510e3f39c73f36d8fe) · [MIT](licenses/viral-LICENSE.txt) | `viral-short-form` 的创意、脚本模板及参考资料。 |

## 发行调整

- Visual Skills 采用固定提交中的上游文件，保留 Serge Shima 署名，以及上游 NOTICE 中对 agentara 的方法归属说明。
- O-Side 使用精简路由入口。删去涉及具名制作简报和工作室案例的段落，选入项目实际引用的四个子模块。原文中指向通用指南、脚本、其他模型模块和账户执行功能的外部路径，需要下面的完整上游检出目录。此包的运行范围是编写和审读提示词。
- Creator Buddy 上游的 README 和 SKILL 元数据都明确指定 MIT，固定提交没有单列 LICENSE 文件。本包随附标准 MIT 条款，并注明项目归属。示例账号和令牌以占位符表示，跳过含个人联系方式的推广页和第三方图片。其平台查询、下载和生成脚本按各自说明使用自备的服务配置；执行这类脚本可能访问外部服务。
- drama、老李和烁皓使用公开 Git 归档里的文件。省略发布自测、历史记录、样片、截图、示范工程和部分营销 README；脚本所需的结构定义和程序模板按功能保留。仅在公开原始快照内可定位的跨包 Markdown 链接改为上游固定链接。老李有一处主目录示例改为项目根占位符；ComfyUI 画布自动化示例和写实分镜示例从精简发行中省略。
- 烁皓 `novel-characters/scripts/novel-characters.mjs` 的上游模板字符串实际包含一个零字节。本发行把该字节拼写为 JavaScript 转义 `\x00`，执行时的分隔符相同。各技能仍附 Apache 原文和 NOTICE。
- 补全上游仓库级检验工具、旁支模型说明、样例驱动测试和某一模块的未收录文档时，请对照固定提交。使用上游测试需要上游自己的样例和依赖。运行本公开包的检查请用 `scripts/check.py`。本地业务定制、个人资料、缓存、账号状态和私有回归文件没有分发权凭证，不作为开源源码提供。

## 从固定提交复原

使用上表链接进入固定提交，下载 ZIP 并解压，即可在独立目录中读取该版本全部文件。也可用 Git。下面以 O-Side 为例，命令仅检出仓库：

```sh
git clone https://github.com/OSideMedia/higgsfield-ai-prompt-skill.git oside-upstream
git -C oside-upstream checkout --detach 6a6a5dd105d285782dd6992692be4d8b3825ca13
git -C oside-upstream rev-parse HEAD
```

其他项目的仓库名和提交对应上表。Visual Skills 的源码入口是仓内 `video/` 和 `image/`；drama、烁皓和 Vyralcontent 在 `skills/<技能名>/` 下；老李套件的各技能位于仓库顶层；O-Side 与 Creator Buddy 都以仓库根 `SKILL.md` 为入口，其模块和共享文档依赖该目录结构。如需完整上游套件，应单独检出并从上游根目录运行，保留兄弟目录和相对路径。

## 单独取得的工具

| 标识 | 已核验信息 | 手动恢复 |
|---|---|---|
| `seedance-25` | 独立的 Seedance 2.5 绑定和校验适配器。本次取得的本地版本没有可核实的开源许可和公开发行仓库，含整理自平台材料的参考，其入口 SHA-256 为 `b410340a7d38e9d403715f1eedb80f5e890a7c493e2afa47dd3684f8e3ffe396`。 | 从原提供者取得可用授权的完整技能目录，含 `SKILL.md`、`references/` 和 `scripts/lint_prompt.py`，放入自己的技能目录；进入该目录运行 `python scripts/lint_prompt.py --help` 检查入口。O-Side 模块与此适配器职责不同。 |
| `video-shots` | 本地入口 v1.0.0 元数据声明 Apache-2.0，README 提及从烁皓项目学习；本次未定位可验证的发行归属及完整版权说明。入口 SHA-256 为 `ddc7558d386124d0bf1c39460387a97f92a797978802741259f0da2c682f1834`。 | 向原提供者取得该版本及许可，整体安装为 `video-shots/`，保留其中的 Node.js 脚本和参考。 |

其他按需技能和宿主工具的状态见 [依赖说明](DEPENDENCIES.md)。

## 已验证的组件级操作

- drama 的 `short-drama/scripts/selftest.py`、`short-drama-edit/scripts/selftest.py`、`short-drama-produce/scripts/selftest.py` 均随附。安装后从各自技能根目录执行 `python -B -X utf8 scripts/selftest.py`。三个程序在本发行快照上实际通过测试，主模块包含 17 项，生产模块包含 8 项。
- O-Side 离线提示词诊断可在 `oside-higgsfield/` 下执行 `python -B -X utf8 scripts/seedance_lint.py --help` 或 `python -B -X utf8 scripts/seedance_lint.py --file prompt.txt`。随附 preflight、refresh_specs、sync_specs 及模型规格。样本文字的离线诊断实际运行成功；会触发模型操作、写记账数据库或更新上游规格的选项属于完整上游工作流，需自行取得相应服务及工具。
- 老李编导套件的常规提示词校验工具位于 `short-drama-director/scripts/validate_prompt.py`。同套件资料中缩写的资产交付、空间台账、台词语速等参考位于 `short-drama-director/references/`。旁白规则和打戏分层分别在 `sd-jieshuo-engine/references/`、`sd-combat-engine/references/`；H3 适配器所提的其他英文指南应从独立提供者取得。
- 老李的 `slice_context.py --self-test` 实测六个阶段切片和估算通过。`check_package.py` 用于核验**完整上游发行仓库**，会要求固定数量的历史文件、示范文稿与仓库级结构。在这个精简包中实跑后仍有 7 项未通过，涉及 CHANGELOG 历史声明与版本记录、参考库计数、被排除的写实分镜和导演风格示例，以及这些示例之间的一致性。入口 README 已从固定提交恢复。要运行原作者完整发行检查，请独立检出并运行上表固定提交，使用 UTF-8 环境。精简包安装及文件完整性由本包根目录 `scripts/check.py` 检查。
- Creator Buddy 的 `gzh-Skills/references/my-voice.md` 替换为无账号内容的空白文风表；公众号及两处小红书数据格式示例换为虚构条目。O-Side 合成指南的人物模型别名换为通用占位符。以上改动由本发行维护者完成。
