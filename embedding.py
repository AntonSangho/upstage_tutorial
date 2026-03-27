# pip install openai
 
from openai import OpenAI # openai==1.52.2
 
client = OpenAI(
    api_key="up_umcnF4X9TTC3KzXdUPNJuQobr8UaL",
    base_url="https://api.upstage.ai/v1"
)
 
response = client.embeddings.create(
    input="Solar embeddings are awesome",
    model="embedding-query"
)
 
print(response.data[0].embedding)