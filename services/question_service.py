from typing import List


class QuestionService:
    """
    Simple question service that doesn't rely on LLM
    """

    def generate_technical_questions(self, tech_stack: List[str], experience_level: int) -> List[str]:
        """
        Generate technical questions without using LLM calls
        """
        if not tech_stack:
            return ["What technologies are you experienced with?"]

        questions = []

        # Simple question templates based on experience level
        if experience_level < 2:  # Junior
            templates = [
                f"Can you explain the basics of {tech}?",
                f"What beginner projects have you built with {tech}?",
                f"How do you handle simple errors in {tech}?"
            ]
        elif experience_level < 5:  # Mid-level
            templates = [
                f"Can you describe your experience with {tech}?",
                f"What was a challenging project you built with {tech}?",
                f"How do you approach debugging in {tech}?"
            ]
        else:  # Senior
            templates = [
                f"What complex systems have you designed with {tech}?",
                f"How do you handle scalability in {tech}?",
                f"What best practices do you follow for {tech}?"
            ]

        # Generate questions for each technology (max 2 technologies)
        for tech in tech_stack[:2]:
            for template in templates[:2]:  # Use first 2 templates per tech
                questions.append(template.format(tech=tech))

        # Return unique questions, max 3
        return list(set(questions))[:3]