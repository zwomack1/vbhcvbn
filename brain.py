"""
The central processing unit of the HRM-Gemini AI.

This module defines the Brain class, which orchestrates the flow of information
through the various simulated neural components. It follows the high-level
architecture outlined in human_neural_architecture.py, but in a more streamlined
and functional way.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Import brain components
from thalamus import Thalamus
from amygdala import Amygdala
from hippocampal_memory import HippocampalMemory
from prefrontal_cortex import PrefrontalCortex
from self_modification_tools import Toolbox

# Load environment variables from .env.local
load_dotenv()

class Brain:
    """
    The core orchestrator of the AI's cognitive processes.
    """
    def __init__(self):
        """
        Initializes the brain and its components.
        """
        print("🧠 Brain is initializing...")

        # Get the appropriate API key from environment variables
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        if not self.api_key:
            raise ValueError("OPENROUTER_API_KEY not found in environment variables. Please check your .env.local file.")

        # Determine project root and initialize the toolbox
        project_root = Path(__file__).parent.resolve()
        self.toolbox = Toolbox(project_root=str(project_root))

        # Initialize core cognitive components
        self.thalamus = Thalamus()
        self.amygdala = Amygdala()
        self.hippocampus = HippocampalMemory()

        # The PrefrontalCortex handles the final prompt assembly and LLM call
        # It now gets the toolbox for self-modification capabilities.
        self.prefrontal_cortex = PrefrontalCortex(
            api_key=self.api_key,
            toolbox=self.toolbox
        )

        # Simple conversation memory
        self.conversation_history = []

        print("✅ Brain initialized successfully.")

    def process_input(self, user_input: str) -> str:
        """
        Processes user input through the cognitive pipeline and returns a response.

        Args:
            user_input: The input string from the user.

        Returns:
            The AI's response string.
        """
        print(f"\n🤔 Processing input: '{user_input}'")

        # 1. Thalamus: Basic intent analysis
        intent_analysis = self.thalamus.process(user_input)
        print(f"   - Thalamus identified intent: {intent_analysis}")

        # 2. Amygdala: Sentiment analysis
        sentiment_analysis = self.amygdala.process(user_input)
        print(f"   - Amygdala detected sentiment: {sentiment_analysis}")

        # 3. Hippocampus: Memory retrieval
        relevant_memories = self.hippocampus.retrieve(self.conversation_history)
        print(f"   - Hippocampus retrieved memories: {relevant_memories}")

        # 4. Prefrontal Cortex: Executive function, prompt generation, and LLM call
        print("   - Prefrontal Cortex is engaging...")
        ai_response = self.prefrontal_cortex.process(
            user_input=user_input,
            intent=intent_analysis,
            sentiment=sentiment_analysis,
            memories=relevant_memories,
            history=self.conversation_history
        )
        print(f"   - Prefrontal Cortex generated response.")

        # Update conversation history
        self.conversation_history.append({"role": "user", "content": user_input})
        self.conversation_history.append({"role": "assistant", "content": ai_response})

        # Keep history from getting too long
        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]

        return ai_response

if __name__ == '__main__':
    # This allows for direct testing of the brain module
    try:
        brain = Brain()

        # Example conversation
        test_inputs = [
            "Hello, who are you?",
            "What can you do?",
        ]

        for text in test_inputs:
            response = brain.process_input(text)
            print(f"\n🤖 AI Response: {response}")

        # Example self-modification request
        mod_request = "Please add a new command to the Thalamus to detect if the user is asking about your name. The intent should be 'name_query'."
        response = brain.process_input(mod_request)
        print(f"\n🤖 AI Response: {response}")


    except Exception as e:
        print(f"An error occurred during testing: {e}")
