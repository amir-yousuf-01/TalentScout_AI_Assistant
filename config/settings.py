import os

# App settings
APP_NAME = "TalentScout AI Assistant"
VERSION = "1.0.0"

# Ollama settings - hardcoded (no .env file needed)
OLLAMA_HOST = "http://localhost:11434"
OLLAMA_MODEL = "gemma:2b-instruct"

# Conversation settings
MAX_HISTORY_LENGTH = 10
SUPPORTED_TECH_STACKS = ["python", "javascript", "java", "react", "django", "flask", "node.js", "mongodb", "sql", "aws"]

# Information to collect
REQUIRED_FIELDS = [
    "full_name", "email", "phone", "years_experience",
    "desired_position", "current_location", "tech_stack"
]