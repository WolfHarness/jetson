# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第7章 JetsonAI语音机器人 · 印刷第174-175页 (PDF第184页, PDF第185页)
# 上下文: 3）语音合成并播放。 ／ 2）自然语言处理并给出回应。

def get_ollama_response(self, user_input):
    try:
        self.conversation_history.append({
            'role': 'user',
            'content': user_input,
        })
        response = chat(self.ollama_model, messages=self.conversation_history)
        if 'message' not in response or 'content' not in response['message']:
            raise ValueError("模型回应格式错误")
        model_reply = response['message']['content']
        self.conversation_history.append({
            'role': 'assistant',
            'content': model_reply,
        })
        return model_reply
    except Exception as e:
        print(f"获取Ollama回应时出错: {e}")
        return ""

async def run(self):
    print("欢迎与AI开始语音对话！保持安静直到录音结束，说 '退出' 可终止对话。")
    while True:
        try:
            # 录制音频
            audio_data, sample_rate = self.audio_tool.record(duration=self.record_duration)
            if audio_data is None or sample_rate is None:
                print("录音失败，请重试。")
                continue
            # 语音识别
            text = self.converter.auto_speech_recognition(audio_data, sample_rate)
            if not text:
                print("未识别到语音，请重新录制。")
                continue
            print(f"第 {self.conversation_round} 轮 - 你: {text}")
            if text.lower() == "退出":
                print("结束对话。再见！")
                break

            # 获取Ollama回复
            ollama_response = self.get_ollama_response(text)
            if ollama_response:
                print(f"第{self.conversation_round}轮 - AI: {ollama_response}")
                # 语音合成
                audio_data, samplerate = await self.converter.text_to_speech(ollama_response)
                if audio_data is not None and samplerate is not None:
                    # 播放语音
                    self.audio_tool.play(audio_data, samplerate)
            self.conversation_round += 1
        except Exception as e:
            print(f"发生错误: {e}，请重试。")
