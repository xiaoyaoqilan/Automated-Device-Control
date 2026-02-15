import sys
import os

# 直接运行，不需要路径设置

from phone_agent import PhoneAgent
from phone_agent.model import ModelConfig
from phone_agent.agent import AgentConfig

model_config = ModelConfig(
    base_url='https://open.bigmodel.cn/api/paas/v4/',
    model_name='autoglm-phone',
    api_key='79783c8050264b1ead88429ac81c78dc.9IefF6Jjs4NSxvmk'
)

agent_config = AgentConfig(
    max_steps=10,
    device_id='127.0.0.1:5557',
    verbose=True
)

agent = PhoneAgent(model_config, agent_config)
result = agent.run('打开浏览器搜索天气')
print('执行结果:', result)
