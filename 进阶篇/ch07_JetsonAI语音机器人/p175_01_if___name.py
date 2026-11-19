# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第175页 (PDF第185页)
# 上下文: 最后，整体调用，进行5 轮对话直到说“退出”终止聊天。

if __name__ == "__main__":
    bot = VoiceChatBot()
    asyncio.run(bot.run())
