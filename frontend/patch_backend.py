import re

with open("/home/gurkirat/Projects/DELHI_28/backend/main.py", "r") as f:
    text = f.read()

# Modify /chat endpoint for multilingual support
chat_start = """async def chat_endpoint(request: Request):
    data = await request.json()
    messages = data.get("messages", [])"""

chat_multilingual = """async def chat_endpoint(request: Request):
    data = await request.json()
    messages = data.get("messages", [])
    language = data.get("language", "English")"""

sys_prompt_old = '''    system_prompt = {
        "role": "system",
        "content": "You are a city governance assistant for Chandigarh helping a user file a complaint. "
                   "You MUST ALWAYS respond with a raw JSON object containing exactly these keys: "'''

sys_prompt_new = '''    system_prompt = {
        "role": "system",
        "content": f"You are a city governance assistant for Chandigarh helping a user file a complaint. "
                   f"The user prefers to speak in {language}. You must reply back in {language} for conversational fields, but keep standard JSON keys in English. "
                   "You MUST ALWAYS respond with a raw JSON object containing exactly these keys: "'''

text = text.replace(chat_start, chat_multilingual)
text = text.replace(sys_prompt_old, sys_prompt_new)

# Add /vision endpoint
vision_endpoint = """
@app.post("/vision")
async def vision_endpoint(request: Request):
    data = await request.json()
    image = data.get("image")
    if not image:
        return {}

    prompt = {
        "role": "user",
        "content": [
            {"text": "Analyze this civic issue image. Respond ONLY with a raw JSON object containing these keys: `title` (short title of the issue), `type` (suggested category based on image, e.g. Roads, Sanitation, etc), and `description` (short summary of what is seen)."}
        ]
    }
    
    try:
        header, b64_data = image.split(',', 1)
        mime_type = header.split(':')[1].split(';')[0]
        img_format = mime_type.split('/')[1]
        if img_format == 'jpg':
            img_format = 'jpeg'
        import base64
        img_bytes = base64.b64decode(b64_data)
        prompt["content"].append({
            "image": {
                "format": img_format,
                "source": {"bytes": img_bytes}
            }
        })
    except Exception as e:
        print("Vision attachment error:", e)
        return {}

    messages = [prompt]
    model_id = "us.meta.llama3-2-11b-instruct-v1:0"

    try:
        response = get_llm().bedrock.invoke_model(
            modelId=model_id,
            body=json.dumps({
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": 1024,
                "temperature": 0.5,
                "messages": messages
            })
        )
        body = json.loads(response.get("body").read().decode("utf-8"))
        ans = body.get("content", [{"text": ""}])[0]["text"]
        return PlainTextResponse(ans)
    except Exception as e:
        import traceback
        traceback.print_exc()
        try:
            # Fallback to Mistral logic or similar if lamma fails on vision format
            pass
        except:
            pass
        return PlainTextResponse("{}")
"""

if "@app.post(\"/vision\")" not in text:
    text = text + vision_endpoint

with open("/home/gurkirat/Projects/DELHI_28/backend/main.py", "w") as f:
    f.write(text)
