import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

try:
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    result = llm.invoke("Say hi if the LangChain + OpenAI integration works.")
    print("✅ LangChain + OpenAI working!")
    print("Response:", result.content)

except Exception as e:
    print("❌ LangChain test failed")
    print(e)
