# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第164页 (PDF第174页)
# 上下文: 放，参考命令如下。 ／ Edge TTS 默认将文本转为MP3 格式的音频文件，可以使用FFmpeg 直接转换格式并播

# 音频合成并播放
edge-tts --voice zh-CN-YunyangNeural --text "你好，Jetson！" --write-media - | \
    ffmpeg -hide_banner -loglevel error -i pipe:0 -f wav - | aplay -
