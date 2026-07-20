from google import genai
from app.core import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

for model in client.models.list():
    print(model.name)