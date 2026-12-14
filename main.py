from astrbot.api.event import AstrMessageEvent, filter
from astrbot.api.star import Star
from astrbot.core.star.session_llm_manager import SessionServiceManager


class CassieVoice(Star):
    @filter.command("voice")
    async def voice(self, event: AstrMessageEvent, action: str = "status"):
        """切换当前会话的语音回复：voice on、voice off、voice status。"""
        session = event.unified_msg_origin
        action = action.strip().lower()
        if action in ("on", "off"):
            enabled = action == "on"
            await SessionServiceManager.set_tts_status_for_session(session, enabled)
            reply = "本会话语音开关：已开启。" if enabled else "本会话语音开关：已关闭。"
        elif action == "status":
            enabled = await SessionServiceManager.is_tts_enabled_for_session(session)
            reply = "本会话语音开关：已开启。" if enabled else "本会话语音开关：已关闭。"
        else:
            reply = "用法：!voice on、!voice off、!voice status"
        event.stop_event()
        await event.send(event.plain_result(reply))
