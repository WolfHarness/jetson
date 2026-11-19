# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第170页 (PDF第180页)
# 上下文: 最后，通过以下方式模拟音频录制与播放。

if __name__ == "__main__":
    recorder_player = AdaptiveAudioTool()
    # 调用record方法进行录音，获取录制的音频数据和采样率
    recorded_audio, sample_rate = recorder_player.record()
    if recorded_audio is not None:
        # 若录音成功，调用play方法播放录制的音频，并传入采样率
        recorder_player.play(recorded_audio, sample_rate)
    else:
        print("录音失败，无法播放音频。")
