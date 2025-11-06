import os
from openai import OpenAI

api_key = open('/home/mathsu/PycharmProjects/SelfHealingPipeline/configs/api_key.txt').read()
# print(api_key)

client = OpenAI(api_key=api_key)

response = client.responses.create(
    model="gpt-5",
    input="Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)