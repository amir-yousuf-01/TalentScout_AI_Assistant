import re
from typing import Dict, Any


def validate_email(email: str) -> bool:
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email)) if email else False


def validate_phone(phone: str) -> bool:
    """Validate phone number format"""
    if not phone:
        return False
    # Remove all non-digit characters
    cleaned = re.sub(r'\D', '', phone)
    return len(cleaned) >= 10


def sanitize_input(text: str) -> str:
    """Basic input sanitization"""
    if not text:
        return ""
    # Remove excessive whitespace and basic HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    text = ' '.join(text.split())
    return text.strip()


def format_candidate_data(candidate_data: Dict[str, Any]) -> Dict[str, Any]:
    """Format candidate data for display"""
    formatted = {}

    for key, value in candidate_data.items():
        if isinstance(value, list):
            formatted[key] = ', '.join(value) if value else 'Not specified'
        elif value is None:
            formatted[key] = 'Not provided'
        else:
            formatted[key] = value

    return formatted