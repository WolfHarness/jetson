# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第171-172页 (PDF第181页, PDF第182页)
# 上下文: 接下来，构建音频识别函数。

def auto_speech_recognition(self, audio_data, sample_rate):
    """
    执行语音识别，将音频数据转换为文本

    :param audio_data: numpy数组格式的原始音频数据，支持单声道/立体声
    :param sample_rate: 音频采样率(Hz)
    :return: 识别结果文本字符串，失败时返回空字符串
    """
    try:
        # 音频预处理（转换为单声道）
        if len(audio_data.shape) > 1:
            audio_data = np.mean(audio_data, axis=1)  # 多声道转单声道

        # 重采样处理（适配Whisper模型要求）
        if sample_rate != 16000:
            # 计算重采样后的数据长度
            new_length = int(len(audio_data) * 16000 / sample_rate)
            # 使用scipy进行高质量重采样
            audio_data = signal.resample(audio_data, new_length)

        # 调用Whisper模型进行转录
        result = self.model.transcribe(
            audio=audio_data,
            fp16=(self.device == "cuda"),  # GPU环境下启用混合精度加速
            language="zh"                  # 强制指定中文识别
        )
        return result["text"]
    except Exception as e:
        print(f"语音识别失败: {e}")
        return ""  # 返回空字符串避免后续处理异常
