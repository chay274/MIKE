# MIKE – Personal AI Assistant

MIKE is an experimental personal AI assistant built with Python.

It explores cloud-based AI using Google's Gemini API and local AI inference using MLX-LM and Qwen models on Apple Silicon.

## Features

- Gemini API integration
- Local language model inference
- SQLite-based memory module
- Environment-based API configuration
- Python-based architecture

## Project Structure

    MIKE/
    ├── main.py
    ├── local_brain.py
    ├── memory/
    │   └── memory.py
    ├── .env.example
    ├── .gitignore
    ├── requirements.txt
    ├── LICENSE
    └── README.md

## Requirements

- Python 3.11+
- Google Gemini API key for cloud mode
- Apple Silicon Mac for local MLX inference

## Installation

Clone the repository:

    git clone https://github.com/YOUR_USERNAME/MIKE.git
    cd MIKE

Create a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

## Gemini API Setup

Create your environment file:

    cp .env.example .env

Add your Gemini API key to .env.

Run:

    python main.py

## Local AI Mode

Run:

    python local_brain.py

The Qwen model may download automatically on first use.

## Memory

MIKE includes a SQLite memory module. Personal database files are excluded from the public repository.

## Development Status

MIKE is an experimental project under active development.

Contributions, suggestions and issue reports are welcome.

## License

MIT License.
