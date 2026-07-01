# SHL AI Assignment

## Project Overview
This project recommends SHL assessments based on job roles and skills.

## Features
- Recommend SHL assessments
- Compare two assessments
- REST API using FastAPI

## Installation

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
uvicorn main:app --reload
```

## Open API Documentation

```
http://127.0.0.1:8000/docs
```

## APIs

### GET /

Returns welcome message.

### GET /health

Checks API status.

### POST /chat

Recommends assessments.

### POST /compare

Compares two assessments.