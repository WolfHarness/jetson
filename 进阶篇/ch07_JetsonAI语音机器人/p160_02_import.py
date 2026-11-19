# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第160页 (PDF第170页)
# 上下文: 同样，可以使用编码方式调用Whisper，参考代码如下。 ／ （2）编码方式

# Whisper语音识别示例

import whisper
model = whisper.load_model("medium")
result = model.transcribe("audio.mp3", language="zh")
print(result["text"])
