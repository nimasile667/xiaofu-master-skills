# 小付 master

小付 master 是用于短视频制作的中文 Codex Skill。主入口为 `$shortvideo-growth-agent`。它根据用户已有的脚本、参考片和制作进度选择下一步，可用于梳理选题、拆分镜头、整理素材绑定、写视频提示词，以及区分静态检查与成片验收。先用一个文字简报就能测试核心流程。

## 安装

先解压 `xiaofu-master.zip`，进入含本 README 的 `xiaofu-master` 目录。安装器和离线检查使用 Python 3.10 或更高版本。请使用自己的 Codex 安装和账号。在已安装 Codex 的电脑上，默认复制到当前用户的 `.agents/skills` 目录；也可以用 `--dest` 指定当前 Codex 配置实际读取的 Skills 目录。同名同内容可重复安装，已有不同版本时安装器会显示冲突位置并停止。

**Windows PowerShell**

```powershell
py -3 -B -X utf8 scripts/check.py
py -3 -B -X utf8 scripts/install.py
```

如果 Python 安装提供的是 `python` 命令，可将 `py -3` 换成 `python`。

**Apple Silicon Mac（终端）**

```sh
python3 --version
python3 -B -X utf8 scripts/check.py && python3 -B -X utf8 scripts/install.py
```

安装完在 Codex 中打开新会话，输入 `$shortvideo-growth-agent`。服务账号、模型、FFmpeg 等按所选扩展分别配置。完整依赖、文件来源与分发范围见 [依赖清单](DEPENDENCIES.md) 和 [第三方说明](THIRD_PARTY.md)。本地知识库和自定义安装位置见[配置示例](config.example.md)。

## 最小示例

```text
用 $shortvideo-growth-agent 写一份 12 秒社区图书交换角的横版短片脚本。两个道具是蓝色封面的书和空白书签。给出三个镜头，分别写明时间、可见动作和现场声音。只交付文字分镜。
```

检查三段时间是否衔接到 12 秒、书和书签的动作是否连续，以及是否标明交付阶段。也可以直接使用 [示例简报](examples/brief.md)。

上传一张角色或宠物参考图后，可以直接说：

```text
用 $asset-design 把这张图做成白底四视图。
```

有图像生成工具的宿主可以直接出图。只需要文字时，可说“用 $asset-design 根据这张图写四视图提示词”。[资产设定说明](skills/asset-design/SKILL.md)

## 核验与许可

需要检查主 Skill 自己能找到哪些直接扩展时，运行 `python3 -B skills/shortvideo-growth-agent/scripts/validate_installation.py --extensions`。这个命令检查主入口的路由和可见的包内子入口。整套项目的递归依赖、未分发项和宿主能力另见 [依赖清单](DEPENDENCIES.md)。

`scripts/check.py` 校验发行文件的 SHA-256、解析 Python 与 JSON，并执行主 Skill 的离线安装验证。只检查文件时加 `--files-only`。实际检查结果及尚需验证的环境见 [验证记录](VALIDATION.md)。

小付 master 自有、可公开的部分采用 [MIT](LICENSE)。各第三方组件的授权范围、作者、来源和许可按 [THIRD_PARTY.md](THIRD_PARTY.md) 及各组件随附声明执行。
