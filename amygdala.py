"""
Amygdala - The Brain's Emotional Core

This module contains the Amygdala class, which is responsible for analyzing
the emotional content (sentiment) of the user's input.
"""

class Amygdala:
    """
    A simplified model of the Amygdala for sentiment analysis.
    """
    def __init__(self):
        """
        Initializes the Amygdala component with sentiment keywords.
        """
        self.positive_words = [
            'happy', 'joy', 'good', 'great', 'wonderful', 'excellent', 'love',
            'like', 'amazing', 'fantastic', 'pleased', 'beautiful', 'success'
        ]
        self.negative_words = [
            'sad', 'bad', 'terrible', 'horrible', 'angry', 'hate', 'dislike',
            'awful', 'problem', 'issue', 'fail', 'error', 'unhappy'
        ]
        print("   - Amygdala component initialized.")

    def process(self, user_input: str) -> dict:
        """
        Analyzes the user input to determine its sentiment.

        Args:
            user_input: The raw string input from the user.

        Returns:
            A dictionary containing the determined sentiment.
        """
        lower_input = user_input.lower()
        words = lower_input.split()

        positive_score = sum(1 for word in words if word in self.positive_words)
        negative_score = sum(1 for word in words if word in self.negative_words)

        if positive_score > negative_score:
            sentiment = "positive"
        elif negative_score > positive_score:
            sentiment = "negative"
        else:
            sentiment = "neutral"

        return {"sentiment": sentiment, "positive_score": positive_score, "negative_score": negative_score}

if __name__ == '__main__':
    # Example usage for direct testing
    amygdala = Amygdala()

    test_phrases = [
        "I had a wonderful day, everything was excellent!",
        "This is a huge problem, I hate it.",
        "The sky is blue.",
        "I love this amazing tool, it's a great success.",
        "I'm unhappy with this error."
    ]

    for phrase in test_phrases:
        analysis = amygdala.process(phrase)
        print(f"Input: '{phrase}' -> Sentiment: {analysis['sentiment']} (Pos: {analysis['positive_score']}, Neg: {analysis['negative_score']})")
