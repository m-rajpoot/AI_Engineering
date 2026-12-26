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

# structure it using pydantic, means in which format you want the output, like json or list etc 
from pydantic import BaseModel
class Ticket(BaseModel):
    name: str
    address: str
    email: str
    contact_number: str
    issue: str
    
schema = Ticket.model_json_schema()  # this will give you the schema of the Ticket class in json format

response_format={
    "type" : "json_object",
}

system_propmt = f"""
Extract the personal information from the ticket strictly based on this schemaand give me json output. {schema}"""

message_system = {
    "role": "system",
    "content": system_propmt
}
text = "Hello, My name is Mohit Kumar Singh, my father's name is Baijnath Singh, I have a laptop which is not working proprly, My address is Siwan, Bihar, my email is mohitt@gmail.com, my contact number is 9999993993."
prompt= f"""
this is customer complain ticket. Please extract the personal information form it. {text}
"""

message = {
    "role": role,
    "content" : prompt ,
}

messages = [message_system, message]

response = client.chat.completions.create(model=model , messages = messages, response_format = response_format)
#print(response)

print("-------------------------------------------")

answer = response.choices[0].message.content
print(answer)

print("\n")
## how to read and parse the json output from the answer

import json
raw_json = answer
data_file=json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.address)
print(ticket.email)
print(ticket.issue)
