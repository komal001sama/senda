conn = None
import mysql.connector
import pandas as pd
import requests
import json
import re

DEEPSEEK_API_KEY = "sk-7b808cb5ba0d4178a51da64132cd6eb7"
DEEPSEEK_API_URL = "https://api.deepseek.com/v1/chat/completions"


def ask_llm(prompt):
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "top_p": 0.7,
    }
    response = requests.post(DEEPSEEK_API_URL, headers=headers, json=data)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def classify_sector(message):

    prompt = f"""
    You are a sector specifier for IT , Pharma nd Other .
        Strickly Follow all Instructions.
            if query is belong to IT then response with  'IT' keyword only.
            if query is belong to Pharma then response with 'Pharma' keyword only.
            if query is not belong to IT and Pharma then response with 'Other' keyword only .
            Do not give extra information or explanation .

            This is user query:
            \"\"\"{message}\"\"\"

            Example:
            'query': "Compare the financial health of major IT services companies"\n'

            response will be :
                'IT'

            """
    response = ask_llm(prompt)

    if 'IT' in response:
        return "IT"
    elif 'Pharma' in response:
        return "Pharma"
    else:
        return "Other"


