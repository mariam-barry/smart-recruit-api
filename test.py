import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("AI_MATCHING_SERVICE")

url = "https://generativelanguage.googleapis.com/v1beta/models"

response = requests.get(f"{url}?key={api_key}")
print(response.json())
