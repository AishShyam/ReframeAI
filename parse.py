import json

def parse_llm_response(content):

    content = content.strip()

    if "```json" in content:
        content = content.replace("```json", "")
        content = content.replace("```", "")

    return json.loads(content)