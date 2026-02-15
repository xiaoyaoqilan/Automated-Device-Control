FROM python:3.10-slim

# 设置工作目录
WORKDIR /app

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    adb \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 复制项目文件
COPY . .

# 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 下载 ADB Keyboard APK
RUN curl -o ADBKeyboard.apk https://raw.githubusercontent.com/senzhk/ADBKeyBoard/master/ADBKeyboard.apk

# 暴露端口（如果需要）
# EXPOSE 8000

# 设置环境变量
ENV PHONE_AGENT_DEVICE_ID=127.0.0.1:5557
ENV PHONE_AGENT_BASE_URL=https://open.bigmodel.cn/api/paas/v4/
ENV PHONE_AGENT_MODEL=autoglm-phone

# 启动脚本
CMD ["python", "mcp_pipe.py", "mobile_agent_server.py"]
