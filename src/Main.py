import requests
import json

# Ollama configuration
OLLAMA_URL = "Insert the API Ollama gives you"
MODEL_NAME = "gemma3:27b"  # change with any model you have pulled

# Prompt example
prompt = (
    "Explain if the phrase in the following text paragraph is satirical or not. "
    "Answer with just 'yes' or 'no'.\n\n"
    "<Text>\n"
    "In a groundbreaking move to boost productivity, the company announced that "
    "employees will now be required to answer emails during their sleep, "
    "ensuring maximum efficiency and work-life imbalance.\n"
    "</Text>"
)

# Request payload
payload = {
    "model": MODEL_NAME,
    "prompt": prompt,
    "stream": False
}

# Send request
response = requests.post(OLLAMA_URL, json=payload)

# Handle response
if response.status_code == 200:
    result = response.json()
    print("Model response:\n")
    print(result["response"])
else:
    print("Error:", response.status_code, response.text)


 