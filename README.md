# Payloads API

A simple FastAPI-based service to handle and echo JSON payloads.

## Features
- **GET /**: Health check and welcome message.
- **POST /payload**: Receive and echo back any JSON payload.

## Quick Start
1. Install dependencies: `pip install fastapi uvicorn`
2. Run the server: `python main.py`
3. Send a POST request to `http://localhost:8000/payload` with a JSON body.
