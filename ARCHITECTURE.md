# HRM-Gemini AI Frontend Architecture

This document outlines the architecture of the HRM-Gemini Cognitive Interface, a web application built with React and TypeScript.

## 1. Core Technologies

-   **React**: A JavaScript library for building user interfaces. The application uses functional components and hooks (`useState`, `useEffect`, `useCallback`).
-   **TypeScript**: A typed superset of JavaScript that enhances code quality and maintainability.
-   **@google/genai**: The official Google GenAI SDK for interacting with the Gemini API.
-   **Tailwind CSS**: A utility-first CSS framework for rapid UI development.

## 2. Project Structure

The codebase is organized into logical directories and files:

-   `index.html`: The root HTML file that loads the application and necessary scripts via an import map.
-   `index.tsx`: The main entry point for the React application, where the root component (`App`) is rendered.
-   `App.tsx`: The top-level component that manages the overall application state, including chat messages and the current cognitive trace.
-   `types.ts`: Contains all TypeScript interface definitions (`Message`, `CognitiveTrace`, etc.), providing a single source of truth for data structures.
-   `/components`: Holds all reusable UI components.
    -   `ChatWindow.tsx`: Manages the display of messages and the user input form.
    -   `CognitiveTracePanel.tsx`: Visualizes the step-by-step cognitive process for each AI response.
    -   `icons.tsx`: A collection of SVG icons used throughout the UI.
-   `/services`: Contains the core business logic, decoupled from the UI.
    -   `cognitiveService.ts`: The heart of the application. It orchestrates the simulated cognitive pipeline and handles communication with the Gemini API.

## 3. Data Flow

The application follows a unidirectional data flow, which makes state management predictable.

1.  **User Action**: The user submits a message through the `ChatWindow` component. This triggers the `onSendMessage` callback function passed down from `App.tsx`.
2.  **State Update**: `App.tsx` updates its state to include the new user message and sets a loading indicator.
3.  **Service Call**: `App.tsx` calls the `runCognitivePipeline` function from `cognitiveService.ts`, passing the user's input and the conversation history.
4.  **Cognitive Pipeline Execution**:
    -   A `ThoughtContext` object is created to track the state of the AI's "thought".
    -   The input is processed sequentially by simulated brain functions (`runThalamus`, `runAmygdala`, etc.). Each function enriches the `ThoughtContext`.
    -   `runPrefrontalCortex` constructs a final prompt and calls the Gemini API using `ai.models.generateContent`.
5.  **API Response**: The service awaits the response from the Gemini API.
6.  **Return Value**: The service returns the final AI-generated response string and a detailed `CognitiveTrace` object.
7.  **State Update (Final)**: `App.tsx` receives the response and trace. It updates its state again:
    -   Adds the assistant's message to the chat history.
    -   Sets the `currentTrace` to the new trace object.
    -   Disables the loading indicator.
8.  **UI Re-render**: React re-renders the affected components (`ChatWindow` and `CognitiveTracePanel`) to display the new message and the detailed cognitive trace.

## 4. State Management

-   **Local Component State**: State is managed primarily within the `App.tsx` component using `useState` hooks.
-   **State Variables**:
    -   `messages`: An array of `Message` objects representing the chat history.
    -   `isLoading`: A boolean to indicate when the AI is processing a response.
    -   `currentTrace`: A `CognitiveTrace` object (or null) holding the data for the visualization panel.
-   **Props Drilling**: State and callbacks are passed down to child components (`ChatWindow`, `CognitiveTracePanel`) via props. Given the application's current scope, this is a simple and effective approach.

## 5. Gemini API Integration

-   **Initialization**: The `@google/genai` client is instantiated once in `cognitiveService.ts`, using an API key from `process.env.API_KEY`.
-   **API Call**: The `runPrefrontalCortex` function uses `ai.models.generateContent` to send a prompt to the `gemini-2.5-flash` model.
-   **System Instruction**: The service leverages the `systemInstruction` configuration parameter in the API call to provide high-level guidance to the model, separating it from the main user prompt for better performance and clarity.
-   **Error Handling**: The main `handleSendMessage` function in `App.tsx` includes a `try...catch` block to gracefully handle potential errors from the API or cognitive pipeline, displaying an error message to the user.
