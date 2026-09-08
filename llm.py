import boto3
import json
from dotenv import load_dotenv
load_dotenv(".env.local")

def chat_with_llm(prompt: str):
    bedrock_runtime = boto3.client(service_name="bedrock-runtime", region_name="ap-south-1")
    payload: str = json.dumps({"messages": [{"role":"user", "content":prompt}]})
    response_obj: dict = bedrock_runtime.invoke_model(body=payload, modelId="openai.gpt-oss-20b-1:0")
    response_body: dict = json.loads(response_obj.get("body").read())
    return response_body

if __name__ == "__main__":
    prompt: str = """Hello, How do you do, please list your best abilities and use cases."""
    output: str = chat_with_llm(prompt=prompt)["choices"][0]["message"]["content"]
    print(output)