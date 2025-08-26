
from openai import OpenAI
from dotenv import load_dotenv
import sys
import os
load_dotenv()

def openrouter_ai(prompt_msg):
    api_key = os.getenv("OPENROUTER_API_KEY")
    
    headers = {
    "HTTP-Referer": "http://localhost:3000",           # optional, but recommended
    "X-Title": "My AI App"
}

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key 
    )

    completion = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[{"role": "user", "content": prompt_msg}],
        extra_headers=headers
    )


    return completion.choices[0].message.content

if __name__ == "__main__":
    print("\nLength of arguments (Parameter_Count+1): ", len(sys.argv))
    arg=sys.argv[1:]
    arg.sort()
    prompt_msg = arg[0]
    openrouter_ai(prompt_msg)

    
    

    
