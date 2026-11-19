# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第5章 Jetson本地大模型 · 印刷第130页 (PDF第140页)
# 上下文: 一次性问答实现方式，可以参考如下代码完成交互。 ／ 1. 一次性问答模式

# Ollama一次性问答
from ollama import generate

response = generate('qwen2:1.5b', '为什么天空是蓝色的？')
print(response['response'])
