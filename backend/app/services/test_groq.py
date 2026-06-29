from app.services.groq_service import (
    generate_interview_question
)

question = generate_interview_question(
    "React"
)

print(question)