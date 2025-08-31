"""
HRM-Gemini AI - Interactive Console

This script provides a simple command-line interface to interact with the
HRM-Gemini AI. It initializes the AI's "Brain" and facilitates a conversation
loop, showing the AI's cognitive processes in action.
"""

import sys
from pathlib import Path

# Add the project root to the Python path to allow for module imports
sys.path.append(str(Path(__file__).parent))

try:
    from brain import Brain
except ImportError as e:
    print("Error: Could not import the Brain module.")
    print("Please ensure brain.py and its dependencies are in the correct path.")
    print(f"Details: {e}")
    sys.exit(1)

def main():
    """
    The main function for the console chatbot.
    Initializes the AI and runs the conversation loop.
    """
    print("\n" + "="*60)
    print("  HRM-Gemini AI - Cognitive Architecture Console")
    print("="*60)
    print("Initializing AI... please wait.")

    try:
        # Initialize the AI's brain
        ai_brain = Brain()
        
        print("\nAI is ready. Type 'exit' or 'quit' to end the session.")
        print("-" * 60)

        # Start the conversation loop
        while True:
            try:
                user_input = input("You: ").strip()

                if user_input.lower() in ['exit', 'quit']:
                    print("\n🤖 AI: Goodbye! Shutting down cognitive systems.")
                    break
                
                if not user_input:
                    continue

                # Process the input through the AI's brain
                ai_response = ai_brain.process_input(user_input)

                print(f"\n🤖 AI: {ai_response}\n")

            except KeyboardInterrupt:
                print("\n\nTo exit, please type 'exit' or 'quit'.")
            except Exception as e:
                print(f"\nAn unexpected error occurred: {e}")
                print("The AI will try to recover. Please continue the conversation.")

    except Exception as e:
        print(f"\nA fatal error occurred during AI initialization: {e}")
        print("Please check your configuration, especially the API key.")
        sys.exit(1)

if __name__ == "__main__":
    main()
