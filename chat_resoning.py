# pip install openai
 
from openai import OpenAI # openai==1.81.0
 
client = OpenAI(
    api_key="up_umcnF4X9TTC3KzXdUPNJuQobr8UaL",
    base_url="https://api.upstage.ai/v1"
)
 
stream = client.chat.completions.create(
    model="solar-pro3",
    messages=[
        {
            "role": "user",
            "content": "서구청에서 맛집추천해주세요"
        }
    ],
    #reasoning_effort="high", 
    reasoning_effort="low", 
    stream=True,
)
 
for chunk in stream:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="")
 
# Use with stream=False
# print(stream.choices[0].message.content)