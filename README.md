# Smart Task Orchestrator (LLM-Assisted)

## Overview
This is a Django REST API that uses an LLM (Groq API) to analyze user queries and route them to appropriate internal services like math, weather, and knowledge.

## Features
- Single endpoint: /execute/
- LLM-based planning (Groq)
- Math service
- Weather service (mock)
- Knowledge service
- Multi-step query handling

## API Usage

### POST /execute/

Request:
```json
{
  "query": "What is 10 * 5 and weather in Kathmandu?"
}