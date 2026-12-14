# Cassie Voice · AstrBot 会话语音开关

在 Discord 私聊里输入 `!voice off`，接下来的回复就用文字。想听语音时输入 `!voice on`。插件只调整当前 AstrBot 会话的 TTS 开关，命令回执始终使用文字。

## 使用

| 命令 | 作用 |
| --- | --- |
| `!voice` 或 `!voice status` | 查询当前会话的开关状态 |
| `!voice on` | 允许当前会话使用已配置的语音合成服务 |
| `!voice off` | 关闭当前会话后续回复的语音合成 |

示例使用 `!` 作为唤醒前缀。请按自己的 AstrBot 配置替换它。开关命令可以重复发送。

## 安装与验证

1. 将仓库中的 `main.py` 和 `metadata.yaml` 放入 AstrBot 的 `data/plugins/astrbot_plugin_cassie_voice/` 目录。在插件面板重新加载并启用「Cassie 会话语音开关」。
2. 在当前配置中开启语音回复并选好可用的 TTS 提供商。插件复用 AstrBot 的提供商，安装包不含语音模型或参考音频。
3. 在同一私聊依次发送 `!voice off` 和 `!voice status`。两次都应收到「本会话语音开关：已关闭。」。发一句普通消息检查文字回复。
4. 发送 `!voice on` 后请机器人「只说晚安」。如果需要每次都合成，检查语音触发概率是否为 1。

## 排查

- **机器人把命令当作聊天。** 检查插件是否已加载，以及当前会话的唤醒前缀。
- **面板总开关依然打开。** 会话开关独立保存，用 `!voice status` 查看本会话状态。
- **已开启却只收到文字。** 查看总开关、触发概率、提供商以及 TTS 请求日志。关闭开关只影响后续回复，已经开始的合成可能继续运行。

已在 AstrBot 4.29.4 的 Discord 私聊中验证。插件调用内部接口 `SessionServiceManager`。升级 AstrBot 后，建议重复上面的开关测试。反馈问题时请附 AstrBot 版本、平台、命令和脱敏后的错误信息。

## English

Toggle text-to-speech for the current AstrBot conversation. Run `!voice off` for text replies, `!voice on` to allow speech again, and `!voice status` to check the switch. Command confirmations are in Chinese. Replace `!` with your configured prefix.

Place `main.py` and `metadata.yaml` in `data/plugins/astrbot_plugin_cassie_voice/`, reload the plugin and enable it. Configure a working TTS provider in AstrBot. Global TTS settings and trigger probability still apply. Tested in Discord DMs on AstrBot 4.29.4.
