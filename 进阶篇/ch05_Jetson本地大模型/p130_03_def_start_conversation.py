# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第5章 Jetson本地大模型 · 印刷第130页 (PDF第140页)
# 上下文: 首先，构建一个消息体，设定AI 机器人的角色为编程助手。 ／ 多轮交互问答模式除了需要引入chat 包外，还需要构建消息体。

def start_conversation():
    # 初始化消息列表，包含系统消息或对话背景
    messages = [
        {
            'role': 'system',
            'content': '你是一个友好的编程助手。',
        },
    ]
print("欢迎与AI开始对话！输入 'exit' 退出对话。")
