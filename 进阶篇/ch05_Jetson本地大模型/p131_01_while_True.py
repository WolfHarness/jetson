# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第5章 Jetson本地大模型 · 印刷第131页 (PDF第141页)
# 上下文: 其次，因为需要进行多轮会话，所以让程序循环进行会话，直至输入“ exit”终止聊天。

while True:
    # 获取用户输入
    user_input = input("你: ")
    # 检查是否退出
    if user_input.lower() == 'exit':
        print("结束对话。再见！")
        break
    # 将用户输入添加到消息列表中
    messages.append({
        'role': 'user',
        'content': user_input,
})
