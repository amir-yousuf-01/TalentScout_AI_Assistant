from pydantic import BaseModel, field_validator, EmailStr
from typing import List, Optional
from datetime import datetime


class Candidate(BaseModel):
    """
    Data model for candidate information
    """
    # Personal Information
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    current_location: Optional[str] = None

    # Professional Information
    years_experience: Optional[int] = None
    desired_position: Optional[str] = None
    tech_stack: List[str] = []

    # Conversation Data
    technical_questions: List[str] = []
    conversation_history: List[dict] = []
    screening_complete: bool = False

    # Metadata
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

    @field_validator('years_experience')
    @classmethod
    def validate_experience(cls, v):
        """Validate years of experience"""
        if v is not None and (v < 0 or v > 50):
            raise ValueError('Years of experience should be between 0 and 50')
        return v

    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        """Basic email validation"""
        if v is not None and "@" not in v:
            raise ValueError('Invalid email format')
        return v

    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v):
        """Basic phone validation"""
        if v is not None and not any(char.isdigit() for char in v):
            raise ValueError('Phone number should contain digits')
        return v

    def is_profile_complete(self) -> bool:
        """Check if all required information is collected"""
        required_fields = [
            self.full_name, self.email, self.phone,
            self.years_experience, self.desired_position,
            self.current_location, self.tech_stack
        ]
        return all(field is not None and field != [] for field in required_fields)

    def get_missing_fields(self) -> List[str]:
        """Get list of missing required fields"""
        missing = []
        if not self.full_name:
            missing.append("full_name")
        if not self.email:
            missing.append("email")
        if not self.phone:
            missing.append("phone")
        if not self.years_experience:
            missing.append("years_experience")
        if not self.desired_position:
            missing.append("desired_position")
        if not self.current_location:
            missing.append("current_location")
        if not self.tech_stack:
            missing.append("tech_stack")
        return missing

    def add_conversation_message(self, role: str, content: str):
        """Add a message to conversation history"""
        self.conversation_history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now()
        })
        self.updated_at = datetime.now()

    def add_technical_questions(self, questions: List[str]):
        """Add technical questions to candidate profile"""
        self.technical_questions.extend(questions)
        self.updated_at = datetime.now()

    def to_dict(self) -> dict:
        """Convert candidate data to dictionary (for display/storage)"""
        return {
            "personal_info": {
                "full_name": self.full_name,
                "email": self.email,
                "phone": self.phone,
                "current_location": self.current_location
            },
            "professional_info": {
                "years_experience": self.years_experience,
                "desired_position": self.desired_position,
                "tech_stack": self.tech_stack
            },
            "screening_data": {
                "technical_questions": self.technical_questions,
                "screening_complete": self.screening_complete,
                "conversation_length": len(self.conversation_history)
            }
        }