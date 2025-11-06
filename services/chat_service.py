from models.candidate import Candidate
from services.question_service import QuestionService
import re
from typing import Dict, Tuple


class ChatService:
    """
    Main service for handling chatbot conversations using a state-based approach.
    """

    def __init__(self):
        self.candidate = Candidate()
        self.question_service = QuestionService()

        # State machine for information gathering
        self.fields = [
            "full_name", "email", "phone", "years_experience",
            "desired_position", "current_location", "tech_stack"
        ]
        self.current_field_index = 0
        self.conversation_stage = "greeting"  # greeting -> info_gathering -> tech_questions -> completion

    def process_user_message(self, user_input: str) -> Tuple[str, Dict]:
        """
        Process user input and return AI response along with conversation state
        """
        try:
            # Add user message to conversation history
            self.candidate.add_conversation_message("user", user_input)

            # If we are in the greeting stage, we start by asking the first question
            if self.conversation_stage == "greeting":
                self.conversation_stage = "info_gathering"
                next_question = self._get_question_for_field(self.fields[self.current_field_index])
                self.candidate.add_conversation_message("assistant", next_question)
                return next_question, self._get_conversation_state()

            # If we are in info_gathering, process the input and move to next field
            if self.conversation_stage == "info_gathering":
                # Update the current field with the user's input
                current_field = self.fields[self.current_field_index]
                self._update_field(current_field, user_input)

                # Move to next field
                self.current_field_index += 1

                # If there are more fields, ask next question
                if self.current_field_index < len(self.fields):
                    next_question = self._get_question_for_field(self.fields[self.current_field_index])
                    self.candidate.add_conversation_message("assistant", next_question)
                    return next_question, self._get_conversation_state()
                else:
                    # We have all the information, now generate technical questions
                    self.conversation_stage = "tech_questions"
                    technical_questions_text = self._generate_technical_questions()
                    self.candidate.add_conversation_message("assistant", technical_questions_text)
                    return technical_questions_text, self._get_conversation_state()

            # If we are in tech_questions, we don't ask for more, just return a completion message
            if self.conversation_stage == "tech_questions":
                # We are done, but we can let the user ask more? Or we just end?
                # According to the previous flow, we end after generating technical questions.
                # So we don't expect user input in this stage, but if we get one, we can just acknowledge.
                # Let's just return a completion message again.
                completion_msg = "Thank you! The screening is complete. We will get back to you soon."
                self.conversation_stage = "completion"
                self.candidate.add_conversation_message("assistant", completion_msg)
                return completion_msg, self._get_conversation_state()

            # If we are in completion, just return a default message
            return "The conversation has ended. Thank you!", self._get_conversation_state()

        except Exception as e:
            error_msg = "I apologize, but I encountered an error. Please try again."
            return error_msg, {"stage": "error", "missing_fields": [], "is_complete": False}

    def _get_question_for_field(self, field: str) -> str:
        questions = {
            "full_name": "What is your full name?",
            "email": "What is your email address?",
            "phone": "What is your phone number?",
            "years_experience": "How many years of experience do you have?",
            "desired_position": "What position are you looking for?",
            "current_location": "Where are you located?",
            "tech_stack": "What technologies do you know? (e.g., Python, JavaScript)"
        }
        return questions[field]

    def _update_field(self, field: str, value: str):
        if field == "full_name":
            self.candidate.full_name = value
        elif field == "email":
            self.candidate.email = value
        elif field == "phone":
            self.candidate.phone = value
        elif field == "years_experience":
            try:
                # Extract the first number we find
                numbers = re.findall(r'\d+', value)
                if numbers:
                    self.candidate.years_experience = int(numbers[0])
            except:
                # If we can't parse, we leave it as None
                pass
        elif field == "desired_position":
            self.candidate.desired_position = value
        elif field == "current_location":
            self.candidate.current_location = value
        elif field == "tech_stack":
            # We expect a comma separated list, but we can also just store the string?
            # Or we can split by commas and then strip each tech
            techs = [tech.strip() for tech in value.split(',')]
            self.candidate.tech_stack = techs

    def _generate_technical_questions(self) -> str:
        if not self.candidate.tech_stack:
            return "Thank you! Screening complete."

        try:
            questions = self.question_service.generate_technical_questions(
                self.candidate.tech_stack,
                self.candidate.years_experience or 0
            )
            self.candidate.technical_questions = questions
            return "Thank you! Screening complete. Here are your technical questions:\n" + "\n".join(
                [f"{i + 1}. {q}" for i, q in enumerate(questions)])
        except Exception as e:
            # Fallback questions
            questions = []
            for tech in self.candidate.tech_stack[:2]:
                questions.append(f"Can you describe your experience with {tech}?")
                questions.append(f"What projects have you built with {tech}?")
            self.candidate.technical_questions = questions[:3]  # Take at most 3
            return "Technical questions:\n" + "\n".join([f"{i + 1}. {q}" for i, q in enumerate(questions)])

    def _get_conversation_state(self) -> Dict:
        return {
            "stage": self.conversation_stage,
            "missing_fields": self.candidate.get_missing_fields(),
            "is_complete": self.conversation_stage == "completion",
            "candidate_info": self.candidate.to_dict()
        }

    def get_conversation_summary(self) -> Dict:
        """Get summary of current conversation state"""
        return self._get_conversation_state()

    def reset_conversation(self):
        """Reset the conversation and candidate data"""
        self.candidate = Candidate()
        self.conversation_stage = "greeting"
        self.current_field_index = 0