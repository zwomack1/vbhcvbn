
import React, { useState, useCallback } from 'react';
import type { Message, CognitiveTrace } from './types';
import { runCognitivePipeline } from './services/cognitiveService';
import ChatWindow from './components/ChatWindow';
import CognitiveTracePanel from './components/CognitiveTracePanel';
import { BrainCircuitIcon } from './components/icons';

const App: React.FC = () => {
    const [messages, setMessages] = useState<Message[]>([
        { role: 'assistant', content: "Systems online. I am the HRM-Gemini AI. I am ready to assist you." }
    ]);
    const [isLoading, setIsLoading] = useState<boolean>(false);
    const [currentTrace, setCurrentTrace] = useState<CognitiveTrace | null>(null);

    const handleSendMessage = useCallback(async (userInput: string) => {
        if (!userInput.trim()) return;

        const newMessages: Message[] = [...messages, { role: 'user', content: userInput }];
        setMessages(newMessages);
        setIsLoading(true);
        setCurrentTrace(null);

        try {
            const result = await runCognitivePipeline(userInput, newMessages.slice(0, -1));
            
            setMessages(prev => [...prev, { role: 'assistant', content: result.response }]);
            setCurrentTrace(result.trace);

        } catch (error) {
            console.error("Error during cognitive pipeline execution:", error);
            const errorMessage = error instanceof Error ? error.message : "An unknown error occurred.";
            setMessages(prev => [...prev, { role: 'assistant', content: `Sorry, a critical error occurred in my cognitive functions: ${errorMessage}` }]);
        } finally {
            setIsLoading(false);
        }
    }, [messages]);

    return (
        <div className="flex h-screen w-full bg-gray-900 text-gray-100 font-sans">
            <main className="flex-1 flex flex-col h-screen">
                <header className="flex items-center p-4 border-b border-gray-700 bg-gray-800/50 shadow-md">
                     <BrainCircuitIcon className="w-8 h-8 text-cyan-400 mr-3" />
                     <h1 className="text-xl font-bold text-gray-50">HRM-Gemini Cognitive Interface</h1>
                </header>
                <div className="flex-1 overflow-hidden">
                     <ChatWindow messages={messages} isLoading={isLoading} onSendMessage={handleSendMessage} />
                </div>
            </main>
            <aside className="w-[450px] h-screen bg-gray-900/80 border-l border-gray-700/50 shadow-2xl flex flex-col">
                <CognitiveTracePanel trace={currentTrace} isLoading={isLoading} />
            </aside>
        </div>
    );
};

export default App;
