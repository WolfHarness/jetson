# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第5章 Jetson本地大模型 · 印刷第125页 (PDF第135页)
# 上下文: 务地址绑定，具体命令如下所示。 ／ 使用Open WebUI 作为Ollama 的用户交互界面，需要通过参数方式将后端Ollama 服

sudo docker run \
    --network=host \
    -v open-webui:/app/backend/data \
    -e OLLAMA_BASE_URL=http://127.0.0.1:11434 \
    --name open-webui \
    --restart always \
    ghcr.io/open-webui/open-webui:main
