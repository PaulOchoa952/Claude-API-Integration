#Install dependencies
pip install anthropic python-dotenv

#load env variables
from dotenv import load_dotenv
load_dotenv()

#create an API client
from anthropic import Anthropic
