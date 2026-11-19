# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第171页 (PDF第181页)

"""
音频-文本双向转换工具类
提供语音识别和文本转语音功能，基于Whisper和Edge TTS实现
"""
import edge_tts          # 微软Edge TTS服务接口
import soundfile as sf   # 音频文件处理库
import os
import torch             # PyTorch深度学习框架
import whisper           # OpenAI的语音识别模型
import io
import numpy as np
from scipy import signal # 科学计算信号处理

class AudioTextConverter:
    """音频文本转换核心类，封装语音识别和语音合成功能"""

    def __init__(self, model="small", voice="zh-CN-XiaoxiaoNeural"):
        """
        初始化转换器
        :param model: Whisper模型规格，可选值包括'tiny', 'base', 'small', 'medium', 'large'，默认为'small'
        :param voice: Edge TTS语音名称，指定合成语音的发音人和语言，默认为中文，普通话，女声
        """
        # 设置语言环境（确保中文处理兼容性）
        os.environ['LANG'] = 'zh_CN.UTF-8'

        # 硬件加速配置（自动检测CUDA可用性）
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        try:
            # 加载Whisper语音识别模型
            self.model = whisper.load_model(model).to(self.device)
        except Exception as e:
            print(f"加载Whisper模型失败: {e}")
            raise  # 向上抛出异常，由调用者处理

        # 语音合成配置
        self.voice = voice  # 保存语音合成参数
