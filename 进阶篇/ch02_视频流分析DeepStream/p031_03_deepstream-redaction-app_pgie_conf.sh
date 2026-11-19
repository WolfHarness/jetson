# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第031页 (PDF第41页)
# 上下文: 这里以视频文件作为输入，尝试遮盖车牌，可执行以下命令。 ／ 插件和经过训练的车牌识别模型，可以自动检测并遮盖视频中的车牌信息。

# 使用视频文件测试车牌遮盖
./deepstream-redaction-app -c configs/pgie_config_fd_lpd.txt -i sample_videos/sample_output.mp4
