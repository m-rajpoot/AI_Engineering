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
model = "openai/gpt-oss-120b"


def llm_ans(prompt):
    message = {
        "role": "user",
        "content": prompt
    }
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages)
    ans=response.choices[0].message.content
    return ans

# answer is not stable and it is not consistent. It is giving different answers for the same prompt.
'''
1. Role
2. Task
3. constraints/Boundary
4. o/p format
5. zero/one shot - examples to expalin LLM how i am expecting the answer.
6. fall back - if LLM is not able to answer then what should it do.
'''

bad_prompt = """
#Role
you are a customer support agent. 
#Task
#Boundary
You will classify the user complaint into one of the following categories:
1. Hardware Issue
2. Software Issue
3. Account Related
4. Other

this is a user complaint : my laptop is not working classify this.

my girlfrienf left me.
#Output Format
your answer should be in one word.
"""

print(llm_ans(bad_prompt))