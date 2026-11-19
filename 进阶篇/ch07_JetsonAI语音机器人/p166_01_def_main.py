# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第166页 (PDF第176页)
# 上下文: 最后，通过异步方式调用上述音频合成实现函数。 ／ 了磁盘I/O 操作带来的时间开销，还使整个音频处理流程更加流畅，显著提升了整体效率。

async def main():
    text = "天黑了，快开灯！"
    # 使用不同的语音模型
    voices = [
        "zh-CN-XiaoxiaoNeural",         # 女性，温暖风格
        "zh-CN-XiaoyiNeural",           # 女性，活泼风格
        "zh-CN-YunjianNeural",          # 男性，激情风格
        "zh-CN-YunxiNeural",            # 男性，阳光风格
        "zh-CN-YunxiaNeural",           # 男性，可爱风格
        "zh-CN-YunyangNeural",          # 男性，新闻播音风格
        "zh-CN-liaoning-XiaobeiNeural", # 辽宁方言，女性
        "zh-CN-shaanxi-XiaoniNeural",   # 陕西方言，女性
    ]

    for voice in voices:
        print(f"正在使用语音模型: {voice}")
        await text_to_speech(text, voice)

if __name__ == "__main__":
    # 直接运行
    asyncio.run(main())
