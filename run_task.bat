@echo off
cd /d "c:\Users\???\Downloads\xiaozhi-AutoGLM-mcp-main\xiaozhi-autoglm-mcp-main"

:: ??????
set PHONE_AGENT_DEVICE_ID=127.0.0.1:5557
set PHONE_AGENT_BASE_URL=https://open.bigmodel.cn/api/paas/v4/
set PHONE_AGENT_MODEL=autoglm-phone
set PHONE_AGENT_API_KEY=79783c8050264b1ead88429ac81c78dc.9IefF6Jjs4NSxvmk

:: ????
python main.py %1
