import ollama
from config.settings import OLLAMA_MODEL, MAX_HISTORY_LENGTH


def get_ollama_response(messages: list) -> str:
    """
    Get response from Ollama model
    """
    try:
        response = ollama.chat(model=OLLAMA_MODEL, messages=messages)
        return response['message']['content']
    except Exception as e:
        return f"I apologize, but I'm experiencing technical difficulties. Please try again. Error: {str(e)}"


def check_ollama_health() -> bool:
    """
    Check if Ollama is running and accessible
    """
    try:
        models = ollama.list()
        return True
    except Exception:
        return False


def get_available_models() -> list:
    """
    Get list of available Ollama models
    """
    try:
        models = ollama.list()
        return [model['name'] for model in models['models']]
    except Exception:
        return []


def prepare_conversation_history(messages: list, system_prompt: str) -> list:
    """
    Prepare conversation history for Ollama with system prompt
    """
    # Start with system prompt
    formatted_messages = [{"role": "system", "content": system_prompt}]

    # Add recent conversation history (limit to avoid context overflow)
    recent_messages = messages[-MAX_HISTORY_LENGTH:] if len(messages) > MAX_HISTORY_LENGTH else messages

    for msg in recent_messages:
        formatted_messages.append({
            "role": msg["role"],
            "content": msg["content"]
        })

    return formatted_messages