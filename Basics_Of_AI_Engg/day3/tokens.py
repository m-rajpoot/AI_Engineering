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
prompt1= "Hi"
prompt2 = "explain time travel in brief"
prompt3 = "write 1000 word essay on AI"

prompts = [prompt1, prompt2, prompt3]
for prompt in prompts:
    message = {
    "role": role,
    "content" : prompt ,
    }
    messages = [ message]
    response = client.chat.completions.create(model=model , messages = messages , max_tokens = 100)  # max_tokens is the maximum number of tokens that can be generated in the response. It limits the length of the output. If you set max_tokens to a lower value, the response will be shorter, and if you set it to a higher value, the response can be longer. The default value is usually set by the API, but you can specify it according to your needs.

    usages = response.usage
    print(f"Prompt: {prompt} --> your tokens: {usages.prompt_tokens}, completion tokens: {usages.completion_tokens}, total tokens: {usages.total_tokens}, Finish Reason: {response.choices[0].finish_reason}")

# finish reason tells why response stop like length limit reached, stop sequence encountered, or the model completed its response.

# message = {
#     "role": role,
#     "content" : prompt ,
# }



# messages = [ message]

# response = client.chat.completions.create(model=model , messages = messages, temperature = 2)
# print(response)

# print("---------------------------------------------------------------------------------------------------------------------------------------")

# answer = response.choices[0].message.content
# print(answer)



'''
temperature is defalut : 0 ,, safe
temperature range is (0,2) higher temperature means more creative and risky answers
'''
