# HRM-Gemini Cognitive Interface

This project is a web-based simulation of the HRM-Gemini AI's cognitive architecture. It provides a chat interface where user input is processed through a series of simulated neural components before interacting with the Google Gemini API to generate a thoughtful response. The application visualizes this entire "thought" process, offering a unique look into the AI's reasoning.

## 🚀 Key Features

- **🧠 Cognitive Simulation**: Models various brain components like the Thalamus, Amygdala, Hippocampus, Neocortex, and Prefrontal Cortex to process input.
- **💬 Interactive Chat**: A clean and responsive chat interface to communicate with the AI.
- **📊 Real-time Visualization**: The "Cognitive Trace" panel shows how the AI analyzes intent, sentiment, memories, and concepts to formulate a response strategy.
- **🤖 Powered by Gemini**: Utilizes the `gemini-2.5-flash` model via the `@google/genai` library for powerful and fast language generation.
- **💻 Modern Frontend**: Built with React, TypeScript, and Tailwind CSS for a modern and maintainable codebase.

## 🏗️ Architecture Overview

The application is a single-page application built with React.

```
/
├── components/         # Reusable React components
│   ├── ChatWindow.tsx
│   ├── CognitiveTracePanel.tsx
│   └── icons.tsx
├── services/           # Core application logic
│   └── cognitiveService.ts # The main cognitive pipeline
├── types.ts            # TypeScript type definitions
├── App.tsx             # Main application component
├── index.html          # Main HTML entry point
├── index.tsx           # React application root
└── metadata.json       # Application metadata
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for a more detailed breakdown.

## 🚀 Getting Started

This application is designed to run in a web environment that supports ES modules and provides the Gemini API key as an environment variable (`process.env.API_KEY`).

1.  **Dependencies**: The project uses `react` and `@google/genai`, which are loaded via an import map in `index.html`. No local installation is required to view the project.
2.  **API Key**: Ensure the Gemini `API_KEY` is available in the execution environment as `process.env.API_KEY`. The application will not function without it.
3.  **Running**: Open `index.html` in a compatible web server/environment.

## How It Works

1.  **User Input**: The user types a message in the `ChatWindow`.
2.  **Cognitive Pipeline**: The message is sent to the `runCognitivePipeline` function in `cognitiveService.ts`.
3.  **Simulation**: The input flows through simulated brain components:
    - **Thalamus**: Identifies the basic intent (e.g., Question, Statement).
    - **Amygdala**: Gauges the emotional sentiment.
    - **Hippocampus**: Retrieves relevant "memories" from the conversation history.
    - **Neocortex**: Abstracts features, patterns, and concepts from the input.
    - **Prefrontal Cortex**: Formulates a response strategy and constructs a detailed prompt for the LLM.
4.  **Gemini API Call**: The Prefrontal Cortex module makes an API call to `gemini-2.5-flash`.
5.  **Response**: The Gemini API's response is sent back to the user.
6.  **Trace Update**: The `CognitiveTracePanel` is updated with the full trace of the "thought" process, visualizing each step.
