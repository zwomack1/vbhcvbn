#!/usr/bin/env python3
"""
OpenRouter API Client

A self-contained Python client for interacting with the OpenRouter API.
Handles authentication, request formatting, error handling, and retries.
"""

import os
import json
import time
import random
import requests
from typing import Dict, List, Optional, Any, Tuple, Callable, TypeVar, Union
from dataclasses import dataclass
from enum import Enum
import logging

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler('openrouter_client.log')
    ]
)
logger = logging.getLogger("OpenRouterClient")

# Type aliases
T = TypeVar('T')

class Model(str, Enum):
    """Supported OpenRouter models."""
    KIMI = "kimi"
    GPT4 = "openai/gpt-4-turbo"
    CLAUDE_OPUS = "anthropic/claude-3-opus"
    CLAUDE_SONNET = "anthropic/claude-3-sonnet"
    CLAUDE_HAIKU = "anthropic/claude-3-haiku"

@dataclass
class Message:
    """A message in the conversation."""
    role: str  # "system", "user", or "assistant"
    content: str
    name: Optional[str] = None

class OpenRouterClient:
    """A client for interacting with the OpenRouter API."""
    
    BASE_URL = "https://openrouter.ai/api/v1"
    
    def __init__(
        self, 
        api_key: Optional[str] = None,
        model: Union[str, Model] = Model.KIMI,
        timeout: int = 30,
        max_retries: int = 3,
        initial_retry_delay: float = 1.0,
        max_retry_delay: float = 10.0
    ):
        """Initialize the OpenRouter client.
        
        Args:
            api_key: Your OpenRouter API key. If not provided, will try to get from 
                   OPENROUTER_API_KEY environment variable.
            model: The model to use for completions.
            timeout: Request timeout in seconds.
            max_retries: Maximum number of retries for failed requests.
            initial_retry_delay: Initial delay between retries in seconds.
            max_retry_delay: Maximum delay between retries in seconds.
        """
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        if not self.api_key:
            raise ValueError(
                "API key not provided and OPENROUTER_API_KEY environment variable not set"
            )
            
        self.model = model.value if isinstance(model, Model) else model
        self.timeout = timeout
        self.max_retries = max_retries
        self.initial_retry_delay = initial_retry_delay
        self.max_retry_delay = max_retry_delay
        
        self.session = requests.Session()
        self.session.headers.update(self._get_headers())
    
    def _get_headers(self) -> Dict[str, str]:
        """Get the headers for API requests."""
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/WindsurfAI/HRM-Gemini",
            "X-Title": "HRM-Gemini AI"
        }
    
    def _handle_error(self, response: requests.Response) -> None:
        """Handle API errors."""
        try:
            error_data = response.json()
            error_msg = error_data.get("error", {}).get("message", "Unknown error")
        except ValueError:
            error_msg = response.text or "Unknown error"
            
        raise Exception(f"OpenRouter API Error ({response.status_code}): {error_msg}")
    
    def _make_request(
        self, 
        method: str, 
        endpoint: str, 
        **kwargs
    ) -> Dict[str, Any]:
        """Make an HTTP request to the OpenRouter API with retries."""
        url = f"{self.BASE_URL.rstrip('/')}/{endpoint.lstrip('/')}"
        
        # Set default timeout if not provided
        if 'timeout' not in kwargs:
            kwargs['timeout'] = self.timeout
            
        # Set default JSON serializer
        if 'json' in kwargs and not isinstance(kwargs['json'], str):
            kwargs['json'] = json.dumps(kwargs['json'])
        
        # Add retry logic
        last_exception = None
        delay = self.initial_retry_delay
        
        for attempt in range(self.max_retries + 1):
            try:
                response = self.session.request(method, url, **kwargs)
                
                if response.status_code == 200:
                    return response.json()
                elif 400 <= response.status_code < 500:
                    self._handle_error(response)
                else:
                    # Server error, retry
                    logger.warning(
                        f"Server error (attempt {attempt + 1}/{self.max_retries}): "
                        f"{response.status_code} - {response.text}"
                    )
            except (requests.RequestException, json.JSONDecodeError) as e:
                last_exception = e
                logger.warning(f"Request failed (attempt {attempt + 1}/{self.max_retries}): {e}")
            
            # If we've reached max retries, break
            if attempt == self.max_retries:
                break
                
            # Exponential backoff with jitter
            time.sleep(delay * (0.5 + random.random()))
            delay = min(delay * 2, self.max_retry_delay)
        
        # If we get here, all retries failed
        if last_exception:
            raise last_exception
        else:
            raise Exception("Failed to complete request after multiple retries")
    
    def chat_completion(
        self,
        messages: List[Union[Dict[str, str], Message]],
        model: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> Dict[str, Any]:
        """Generate a chat completion.
        
        Args:
            messages: List of message dictionaries with 'role' and 'content'.
            model: Override the default model for this request.
            temperature: Controls randomness (0-2).
            max_tokens: Maximum number of tokens to generate.
            **kwargs: Additional parameters to pass to the API.
            
        Returns:
            The API response as a dictionary.
        """
        # Convert Message objects to dicts if needed
        processed_messages = []
        for msg in messages:
            if isinstance(msg, Message):
                msg_dict = {"role": msg.role, "content": msg.content}
                if msg.name:
                    msg_dict["name"] = msg.name
                processed_messages.append(msg_dict)
            else:
                processed_messages.append(msg)
        
        data = {
            "model": model or self.model,
            "messages": processed_messages,
            "temperature": temperature,
        }
        if max_tokens:
            data["max_tokens"] = max_tokens

        data.update(kwargs)
        
        return self._make_request("POST", "/chat/completions", json=data)
    
    def list_models(self) -> Dict[str, Any]:
        """List all available models."""
        return self._make_request("GET", "/models")
    
    def get_usage(self) -> Dict[str, Any]:
        """Get API usage information."""
        return self._make_request("GET", "/auth/key")


def simple_chat(
    prompt: str,
    system_prompt: Optional[str] = None,
    api_key: Optional[str] = None,
    model: Union[str, Model] = Model.KIMI,
    **kwargs
) -> str:
    """Simple one-shot chat completion.
    
    Args:
        prompt: The user's message.
        system_prompt: Optional system message to set the assistant's behavior.
        api_key: Optional API key. Uses environment variable if not provided.
        model: The model to use.
        **kwargs: Additional arguments to pass to chat_completion.
        
    Returns:
        The assistant's response as a string.
    """
    client = OpenRouterClient(api_key=api_key, model=model)
    
    messages = []
    if system_prompt:
        messages.append(Message(role="system", content=system_prompt))
    messages.append(Message(role="user", content=prompt))
    
    response = client.chat_completion(messages, **kwargs)
    return response["choices"][0]["message"]["content"]


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="OpenRouter API Client")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    # Chat command
    chat_parser = subparsers.add_parser("chat", help="Have a conversation with the AI")
    chat_parser.add_argument("-m", "--model", default=Model.KIMI, help="Model to use")
    chat_parser.add_argument("-s", "--system", help="System prompt")
    chat_parser.add_argument("-t", "--temperature", type=float, default=0.7, 
                            help="Sampling temperature")
    
    # List models command
    list_parser = subparsers.add_parser("list-models", help="List available models")
    
    # Get usage command
    usage_parser = subparsers.add_parser("usage", help="Get API usage information")
    
    args = parser.parse_args()
    
    try:
        client = OpenRouterClient(model=args.model if hasattr(args, 'model') else Model.KIMI)
        
        if args.command == "chat":
            messages = []
            if args.system:
                messages.append(Message(role="system", content=args.system))
            
            print("Chat with the AI. Type 'quit' to exit.")
            print("=" * 50)
            
            while True:
                try:
                    user_input = input("\nYou: ")
                    if user_input.lower() in ("quit", "exit", "q"):
                        break
                        
                    messages.append(Message(role="user", content=user_input))
                    
                    print("\nAI: ", end="", flush=True)
                    
                    # Stream the response
                    response = client.chat_completion(
                        messages=messages,
                        temperature=args.temperature,
                        stream=True
                    )
                    
                    full_response = ""
                    for chunk in response.iter_lines():
                        if chunk:
                            chunk_str = chunk.decode('utf-8')
                            if chunk_str.startswith('data: '):
                                chunk_data = chunk_str[6:]
                                if chunk_data == '[DONE]':
                                    break
                                try:
                                    data = json.loads(chunk_data)
                                    if 'choices' in data and data['choices']:
                                        delta = data['choices'][0].get('delta', {})
                                        if 'content' in delta:
                                            print(delta['content'], end='', flush=True)
                                            full_response += delta['content']
                                except json.JSONDecodeError:
                                    continue
                    
                    messages.append(Message(role="assistant", content=full_response))
                    print("\n" + "=" * 50)
                    
                except KeyboardInterrupt:
                    print("\nGoodbye!")
                    break
                    
        elif args.command == "list-models":
            models = client.list_models()
            print("Available models:")
            for model in models.get('data', []):
                print(f"- {model['id']} (context: {model.get('context_length', '?')} tokens)")
                
        elif args.command == "usage":
            usage = client.get_usage()
            print("API Usage:")
            print(f"- Total credits: {usage.get('credits', {}).get('total', 'N/A')}")
            print(f"- Used credits: {usage.get('credits', {}).get('used', 'N/A')}")
            print(f"- Remaining credits: {usage.get('credits', {}).get('remaining', 'N/A')}")
            
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
