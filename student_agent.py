
"""1. What is Artificial Intelligence (AI)?

Artificial Intelligence is a technology that allows computers or machines to think, learn, and perform tasks like humans.

Example: Google Assistant, ChatGPT, and face recognition.

2. What is an AI Agent?

An AI agent is a system that can understand a task, make decisions, and perform actions automatically to achieve a goal.

Example: A robot that cleans a room automatically.

3. What is the difference between a chatbot and an AI agent?
- Chatbot: Mainly answers questions and communicates with users.
- AI Agent: Understands the task, makes decisions, and takes action to complete it.
Example: A chatbot tells you how to book a ticket, while an AI agent can book the ticket for you.

4. What does autonomous decision-making mean?

Autonomous decision-making means a system can make its own decisions and perform tasks without needing human instructions at every step.

Example: A self-driving car automatically detects obstacles and applies the brakes."""




def student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."

    # NEW FEATURE 1: Attendance Information
    elif "attendance" in question:
        return "Please maintain at least 75% attendance."

    # NEW FEATURE 2: Library Information
    elif "library" in question:
        return "College library is open from 9 AM to 5 PM."

    else:
        return "Sorry, I need more information."


print("AI STUDENT ASSISTANT")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    response = student_agent(user_input)
    print("Agent:", response)



"""
Feature 1: Attendance Information

Added an attendance feature to provide students with the minimum attendance requirement of 75%.

Feature 2: Library Information

Added a library feature to provide students with the college library opening and closing times (9 AM to 5 PM)."""

# MCQ Question

# 1. B. Work toward a goal by observing, deciding and acting
# 2. A. Tool
# 3. B. Retain relevant previous information
# 4. C. Python
# 5. A. It can plan and take actions using tools