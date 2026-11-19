# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第165页 (PDF第175页)
# 上下文: 可以通过如下命令对音频进行转码。 ／ 能等领域。如果Jetson 没有安装FFmpeg，可以通过如下命令安装。

# 指定采样率转码（推荐48000Hz）
ffmpeg -i input.mp3 -ar 48000 output.wav

# 强制单声道输出
ffmpeg -i input.mp3 -ac 1 output.wav

# 指定采样位数（32bit高精度）
ffmpeg -i input.mp3 -acodec pcm_f32le output.wav

# 自定义编码格式（ADPCM编码）
ffmpeg -i input.mp3 -acodec adpcm_ms output.wav
