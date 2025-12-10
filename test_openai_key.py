import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  # loads OPENAI_API_KEY from .env

client = OpenAI()

try:
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or your model from .env, e.g. gpt-4-turbo-preview
        messages=[
            {"role": "user", "content": "Hello! Just testing my API key."}
        ]
    )

    # Correct way to access content with the new OpenAI client
    content = response.choices[0].message.content

    print("✅ OpenAI API key is working!")
    print("Response:", content)

except Exception as e:
    print("❌ OpenAI API key test failed")
    print(e)
