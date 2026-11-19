# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第5章 Jetson本地大模型 · 印刷第131页 (PDF第141页)
# 上下文: 最后，在循环中调用chat 函数进行会话，并输出会话结果。 ／ 其次，因为需要进行多轮会话，所以让程序循环进行会话，直至输入“ exit”终止聊天。

        # 获取模型回应
        response = chat('qwen2:1.5b', messages=messages)

        # 输出模型回应
        model_reply = response['message']['content']
        print("AI:", model_reply)
        # 将模型回应添加到消息列表中
        messages.append({
            'role': 'assistant',
            'content': model_reply,
        })
if __name__ == "__main__":
    start_conversation()
