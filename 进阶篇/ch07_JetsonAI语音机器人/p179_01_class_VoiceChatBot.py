# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第179页 (PDF第189页)
# 上下文: Ollama 本地大模型回复的函数，增加几行代码用于意图识别。

#意图识别代码片段
class VoiceChatBot:

        #此处省略部分代码

    def _get_ollama_response(self, user_input):
        try:
            self.conversation_history.append({'role': 'user', 'content': user_input})
            response = ollama.chat(self.ollama_model, messages=self.conversation_history)
            model_reply = response['message']['content']

            # 意图识别
            model_reply = self._handle_light_intent(user_input, model_reply)

            self.conversation_history.append({'role': 'assistant', 'content': model_reply})

            return model_reply
        except Exception as e:
            print(f"对话失败: {e}")
            return ""
