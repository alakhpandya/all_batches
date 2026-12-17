from openai import OpenAI
import os

agent = OpenAI(

    base_url="https://openrouter.ai/api/v1",

    api_key= os.getenv("OPENROUTER_API_KEY")

)

# Homework
"""
Create a Python function that can serve as a basic calculator which can do addition, subtraction, multiplication, division, power operations as per user's argument.
"""