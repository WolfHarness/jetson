# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第162页 (PDF第172页)
# 上下文: 最后，调用函数完成语音识别。

if __name__ == "__main__":
    # 创建实例
    transcriber = WhisperTranscriber()

    # 示例1：文件路径识别
    file_result = transcriber.transcribe_audio_file("ttsmaker-file-2025-3-17-22-17-7.mp3")
    print("文件识别结果：", file_result)

    # 示例2：数据流识别（需先获取音频数据）
    # 使用Whisper自带的加载函数模拟数据流输入
    audio_stream = whisper.load_audio("ttsmaker-file-2025-3-17-22-17-7.mp3")
    stream_result = transcriber.transcribe_audio_stream(audio_stream)
    print("\n数据流识别结果：", stream_result)
