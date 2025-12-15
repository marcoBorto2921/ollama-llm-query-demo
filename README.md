# Ollama LLM Query Demo

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-black)
![License](https://img.shields.io/badge/license-MIT-green)

## Description

This repository provides a **minimal and self-contained example** demonstrating how to query a **Large Language Model (LLM)** locally using **Ollama** and Python.

The main objective of this project is to show, in the simplest possible way, how to:

* interact with Ollama's REST API
* send a textual prompt to a local LLM
* retrieve and display the generated response

The project is intentionally designed to be **lightweight, readable, and beginner-friendly**, making it suitable as a first introduction to local LLM inference.

---

## Project Structure

The repository is organized as follows:

* `query_llm.py` : Minimal Python script that sends a prompt to a local LLM using Ollama's `/api/generate` endpoint.
* `requirements.txt` : Python dependencies required to run the script.
* `README.md` : Main documentation describing the project and its usage.

```text
ollama-llm-query-demo/
├── query_llm.py
├── requirements.txt
└── README.md
```

---

## Requirements

To run this project, you need:

* Python 3.9 or newer
* Ollama installed and running on your machine
* At least one local LLM pulled via Ollama (e.g. `gemma3`, `qwen`, `llama3`)

---

## Installation

Clone the repository and install the required Python dependency:

```bash
pip install -r requirements.txt
```

---

## How to Run / Usage

1. **Start Ollama**
   Ensure that the Ollama server is running locally. By default, Ollama exposes a REST API at:

   ```text
   http://localhost:11434
   ```

2. **Run the script**
   Execute the Python script:

   ```bash
   python query_llm.py
   ```

3. **View the response**
   The script sends a prompt to the selected model and prints the generated output directly to the console.

---

## Prompt Example

The example prompt included in the script performs a **simple binary satire classification task**:

```text
Explain if the phrase in the following text paragraph is satirical or not.
Answer with just 'yes' or 'no'.

<Text>
In a groundbreaking move to boost productivity, the company announced that employees will now be required to answer emails during their sleep, ensuring maximum efficiency and work-life imbalance.
</Text>
```

The prompt and the model name can be freely modified to test different behaviors or tasks.

---

## Ollama API Details

This project uses Ollama's official REST API:

* **Endpoint**: `/api/generate`
* **Method**: `POST`
* **Mode**: non-streaming response

The request payload includes:

* the model name
* the input prompt
* a flag to disable streaming for simplicity

This setup represents the most basic and transparent way to interact with a local LLM via Ollama.

---

## Intended Audience

This repository is intended for:

* Students approaching local LLMs for the first time
* Developers looking for a minimal Ollama example
* Researchers who want a clean baseline before building more complex pipelines

---

## Author & Contact

**Marco Bortolotti**
MSc in Artificial Intelligence, Data Science and Big Data
University of Ferrara

For questions or suggestions related to this example, feel free to get in touch.

---

## License

This project is released under the MIT License.
# ollama-llm-query-demo
Minimal example showing how to query a local Large Language Model using Ollama.
