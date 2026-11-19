# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第5章 Jetson本地大模型 · 印刷第129页 (PDF第139页)
# 上下文: 现在，使用如下命令访问Ollama 的HTTP API 服务。 ／ 装过滤工具。

curl -X POST http://localhost:11434/api/generate \
    -H "Content-Type: application/json"      \
    -d '{
        "model": "qwen2:1.5b",
        "prompt": "为什么宇宙是无限的?",
        "stream": false
    }' | jq -r '.response'
