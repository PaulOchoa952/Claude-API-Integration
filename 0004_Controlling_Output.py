#Load env variables
from dotenv import load_dotenv

load_dotenv()

#Create an API client
from anthropic import Anthropic

client=Anthropic()
model="claude-sonnet-4-0"

#helper functions
def add_user_message(messages,text):
    user_message = {"role":"user","content":text}
    messages.append(user_message)

def add_assistant_message(messages,text):
    assistant_message = {"role":"assistant","content":text}
    messages.append(assistant_message)
 
    
def chat(messages,system = None,temperature =1.0 ,stop_sequences = []):

    params = {
        "model": model,
        "max_tokens": 1000,
        "messages":messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences
    }

    if system: #if systems prompt was pass in? 
        params["system"] = system

    message = client.messages.create(
        **params
    )

    return message.content[0].text

messages = [] #list of messages 
prompt = """
Generate three different AWS CLI commands. Each should be very short.
"""

#generate json rule -> EventBridge Rule Generator ```json
add_user_message(messages,prompt)
add_assistant_message(messages,"Here are all three commands in a single block without any comments:\n ```bash" )
answer = chat(messages,stop_sequences=["```"])

print(answer)
