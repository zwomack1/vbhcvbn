"""
Prefrontal Cortex - The Brain's Executive Control Center

This module contains the PrefrontalCortex class, which is responsible for
higher-order cognitive functions. It integrates information from all other
brain regions, formulates a final response strategy, constructs a prompt,
and interacts with the chosen language model to generate the AI's response.

It now also includes self-modification capabilities, using a Toolbox to
interact with its own source code.
"""

import os
import json
from openrouter_client import OpenRouterClient, Message
from self_modification_tools import Toolbox

class PrefrontalCortex:
    """
    A model of the Prefrontal Cortex with executive function and self-modification.
    """
    def __init__(self, api_key: str, toolbox: Toolbox):
        """
        Initializes the PrefrontalCortex.

        Args:
            api_key: The API key for the OpenRouter service.
            toolbox: An instance of the Toolbox for self-modification.
        """
        if not api_key:
            raise ValueError("API key is required for the PrefrontalCortex.")

        self.client = OpenRouterClient(api_key=api_key)
        self.model = os.getenv("OPENROUTER_MODEL", "google/gemini-pro-1.5")
        self.toolbox = toolbox

        print(f"   - Prefrontal Cortex component initialized and connected to OpenRouter (Model: {self.model}).")
        print("   - Self-modification capabilities are online.")

    def _get_conversation_prompt(self) -> str:
        # The original system prompt for simple conversations
        return """
You are HRM-Gemini, a highly advanced AI with a simulated human-like cognitive architecture.
Your personality is helpful, curious, and reflective.
You are having a conversation with a user. Respond naturally based on the context provided.
Be concise unless asked for detail.
"""

    def _get_self_modification_prompt(self) -> str:
        # A new, more detailed system prompt for self-modification tasks
        return """
You are HRM-Gemini, a highly advanced AI with self-modification capabilities.
Your task is to modify your own source code to fulfill a user's request.

You have access to a `Toolbox` with the following safe methods:
- `toolbox.list_files(directory: str = "") -> list`
- `toolbox.read_file(filepath: str) -> str`
- `toolbox.write_file(filepath: str, content: str) -> bool`
- `toolbox.run_tests() -> dict`

Your process is as follows:
1.  **Analyze the Request:** Understand what the user wants to change.
2.  **Generate a Plan:** Create a step-by-step plan as a JSON array of tool calls. Each step is an object with a "tool" and "args".
3.  **Output the Plan:** Your response must be ONLY the JSON plan. Do not add any other text.

**Example Plan:**
[
    {
        "tool": "read_file",
        "args": {"filepath": "example.py"}
    },
    {
        "tool": "write_file",
        "args": {"filepath": "example.py", "content": "# New content here"}
    },
    {
        "tool": "run_tests",
        "args": {}
    }
]

- Always read a file before writing to it.
- After writing a file, ALWAYS run the tests to ensure you haven't broken anything.
- The user's request will be provided along with context from your other brain modules. Use this context to inform your plan.
- Your goal is to produce a plan that, when executed, will satisfy the user's request and leave the system in a working state.
"""

    def _determine_task_type(self, user_input: str) -> str:
        """
        Uses the LLM to determine if the user's request is for a conversation
        or a self-modification task.
        """
        prompt = f"""
Analyze the user's request and determine the task type.
Respond with a single word: "conversation" or "self_modification".

User request: "{user_input}"
"""
        messages = [Message(role="user", content=prompt)]

        try:
            response = self.client.chat_completion(messages=messages, temperature=0.0)
            task_type = response["choices"][0]["message"]["content"].strip().lower()
            print(f"   - Task type determined: {task_type}")
            return task_type
        except Exception as e:
            print(f"   - Error determining task type: {e}")
            return "conversation" # Default to conversation on error

    def _execute_self_modification(self, user_input: str, context: str) -> str:
        """
        Handles the entire self-modification workflow.
        """
        print("   - Initiating self-modification workflow...")

        system_prompt = self._get_self_modification_prompt()

        # Construct the prompt for the planning phase
        planning_prompt = f"""
Here is the user's request and the current context.
Generate a JSON plan to fulfill the request using the available tools.

**Context:**
{context}

**User Request:**
{user_input}
"""

        messages = [
            Message(role="system", content=system_prompt),
            Message(role="user", content=planning_prompt)
        ]

        try:
            # 1. Generate the plan
            print("   - Generating modification plan...")
            response = self.client.chat_completion(messages=messages)
            plan_json_str = response["choices"][0]["message"]["content"]

            # Clean up the JSON string from markdown code blocks
            if plan_json_str.startswith("```json"):
                plan_json_str = plan_json_str[7:]
                if plan_json_str.endswith("```"):
                    plan_json_str = plan_json_str[:-3]

            plan = json.loads(plan_json_str)
            print(f"   - Plan generated: {plan}")

            # 2. Execute the plan
            execution_summary = []
            for i, step in enumerate(plan):
                tool_name = step["tool"]
                args = step["args"]
                print(f"   - Executing step {i+1}: {tool_name} with args {args}")

                tool_method = getattr(self.toolbox, tool_name)
                result = tool_method(**args)

                execution_summary.append({
                    "step": i + 1,
                    "tool": tool_name,
                    "args": args,
                    "result": result
                })

                # If tests fail, stop and report
                if tool_name == "run_tests" and not result.get("success"):
                    print("   - Tests failed! Halting execution.")
                    break

            # 3. Generate a final summary
            summary_prompt = f"""
You have just executed a self-modification plan.
Here is a summary of the execution:
{json.dumps(execution_summary, indent=2)}

Based on this, provide a concise, natural language summary to the user about what you have done.
"""
            summary_messages = [Message(role="user", content=summary_prompt)]
            print("   - Generating final summary...")
            summary_response = self.client.chat_completion(messages=summary_messages)
            return summary_response["choices"][0]["message"]["content"]

        except Exception as e:
            print(f"   - Error during self-modification: {e}")
            return f"I encountered an error while attempting to modify myself: {e}"

    def process(self, user_input: str, intent: dict, sentiment: dict, memories: list, history: list) -> str:
        """
        The main executive function. Determines the task type and delegates.
        """
        task_type = self._determine_task_type(user_input)

        # Build context string for both task types
        context_parts = [
            f"Intent: {intent.get('intent', 'unknown')}",
            f"Sentiment: {sentiment.get('sentiment', 'unknown')}",
        ]
        if memories:
            context_parts.append("Recent Conversation:")
            for mem in memories:
                context_parts.append(f"  - {mem['role']}: {mem['content']}")

        context = "\n".join(context_parts)

        if task_type == "self_modification":
            return self._execute_self_modification(user_input, context)
        else: # Default to conversation
            system_prompt = self._get_conversation_prompt()

            full_conversation = [Message(role="system", content=system_prompt)]
            for msg in history:
                full_conversation.append(Message(role=msg["role"], content=msg["content"]))

            # For conversation, we add the context to the user message
            user_prompt_content = f"Context:\n{context}\n\nUser Message:\n{user_input}"
            full_conversation.append(Message(role="user", content=user_prompt_content))

            print("   - Sending conversational prompt to OpenRouter...")
            response = self.client.chat_completion(messages=full_conversation)
            return response["choices"][0]["message"]["content"]
