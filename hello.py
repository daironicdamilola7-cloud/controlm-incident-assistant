import os
from dotenv import load_dotenv
from mistralai.client import Mistral

# 1. Load the variables from your .env file
load_dotenv()  # This will load the environment variables from the .env file

# 2. Create the Mistral client using your key from the environment
client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))

questions = [
    {"content": "In one sentence, what does a z/OS S0C7 abend mean?"},
    {"content": "In one sentence, what does a z/OS S806 abend mean?"},
    {"content": "In one sentence, what does a z/OS SB37/SD37 abend mean?"}, 
    {"content": "In one sentence, what does a z/OS S322 abend mean?"}, 
    {"content": "In one sentence, what does a z/OS JCL error mean?"},
    {"content": "In one sentence, what happens when an operator cancels a JCL job?"},
    {"content": "In one sentence, what does a z/OS RC=08 return code mean?"},
    {"content": "In one sentence, what JCL code identify a successful job run?"},
]

for q in questions:
    response = client.chat.complete(
        model="mistral-small-latest",
        messages=[
            {"role": "user", "content": q["content"]},
        ]
    )
    print(f"Q: {q['content']}")
    print(f"A: {response.choices[0].message.content}")
