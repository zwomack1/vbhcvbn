"""
Thalamus - The Brain's Information Gateway

This module contains the Thalamus class, which performs initial processing on
user input. It identifies the basic intent of the input (e.g., question,
command, statement) before passing it to other brain regions.
"""

class Thalamus:
    """
    A simplified model of the Thalamus for initial input analysis.
    """
    def __init__(self):
        """
        Initializes the Thalamus component.
        """
        self.question_words = ["who", "what", "where", "when", "why", "how", "which", "do", "does", "is", "are", "can"]
        self.command_words = ["tell", "give", "explain", "describe", "create", "write", "generate"]
        print("   - Thalamus component initialized.")

    def process(self, user_input: str) -> dict:
        """
        Analyzes the user input to determine its basic intent.

        Args:
            user_input: The raw string input from the user.

        Returns:
            A dictionary containing the determined intent.
        """
        lower_input = user_input.lower()
        words = lower_input.split()

        # Check for questions
        if any(word in self.question_words for word in words) or lower_input.endswith('?'):
            return {"intent": "question"}

        # Check for commands
        if any(word in self.command_words for word in words):
            return {"intent": "command"}

        # Default to statement
        return {"intent": "statement"}

if __name__ == '__main__':
    # Example usage for direct testing
    thalamus = Thalamus()

    test_phrases = [
        "Who was the first person on the moon?",
        "Tell me a story about a dragon.",
        "The weather is nice today.",
        "Can you help me with my homework?",
        "Generate a python function to calculate fibonacci."
    ]

    for phrase in test_phrases:
        analysis = thalamus.process(phrase)
        print(f"Input: '{phrase}' -> Intent: {analysis['intent']}")
