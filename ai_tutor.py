from openai import OpenAI
import config

class PythonTutor:
    def __init__(self):
        """Set up the tutor when we create it"""
        self.client = OpenAI(api_key=config.OPENAI_API_KEY)
        self.model = config.MODEL_NAME
        self.conversation = []
        self.total_tokens = 0
        
        # Set up the tutor's personality
        system_message = {
            'role': 'system',
            'content': 'You are a friendly Python tutor for beginners. Explain things simply and encourage students.'
        }
        self.conversation.append(system_message)
    
    def send_message(self, user_input, special_instruction=""):
        """Send a message to ChatGPT and get response"""
        if special_instruction:
            full_message = f"{special_instruction}\n\n{user_input}"
        else:
            full_message = user_input
        
        self.conversation.append({
            'role': 'user',
            'content': full_message
        })
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=self.conversation
        )
        
        reply = response.choices[0].message.content
        
        self.conversation.append({
            'role': 'assistant',
            'content': reply
        })
        
        # Get token usage from OpenAI's response
        tokens_used = response.usage.total_tokens
        self.total_tokens += tokens_used
        
        # Calculate cost (GPT-3.5-turbo: $0.002 per 1K tokens)
        cost = (tokens_used / 1000) * 0.002
        
        print(f"\n[Tokens: {tokens_used} | Cost: ${cost:.6f} | Total: {self.total_tokens} tokens]")
        
        return reply
    
    # MODULE 1: Explain Concepts
    def explain_concept(self, concept):
        """Explains Python concepts simply"""
        instruction = "Explain this Python concept in simple terms for a beginner. Include a short example."
        return self.send_message(concept, instruction)
    
    # MODULE 2: Show Code Examples
    def show_example(self, topic):
        """Creates code examples with comments"""
        instruction = "Show a simple Python code example for this topic. Add comments to explain each line."
        return self.send_message(topic, instruction)
    
    # MODULE 3: Debug Code
    def debug_code(self, code):
        """Finds and explains errors in code"""
        instruction = "This student's code has an error. Find the problem, explain why it's wrong, and show the fixed version."
        return self.send_message(code, instruction)
    
    # MODULE 4: Create Practice Exercise
    def create_exercise(self, topic):
        """Makes a practice problem"""
        instruction = "Create a simple coding exercise about this topic. Give hints but don't give the solution."
        return self.send_message(topic, instruction)
    
    # MODULE 5: Give Feedback
    def give_feedback(self, code):
        """Reviews student code and gives helpful feedback"""
        instruction = "Review this student's code. Say what they did well and suggest one improvement. Be encouraging!"
        return self.send_message(code, instruction)


def main():
    print("=" * 50)
    print("AI Python Tutor")
    print("=" * 50)
    
    tutor = PythonTutor()
    
    while True:
        print("\nWhat would you like to do?")
        print("1. Explain a concept")
        print("2. Show me an example")
        print("3. Debug my code")
        print("4. Give me a practice exercise")
        print("5. Give feedback on my code")
        print("6. Quit")
        
        choice = input("\nEnter 1-6: ").strip()
        
        if choice == '1':
            concept = input("What concept? (e.g., 'for loops'): ")
            print("\n" + tutor.explain_concept(concept))
        
        elif choice == '2':
            topic = input("Example of what? (e.g., 'while loop'): ")
            print("\n" + tutor.show_example(topic))
        
        elif choice == '3':
            print("Paste your code (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == "":
                    break
                lines.append(line)
            code = "\n".join(lines)
            print("\n" + tutor.debug_code(code))
        
        elif choice == '4':
            topic = input("Exercise about what? (e.g., 'lists'): ")
            print("\n" + tutor.create_exercise(topic))
        
        elif choice == '5':
            print("Paste your code (press Enter twice when done):")
            lines = []
            while True:
                line = input()
                if line == "":
                    break
                lines.append(line)
            code = "\n".join(lines)
            print("\n" + tutor.give_feedback(code))
        
        elif choice == '6':
            total_cost = (tutor.total_tokens / 1000) * 0.002
            print(f"\n📊 Session Summary:")
            print(f"Total tokens used: {tutor.total_tokens}")
            print(f"Estimated total cost: ${total_cost:.6f}")
            print("\nGoodbye! Keep coding! 🐍")
            break
        
        else:
            print("Please enter 1-6")


if __name__ == "__main__":
    main()