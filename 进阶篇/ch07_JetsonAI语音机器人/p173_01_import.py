# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第173页 (PDF第183页)
# 上下文: 因为音频合成函数需要异步调用，所以在使用时需要预先定义异步调用函数。

# 测试代码
import asyncio

from adaptive_audio_tool import AdaptiveAudioTool  # 自定义音频采集/播放工具

async def main():
    """主业务流程：录音->识别->合成->播放"""
    # 初始化工具
    tool = AdaptiveAudioTool()          # 音频采集播放工具
    transcriber = AudioTextConverter()  # 核心转换器

    # 录音阶段
    print("开始5秒录音...")
    audio_data, sr = tool.record(duration=5)

    # 播放原始录音
    if audio_data is not None:
        print("播放录音...")
        tool.play(audio_data, sr)

    # 语音识别阶段
    if audio_data is not None:
        print("识别中...")
        text_result = transcriber.auto_speech_recognition(audio_data, sr)
        print("识别结果:", text_result)

        # 语音合成阶段
        if text_result:
            print("合成语音中...")
            audio_data, sr = await transcriber.text_to_speech(text_result)

            # 播放合成语音
            if audio_data is not None:
                print("播放合成语音...")
                tool.play(audio_data, sr)

if __name__ == "__main__":
    print("系统启动...")
    asyncio.run(main())  # 运行异步主函数
