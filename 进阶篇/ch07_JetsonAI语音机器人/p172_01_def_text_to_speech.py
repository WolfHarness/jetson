# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第172页 (PDF第182页)
# 上下文: 接着，构建异步音频合成函数。

async def text_to_speech(self, text):
    """
    异步执行文本转语音，生成音频数据

    :param text: 要合成的文本内容
    :return: tuple (音频数据numpy数组, 采样率)，失败时返回(None, None)
    """
    try:
        # 创建Edge TTS通信对象
        communicate = edge_tts.Communicate(text, self.voice)

        # 流式接收音频数据
        audio_data = b""
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                audio_data += chunk["data"]     # 拼接音频二进制数据

        # 使用soundfile处理音频数据
        with sf.SoundFile(io.BytesIO(audio_data), 'r') as audio:
            data = audio.read(dtype='float32')  # 读取为32位浮点格式
            samplerate = audio.samplerate       # 获取实际采样率
        return data, samplerate
    except edge_tts.EdgeTTSException as e:
        print(f"Edge TTS语音合成失败: {e}")
        return None, None
    except Exception as e:
        print(f"语音合成失败: {e}")
        return None, None
