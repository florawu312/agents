import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
print(os.getenv("OPENAI_API_KEY"))
print(os.getenv("HF_TOKEN"))
