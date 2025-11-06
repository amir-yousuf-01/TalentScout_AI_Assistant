import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.chat_utils import extract_personal_info, detect_tech_stack, is_conversation_ending


def test_extract_personal_info():
    """Test personal information extraction"""
    message = "My name is John Smith and my email is john@test.com"
    info = extract_personal_info(message)

    assert info['name'] == 'John Smith'
    assert info['email'] == 'john@test.com'
    print("✓ Personal info extraction test passed")


def test_detect_tech_stack():
    """Test technology detection"""
    message = "I work with Python, JavaScript and React"
    tech_stack = detect_tech_stack(message)

    assert 'python' in tech_stack
    assert 'javascript' in tech_stack
    assert 'react' in tech_stack
    print("✓ Tech stack detection test passed")


def test_conversation_ending():
    """Test conversation end detection"""
    assert is_conversation_ending("Thank you, goodbye!") == True
    assert is_conversation_ending("Hello there") == False
    print("✓ Conversation ending detection test passed")


if __name__ == "__main__":
    test_extract_personal_info()
    test_detect_tech_stack()
    test_conversation_ending()
    print("All tests passed! ✅")