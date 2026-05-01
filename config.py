import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4-turbo-preview")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", 4096))
    TEMPERATURE = float(os.getenv("TEMPERATURE", 0.7))
    PLATFORMS = ["wechat", "weibo", "xiaohongshu", "douyin", "zhihu", "twitter"]
    CONTENT_STYLES = ["professional", "casual", "humorous", "emotional", "technical", "storytelling"]

config = Config()