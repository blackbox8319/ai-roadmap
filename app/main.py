import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()
client = OpenAI(
     base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def main():

    response = client.chat.completions.create(
        model="google/gemini-2.5-flash",
        messages=[
            {
                "role": "user",
                "content": "What is RAG? Explain it in 2 sentences."
            }
        ],
        max_tokens=150
    )
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()