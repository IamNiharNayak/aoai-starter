# 1. imports: AzureOpenAI from openai, load_dotenv from dotenv, os
# 2. load_dotenv()  — pulls your .env into the environment
# 3. read three vars with os.getenv:
#      AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, AZURE_OPENAI_API_VERSION
#      (default the version to "2024-10-21" if not set)
# 4. client = AzureOpenAI(azure_endpoint=..., api_key=..., api_version=...)
# 5. resp = client.chat.completions.create(
#        model="chat-mini",
#        messages=[{system...}, {user...}],
#        temperature=0.3, max_tokens=200)
# 6. print(resp.choices[0].message.content)
# 7. print(resp.usage)

from openai import AzureOpenAI 
from dotenv import load_dotenv
import os

load_dotenv()

AZURE_OPENAI_ENDPOINT=os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY=os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_API_VERSION=os.getenv("AZURE_OPENAI_API_VERSION")

if AZURE_OPENAI_API_VERSION=="":
    AZURE_OPENAI_API_VERSION="2024-10-21"


client = AzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
)
resp=client.chat.completions.create(
    model="chat-mini",
    messages=[
    {"role": "system", "content": "You are a concise Azure solutions architect."},
    {"role": "user", "content": "In 3 bullets, what makes Azure OpenAI different from calling OpenAI directly?"},
    ],
    temperature=0.3,
    max_tokens=200
)

print(resp.choices[0].message.content)
print(resp.usage)