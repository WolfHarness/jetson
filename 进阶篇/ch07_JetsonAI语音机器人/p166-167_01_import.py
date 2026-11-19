# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第166-167页 (PDF第176页, PDF第177页)
# 上下文: 设备ID 与采样率。 ／ 首先，导入依赖包并构建一个音频处理工具类，预先设置好音频采集设备、音频播放

# 音频处理工具类
import sounddevice as sd
import soundfile as sf
import numpy as np
from scipy import signal
