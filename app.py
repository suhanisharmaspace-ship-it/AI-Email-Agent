# AI Email Agent - GenAI & Agentic AI Project
# Ye agent email ko padhta hai, samajhta hai aur smart reply banata hai

class EmailAgent:
    def __init__(self):
        print("AI Email Agent Started...")

    def analyze_email(self, email_text):
        email_text = email_text.lower()
        if "meeting" in email_text or "meet" in email_text:
            return "Meeting"
        elif "leave" in email_text or "holiday" in email_text or "sick" in email_text:
            return "Leave Request"
        elif "project" in email_text or "assignment" in email_text or "deadline" in email_text:
            return "Project"
        elif "thank" in email_text:
            return "Thank You"
        else:
            return "General"

    def draft_reply(self, category, email_text):
        if category == "Meeting":
            return "Hello, Thank you for your email. I am available for the meeting. Please let me know the time and link. Regards."
        elif category == "Leave Request":
            return "Hello, Your leave request is noted. Please take care and inform me if you need any help. Regards."
        elif category == "Project":
            return "Hello, Thank you for the project update. I have noted the deadline and I will complete it on time. Regards."
        elif category == "Thank You":
            return "Hello, You are most welcome! Happy to help anytime. Regards."
        else:
            return "Hello, Thank you for your email. I have received it and I will get back to you soon. Regards."

def main():
    agent = EmailAgent()
    print("\n--- AI Email Agent ---")
    print("Email likho aur Enter dabao (exit likhne se band hoga)\n")

    while True:
        email = input("Tumhara Email: ")
        if email.lower() == "exit":
            print("Agent band ho gaya. Bye!")
            break
        category = agent.analyze_email(email)
        reply = agent.draft_reply(category, email)
        print(f"\n[Agent ne samjha]: Category = {category}")
        print(f"[Agent ka Reply]: {reply}\n")

if __name__ == "__main__":
    main()
