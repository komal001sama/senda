# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# Use DeepSeek API
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_MODEL = "deepseek-chat"  # or "deepseek-coder" if doing code-heavy analysis

# # Other APIs (unchanged)
# TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
# FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")
# SEC_API_KEY = os.getenv("SEC_API_KEY")
# LLAMA_CLOUD_API_KEY = os.getenv("LLAMA_CLOUD_API_KEY")

# Paths
VECTORSTORE_PATH = "./data/vectorstore"
DOCUMENTS_PATH = "./data/documents"
REPORTS_PATH = "./outputs/reports"