import os
from dotenv import load_dotenv
from mistralai.client import Mistral

# 1. Load the variables from your .env file
load_dotenv()  # This will load the environment variables from the .env file

# 2. Create the Mistral client using your key from the environment
client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))

# 3. Ask the question
response = client.chat.complete(
    model="mistral-small-latest",
    messages=[
        {"role": "user", "content": "In one sentence, what does a Control-M S0C7 abend mean?"},
    ],
)

# 4. Print only the answer text
print(response.choices[0].message.content)