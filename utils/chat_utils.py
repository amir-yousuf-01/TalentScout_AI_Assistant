import re
from typing import Dict, List


def extract_personal_info(message: str) -> Dict[str, str]:
    """
    Extract personal information from user messages
    """
    info = {}

    # Extract name (basic pattern)
    name_pattern = r'(?:my name is|i am|name is)\s+([A-Za-z]+\s+[A-Za-z]+)'
    name_match = re.search(name_pattern, message.lower())
    if name_match:
        info['name'] = name_match.group(1).title()

    # Extract email
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    email_match = re.search(email_pattern, message)
    if email_match:
        info['email'] = email_match.group(0)

    # Extract phone
    phone_pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}'
    phone_match = re.search(phone_pattern, message)
    if phone_match:
        info['phone'] = phone_match.group(0)

    return info


def detect_tech_stack(message: str) -> List[str]:
    """
    Detect programming languages and technologies mentioned
    """
    tech_keywords = {
        'python', 'javascript', 'java', 'c++', 'c#', 'ruby', 'php', 'go', 'rust',
        'react', 'angular', 'vue', 'django', 'flask', 'spring', 'laravel',
        'node.js', 'express', 'mongodb', 'mysql', 'postgresql', 'sqlite',
        'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins'
    }

    message_lower = message.lower()
    found_tech = [tech for tech in tech_keywords if tech in message_lower]

    return found_tech


def is_conversation_ending(message: str) -> bool:
    """
    Check if the user wants to end the conversation
    """
    ending_keywords = {'bye', 'goodbye', 'exit', 'quit', 'stop', 'end', 'thanks', 'thank you'}
    return any(keyword in message.lower() for keyword in ending_keywords)