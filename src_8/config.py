import os

from dotenv import load_dotenv

load_dotenv()

VKUSVILL_MCP_URL = os.getenv("VKUSVILL_MCP_URL")
DATA_DIR = os.getenv("DATA_DIR")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_API_URL = os.getenv("OPENAI_API_URL")
MODEL = os.getenv("MODEL")
