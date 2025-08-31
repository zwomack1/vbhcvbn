"""
Tests for the Thalamus module.
"""

import unittest
import sys
from pathlib import Path

# Add project root to path to allow importing modules
sys.path.append(str(Path(__file__).parent))

from thalamus import Thalamus

class TestThalamus(unittest.TestCase):
    """Unit tests for the Thalamus class."""

    def setUp(self):
        """Set up a Thalamus instance before each test."""
        self.thalamus = Thalamus()

    def test_intent_question(self):
        """Test that inputs with question words are identified as questions."""
        question_phrases = [
            "Who are you?",
            "What is the capital of France?",
            "How does this work?",
            "Is this a test?"
        ]
        for phrase in question_phrases:
            with self.subTest(phrase=phrase):
                result = self.thalamus.process(phrase)
                self.assertEqual(result['intent'], 'question')

    def test_intent_command(self):
        """Test that inputs with command words are identified as commands."""
        command_phrases = [
            "Tell me a joke.",
            "Explain the theory of relativity.",
            "Create a new file.",
            "Generate a summary."
        ]
        for phrase in command_phrases:
            with self.subTest(phrase=phrase):
                result = self.thalamus.process(phrase)
                self.assertEqual(result['intent'], 'command')

    def test_intent_statement(self):
        """Test that inputs without question/command words are identified as statements."""
        statement_phrases = [
            "The sky is blue.",
            "I am testing the system.",
            "This is an interesting result."
        ]
        for phrase in statement_phrases:
            with self.subTest(phrase=phrase):
                result = self.thalamus.process(phrase)
                self.assertEqual(result['intent'], 'statement')

    def test_empty_input(self):
        """Test that empty input is handled gracefully."""
        result = self.thalamus.process("")
        self.assertEqual(result['intent'], 'statement') # Default for empty/unclear

if __name__ == '__main__':
    unittest.main()
