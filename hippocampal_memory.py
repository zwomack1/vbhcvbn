"""
Hippocampal Memory System - The Brain's Memory Hub

This module contains the HippocampalMemory class, which provides a simplified
short-term memory function for the AI.
"""

class HippocampalMemory:
    """
    A simplified model of the Hippocampus for short-term memory retrieval.
    """
    def __init__(self, short_term_limit: int = 4):
        """
        Initializes the HippocampalMemory component.

        Args:
            short_term_limit: The number of recent messages to consider as
                              short-term memory.
        """
        self.short_term_limit = short_term_limit
        print("   - Hippocampal Memory component initialized.")

    def retrieve(self, conversation_history: list) -> list:
        """
        Retrieves the most recent items from the conversation history to serve
        as short-term memory.

        Args:
            conversation_history: A list of all messages in the current conversation.

        Returns:
            A list containing the most recent messages.
        """
        if not conversation_history:
            return []

        # Return the last `short_term_limit` messages
        return conversation_history[-self.short_term_limit:]

if __name__ == '__main__':
    # Example usage for direct testing
    memory = HippocampalMemory()

    # Simulate a conversation history
    history = [
        {"role": "user", "content": "Hello there."},
        {"role": "assistant", "content": "Hi! How can I help you?"},
        {"role": "user", "content": "I want to know more about your memory system."},
        {"role": "assistant", "content": "I have a few different memory systems. My short-term memory is handled by my Hippocampus."},
        {"role": "user", "content": "How does it work?"},
        {"role": "assistant", "content": "It allows me to remember the last few things we talked about."}
    ]

    retrieved_memories = memory.retrieve(history)

    print("Full conversation history:")
    for msg in history:
        print(f"  - {msg['role']}: {msg['content']}")

    print("\nRetrieved short-term memories:")
    for msg in retrieved_memories:
        print(f"  - {msg['role']}: {msg['content']}")

    print(f"\nRetrieving from empty history: {memory.retrieve([])}")
