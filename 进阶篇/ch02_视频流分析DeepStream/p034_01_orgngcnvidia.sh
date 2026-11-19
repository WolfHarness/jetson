# 出处: 《NVIDIA Jetson AI硬件开发实战：进阶篇》第2章 视频流分析DeepStream · 印刷第034页 (PDF第44页)
# 上下文: Linux 版本下载。以3.48.0 版本为例，可以参考以下命令完成NGC CLI 的安装。 ／ 进入NGC CLI 软件包下载页面（https://org.n

# 安装NGC CLI
# 下载NGC CLI并解压缩
wget --content-disposition https://api.ngc.nvidia.com/v2/resources/nvidia/ngc-apps/ngc_cli/versions/3.48.0/files/ngccli_arm64.zip -O ngccli_arm64.zip && unzip ngccli_arm64.zip

# 赋予NGC CLI执行权限
chmod u+x ngc-cli/ngc

# 将NGC CLI路径写入系统配置文件
echo "export PATH=\"\$PATH:$(pwd)/ngc-cli\"" >> ~/.bash_profile && source ~/.bash_profile
