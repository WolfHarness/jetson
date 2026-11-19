# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第161-162页 (PDF第171页, PDF第172页)
# 上下文: 提升Whisper 语音识别效率的参考代码如下。 ／ 能显著提升多轮对话中的语音识别效率。

# Whisper使用GPU加速
import os
import torch
import whisper

class WhisperTranscriber:
    def __init__(self):
        # 设置语言环境
        os.environ['LANG'] = 'zh_CN.UTF-8'
        # 检查是否有可用的GPU
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        # 加载模型并将其移到GPU上
        self.model = whisper.load_model("small").to(self.device)

    def transcribe_audio_file(self, audio_file_path):
        """解析音频文件并进行语音识别"""
        result = self.model.transcribe(
            audio=audio_file_path,
            fp16=(self.device == "cuda"),  # 启用半精度加速（如果使用GPU）
            language="zh"
        )
        return result["text"]

    def transcribe_audio_stream(self, audio_np):
        """解析音频数据流并进行语音识别"""
        # 将 numpy 数组转换为 PyTorch 张量并移到对应设备
        audio_tensor = torch.from_numpy(audio_np).to(self.device)

        # 进行语音识别
        result = self.model.transcribe(
            audio=audio_tensor,
            fp16=(self.device == "cuda"),  # 启用半精度加速（如果使用GPU）
            language="zh"
        )
        return result["text"]
