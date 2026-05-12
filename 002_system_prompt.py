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


def chat(messages,system = None):

    params = {
        "model": model,
        "max_tokens": 1000,
        "messages":messages
    }

    if system: #if systems prompt was pass in? 
        params["system"] = system

    message = client.messages.create(
        **params
    )

    return message.content[0].text

messages = [] #list of messages 
system = """
    Act as a python expert and give me the best and very concise code solution
    """
add_user_message(messages,"Write a Python function that checks a string for duplicate characters.")
answer = chat(messages,system=system)
print(answer)
