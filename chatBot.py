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

#Make an initial list of messages
messages = []

while True:
    #Get user input
    user_input = input("> ")
    print(">", user_input)
    #add user input to the list of messages
    add_user_message(messages,user_input)
    #call claude with the 'chat' function
    answer = chat(messages)
    #Add generated text to the list of messages
    add_assistant_message(messages,answer)
    #print generated text
    print("----")
    print(answer)
    print("----")