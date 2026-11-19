# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第174页 (PDF第184页)
# 上下文: 预先定义一个类，用于初始化聊天机器人的模型。 ／ 现语音聊天功能。

from ollama import chat
import asyncio

class VoiceChatBot:
    def __init__(self, ollama_model="qwen2.5:1.5b", record_duration=5):
        self.audio_tool = AdaptiveAudioTool()
        self.converter = AudioTextConverter()
        self.ollama_model = ollama_model
        self.record_duration = record_duration
        self.conversation_history = [
            {
                'role': 'system',
                'content': '你是一个基于Jetson嵌入式设备构建的AI助理机器人。',
            },
        ]
        self.conversation_round = 1
