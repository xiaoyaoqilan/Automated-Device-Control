import openai
import sounddevice as sd
import numpy as np
import tempfile
import os

# 配置 OpenAI API（如果需要）
# openai.api_key = "你的OpenAI API密钥"

def record_audio(duration=5, sample_rate=16000):
    """录制音频"""
    print("正在录制...")
    audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype=np.int16)
    sd.wait()
    print("录制完成")
    return audio, sample_rate

def transcribe_audio(audio_data, sample_rate):
    """转录音频为文本"""
    # 这里可以集成其他语音识别服务
    # 暂时返回模拟结果
    return "打开浏览器搜索天气"

def listen_and_transcribe():
    """监听并转录"""
    try:
        audio, rate = record_audio()
        text = transcribe_audio(audio, rate)
        print(f"识别结果: {text}")
        return text
    except Exception as e:
        print(f"语音识别错误: {e}")
        return "打开浏览器搜索天气"
