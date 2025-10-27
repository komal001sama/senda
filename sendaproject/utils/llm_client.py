
import requests
import json
from typing import List, Dict
from config import DEEPSEEK_API_KEY, DEEPSEEK_MODEL

DEEPSEEK_API_URL = "https://api.deepseek.com/chat/completions"

def call_deepseek(messages: List[Dict], temperature: float = 0.0, max_tokens: int = 4096) -> str:
    """
    Call DeepSeek API with chat messages.
    """
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": DEEPSEEK_MODEL,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens
    }
    
    response = requests.post(DEEPSEEK_API_URL, headers=headers, json=payload)
    
    if response.status_code != 200:
        raise Exception(f"DeepSeek API error: {response.status_code} - {response.text}")
    
    return response.json()["choices"][0]["message"]["content"]