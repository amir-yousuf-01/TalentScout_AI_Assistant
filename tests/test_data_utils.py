import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.data_utils import validate_email, validate_phone, sanitize_input

def test_validate_email():
    """Test email validation"""
    assert validate_email("test@example.com") == True
    assert validate_email("invalid-email") == False
    assert validate_email("") == False
    print("✓ Email validation test passed")

def test_validate_phone():
    """Test phone validation"""
    assert validate_phone("123-456-7890") == True
    assert validate_phone("(123) 456-7890") == True
    assert validate_phone("123") == False
    print("✓ Phone validation test passed")

def test_sanitize_input():
    """Test input sanitization"""
    assert sanitize_input("  hello  world  ") == "hello world"
    assert sanitize_input("<script>alert('xss')</script>") == "alert('xss')"
    print("✓ Input sanitization test passed")

if __name__ == "__main__":
    test_validate_email()
    test_validate_phone()
    test_sanitize_input()
    print("All data utility tests passed! ✅")