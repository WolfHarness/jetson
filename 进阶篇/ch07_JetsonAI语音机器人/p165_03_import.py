# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第165页 (PDF第175页)
# 上下文: 成并播放音频。 ／ Edge TTS 隐式调用TorchAudio，支持使用GPU 加速。可以参考如下方式完成音频合

# 音频合成示例

import asyncio
import edge_tts
import sounddevice as sd
import soundfile as sf
import io

async def text_to_speech(text, voice="zh-CN-XiaoxiaoNeural"):
    try:
        # 生成语音数据
        communicate = edge_tts.Communicate(text, voice)
        audio_data = b""
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_data += chunk["data"]

        # 直接播放音频
        with sf.SoundFile(io.BytesIO(audio_data)) as audio:
            data = audio.read(dtype='float32')
            sd.play(data, audio.samplerate)
            sd.wait()

    except Exception as e:
        print(f"出现错误: {e}")
