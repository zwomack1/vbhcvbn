import asyncio
import sys
import logging
from pathlib import Path
from typing import Dict, Optional, List, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('hrm_console.log')
    ]
)

# Add the project root to the Python path
sys.path.append(str(Path(__file__).parent))

from brain.ui.menu import show_api_key_menu
from brain.experience_logger import experience_logger, LogLevel
from brain.cognitive_pipeline import CognitivePipeline
from brain.thought_context import ThoughtContext, EmotionalState
from core.api_client import ApiClient

class HRMConsole:
    """
    Main console interface for the HRM-Gemini AI system.
    
    This class handles the main interaction loop, API key management, and 
    coordinates between the cognitive pipeline and the user interface.
    """
    
    def __init__(self):
        self.api_keys: Dict[str, str] = {}
        self.cognitive_pipeline: Optional[CognitivePipeline] = None
        self.running = True
        self.conversation_history: List[Dict[str, str]] = []
        self.logger = logging.getLogger(__name__)
        
    async def initialize(self):
        """
        Initialize the HRM system.
        
        This method:
        1. Collects API keys via the menu system
        2. Initializes the API client
        3. Sets up the cognitive pipeline with all neural components
        """
        try:
            self.logger.info("Initializing HRM-Gemini AI system...")
            
            # Show API key menu
            self.api_keys = show_api_key_menu()
            
            if not any(self.api_keys.values()):
                print("\n❌ No API keys configured. Exiting...")
                self.logger.error("No API keys provided, exiting")
                sys.exit(1)
                
            # Initialize API client with the configured keys
            api_client = ApiClient()
            
            # Initialize cognitive pipeline with all neural components
            self.cognitive_pipeline = CognitivePipeline(api_client)
            
            # Log successful initialization
            experience_logger.log("HRM-Gemini AI initialized successfully!", LogLevel.INFO)
            experience_logger.log_thought(
                "System initialization complete. Ready for interaction.", 
                "system"
            )
            self.logger.info("HRM-Gemini AI system initialized successfully")
            
        except Exception as e:
            self.logger.exception("Failed to initialize HRM-Gemini AI system")
            print(f"\n❌ Failed to initialize: {str(e)}")
            sys.exit(1)
        
    async def run(self):
        """Run the main interaction loop."""
        if not self.cognitive_pipeline:
            await self.initialize()
            
        self._print_welcome_banner()
        
        while self.running:
            try:
                # Get user input
                user_input = input("You: ").strip()
                
                # Handle commands
                if await self._handle_commands(user_input):
                    continue
                    
                # Process the input through the cognitive pipeline
                await self._process_user_input(user_input)
                
            except KeyboardInterrupt:
                print("\nUse 'exit' or 'quit' to end the session")
            except Exception as e:
                error_msg = f"An error occurred: {str(e)}"
                print(f"\n{error_msg}")
                self.logger.error(error_msg, exc_info=True)
                experience_logger.log(f"Error in main loop: {str(e)}", LogLevel.ERROR)
    
    def _print_welcome_banner(self):
        """Display the welcome banner and available commands."""
        print("\n" + "="*50)
        print("  HRM-Gemini AI - Interactive Console")
        print("  Type 'exit' or 'quit' to end the session")
        print("  Type 'emotions' to view emotional state history")
        print("  Type 'thoughts' to view recent thoughts")
        print("  Type 'clear' to clear the conversation history")
        print("  Type 'help' to show this help message")
        print("="*50 + "\n")
    
    async def _handle_commands(self, user_input: str) -> bool:
        """Handle special commands."""
        if not user_input:
            return True
            
        command = user_input.lower()
        
        if command in ['exit', 'quit']:
            self.running = False
            return True
        elif command == 'emotions':
            self._show_emotion_history()
            return True
        elif command == 'thoughts':
            self._show_thought_history()
            return True
        elif command == 'clear':
            self.conversation_history = []
            print("\nConversation history cleared.\n")
            return True
        elif command == 'help':
            self._print_welcome_banner()
            return True
            
        return False
    
    async def _process_user_input(self, user_input: str):
        """Process user input through the cognitive pipeline."""
        try:
            # Process the input through the cognitive pipeline
            result = await self.cognitive_pipeline.process_input(
                user_input,
                self.conversation_history
            )
            
            # Update conversation history
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "assistant", "content": result["response"]})
            
            # Print and log the response
            print("\nHRM:", result["response"])
            self._log_interaction(user_input, result)
            
            print()  # Add a blank line for readability
            
        except Exception as e:
            error_msg = f"Error processing input: {str(e)}"
            print(f"\n{error_msg}")
            self.logger.error(error_msg, exc_info=True)
            experience_logger.log(error_msg, LogLevel.ERROR)
    
    def _log_interaction(self, user_input: str, result: Dict[str, Any]):
        """Log the interaction details."""
        context = result.get("context", {})
        
        # Log emotional state if available
        if "emotional_state" in context:
            emotion = context["emotional_state"]
            experience_logger.log_emotion(
                emotion=emotion["sentiment"],
                intensity=emotion.get("intensity", 0.5),
                context=f"After processing: {user_input[:50]}..."
            )
        
        # Log the thought process
        thought = context.get("metadata", {}).get("thought", "Processing complete")
        experience_logger.log_thought(thought, "processing")
    
    def _show_emotion_history(self, limit: int = 5):
        """Display recent emotional states with enhanced formatting."""
        emotions = experience_logger.get_emotion_summary(limit)
        if not emotions:
            print("\nNo emotion history recorded yet.")
            return
            
        print("\n" + "="*50)
        print("RECENT EMOTIONAL STATES".center(50))
        print("="*50)
        
        for i, emotion in enumerate(reversed(emotions), 1):
            # Get emotion data with defaults
            timestamp = emotion.get('timestamp', 'Unknown time')
            message = emotion.get('message', 'No message')
            sentiment = emotion.get('sentiment', 'neutral').capitalize()
            intensity = float(emotion.get('intensity', 0.5)) * 100
            
            # Choose emoji based on sentiment
            emoji = {
                'positive': '😊',
                'negative': '😟',
                'neutral': '😐'
            }.get(emotion.get('sentiment', 'neutral').lower(), '❓')
            
            # Print the emotion entry
            print(f"\n{emoji} {i}. {timestamp}")
            print(f"   {message}")
            print(f"   Sentiment: {sentiment}")
            print(f"   Intensity: {intensity:.0f}%")
            
            # Add a visual intensity bar
            bar_length = 20
            filled = '█' * int(bar_length * (intensity / 100))
            empty = '░' * (bar_length - len(filled))
            print(f"   [{filled}{empty}] {intensity:.0f}%")
        
        print("\n" + "="*50)
    
    def _show_thought_history(self, limit: int = 5):
        """Display recent thoughts with enhanced formatting."""
        thoughts = experience_logger.get_thought_summary(limit)
        if not thoughts:
            print("\nNo thought history recorded yet.")
            return
            
        print("\n" + "="*70)
        print("RECENT THOUGHTS".center(70))
        print("="*70)
        
        for i, thought in enumerate(reversed(thoughts), 1):
            # Get thought data with defaults
            timestamp = thought.get('timestamp', 'Unknown time')
            message = thought.get('message', 'No message')
            thought_type = thought.get('type', 'info').capitalize()
            
            # Print the thought entry
            print(f"\n💭 {i}. {timestamp} - {thought_type}")
            print("   " + "-" * 66)
            
            # Wrap long lines for better readability
            import textwrap
            for line in textwrap.wrap(message, width=66):
                print(f"   {line}")
        
        print("\n" + "="*70)

async def main():
    """Main entry point for the HRM-Gemini AI console application."""
    try:
        hrm = HRMConsole()
        await hrm.initialize()
        await hrm.run()
    except Exception as e:
        print(f"Fatal error: {str(e)}", file=sys.stderr)
        sys.exit(1)
    finally:
        experience_logger.log("HRM-Gemini AI session ended.", LogLevel.INFO)
        print("\nThank you for using HRM-Gemini AI. Goodbye!")

if __name__ == "__main__":
    asyncio.run(main())
