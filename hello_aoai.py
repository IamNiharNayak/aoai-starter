from openai import AzureOpenAI 
from dotenv import load_dotenv
import os
import json
from datetime import timezone,datetime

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
stream=client.chat.completions.create(
    model="chat-mini",
    messages=[
    {"role": "system", "content": "You are a concise Azure solutions architect."},
    {"role": "user", "content": "In 3 bullets, what makes Azure OpenAI different from calling OpenAI directly?"},
    ],
    stream=True,
    stream_options={"include_usage":True},
    temperature=0.3,
    max_tokens=200
)

for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content,end="",flush=True)
    if chunk.usage:
        usage=chunk.usage
        #print(usage)

record={
    "timestamp":datetime.now(timezone.utc).isoformat(),
    "deployment":"chat-mini",
    "prompt_token":usage.prompt_tokens,
    "completion_token":usage.completion_tokens,
    "total_token":usage.total_tokens,
    "cost_USD":round(
        (usage.prompt_tokens/1e6)*0.46
        + (usage.completion_tokens/1e6)*1.60,
        6,
    ),
}

with open("usages.json1","a") as f:
    f.write(json.dumps(record)+"\n")

