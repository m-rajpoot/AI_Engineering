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
# prompt= "I love you baby"
prompt= "suggest me a name for my food company"

message_system = {
    "role": "system",
    #"content" : "you are my loving girlfriend "
    #"content" : "you are my strict office colleague who is also manager"
    "content" : "you are a brand manager who suggests names for my food company, name should be one to two words, suggest 5 names"
}

message = {
    "role": role,
    "content" : prompt ,
}



messages = [message_system, message]

response = client.chat.completions.create(model=model , messages = messages, temperature = 2)
# print(response)

print("---------------------------------------------------------------------------------------------------------------------------------------")

answer = response.choices[0].message.content
print(answer)



'''
temperature is defalut : 0 ,, safe
temperature range is (0,2) higher temperature means more creative and risky answers
'''
