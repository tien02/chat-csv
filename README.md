# AI Chatbot with csv files

The system is designed to function as a simple chatbot, enabling users to inquire about CSV files. Given the question, the LLM (self-hosted with Ollama) will align it with the file metadata to create the Python code to execute the query; the result later will be used to synthesize the final response.

<p align="center">
  <img src="assets/chatcsv-demo.png" alt="Demo" width="500"/>
</p>

# Getting started

```
.
├── app
│   ├── config
│   │   └── app.py
│   ├── main.py
│   ├── schema
│   │   └── main.py
│   └── src
│       ├── chatbot.py
│       ├── __init__.py
│       ├── query_engine.py
│       └── utils.py
├── container
│   ├── docker-compose.yaml
│   ├── grafana.yaml
│   ├── loki.yaml
│   ├── promptail.yaml
│   ├── .env
│   ├── .env-example
│   └── run_ollama.sh
├── data
│   └── shipments.csv
├── Dockerfile
├── gradio_app.py
├── README.md
├── requirements.txt
├── scripts
│   └── run.sh
└── test
    └── test_api.py
```

## Prerequisites

- Docker
- NVIDIA Container Toolkit
- GPU with **≥ 12 GB VRAM** (for local LLM hosting)

## Installation

```bash
git clone https://github.com/tien02/chat-csv.git
cp container/.env-example container/.env
```

## Run with Docker

```bash
bash scripts/run.sh
```

# Usage

Test the API with

```bash
python test/test_api.py
```

Or run a simple Gradio app

```
# Install gradio
pip install --upgrade gradio

# Start the gradio server
python gradio_app.py  
```
