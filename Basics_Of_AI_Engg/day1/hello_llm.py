import os
#from pickle import load
from dotenv import load_dotenv
from pathlib import Path
from groq import Groq   # what is that groq and Groq actually


load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("where the fck is API Key")

client = Groq(api_key = my_api_key)


model = "openai/gpt-oss-20b"
role = "user"
prompt= "Who is Ranbir Kapoor"
message = {
    "role": role,
    "content" : prompt ,
}

messages = [message]

response = client.chat.completions.create(model=model , messages = messages)
print(response)

print("-------------------------------------------")

answer = response.choices[0].message.content
print(answer)



'''
DOUBT
uv meaning
like uv init day1 , uv add groq python-dotenv


to run the filem
cd week1
uv init day4
uv add groq python-dotenv
uv venv
uv venv --python 3.11 
.\.venv\Scripts\activate.ps1
python file_name.py
'''
