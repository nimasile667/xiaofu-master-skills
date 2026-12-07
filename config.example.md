# 本地设置示例

核心文字流程和离线自检可直接运行。需要接入自己的知识库或安装所有技能到自选位置时，在当前终端设置相应环境变量。将下方示例路径换成本机已授权目录。

PowerShell

```powershell
$env:XIAOFU_SKILLS_ROOT = Join-Path $HOME ".agents/skills"
$env:XIAOFU_VAULT = Join-Path $HOME "creative-vault"
```

macOS zsh

```sh
export XIAOFU_SKILLS_ROOT="$HOME/.agents/skills"
export XIAOFU_VAULT="$HOME/creative-vault"
```

扩展服务如需登录，请通过对应提供方在本机授权。实际配置单独保存。
