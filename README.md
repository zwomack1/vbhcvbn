# HRM-Gemini: A Self-Modifying Cognitive AI

HRM-Gemini is a Python-based AI chatbot designed to simulate a human-like cognitive architecture. It processes user input through a series of simplified "brain" components, formulates a response strategy, and uses a powerful large language model (LLM) to generate natural and intelligent conversation.

A key feature of this project is its ability to perform **self-modification**. The AI can analyze user requests, generate a plan to modify its own source code, and execute that plan in a safe, test-driven environment.

## Core Architecture

The AI's "thought process" is orchestrated by a central `Brain` module that uses the following components:

-   **`Thalamus`**: Acts as the initial information gateway, performing a basic analysis of the user's intent (e.g., question, command, statement).
-   **`Amygdala`**: Gauges the emotional sentiment of the user's input (e.g., positive, negative, neutral).
-   **`HippocampalMemory`**: Provides a simple short-term memory by keeping track of the recent conversation history.
-   **`PrefrontalCortex`**: The executive control center. It integrates the information from all other components, constructs a detailed prompt for the LLM, and manages the conversation. It also houses the logic for self-modification.

## Self-Modification

The AI is equipped with a `Toolbox` of safe methods that allow it to interact with its own source code:
- `list_files()`
- `read_file()`
- `write_file()`
- `run_tests()`

When a user asks for a change that requires modifying the code, the `PrefrontalCortex` can generate a step-by-step plan of tool calls, execute it, and verify the outcome by running the test suite.

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.8+
- `pip` for installing packages

### 2. Installation
Clone the repository and install the required dependencies:
```bash
git clone <repository_url>
cd hrm-gemini
pip install -r requirements.txt
```

### 3. API Key Configuration
The chatbot requires an API key from OpenRouter to function.

1.  **Copy the example environment file:**
    ```bash
    cp .env.example .env.local
    ```
2.  **Get an OpenRouter API Key:**
    Go to [https://openrouter.ai/keys](https://openrouter.ai/keys) to get your free API key.

3.  **Edit `.env.local`:**
    Open the `.env.local` file and paste your API key into the `OPENROUTER_API_KEY` variable. You can also change the `OPENROUTER_MODEL` if you wish.

    ```ini
    OPENROUTER_API_KEY="sk-or-v1-..."
    OPENROUTER_MODEL="google/gemini-pro-1.5"
    ```

### 4. Running the Chatbot
Once the dependencies are installed and the API key is configured, you can run the chatbot from your terminal:

```bash
python3 hrm_console.py
```

You can then start chatting with the AI. To exit, type `exit` or `quit`.
