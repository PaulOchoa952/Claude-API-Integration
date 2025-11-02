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


def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
    )
    return message.content[0].text

#make a starting list of messages
messages = []

#Add in the initial user questions of "Define quantum computing in one sentence"
add_user_message(messages,"Define quantum computing in one sentence")

#Pass the list of messages into 'chat' to get an answer
answer = chat(messages)

#Take the answer and add it as an assistant message into our list
add_assistant_message(messages,answer)

#add in the user's follow-up question
add_user_message(messages,"Write another sentence")

#Call chat 
answer = chat(messages)
print(answer)