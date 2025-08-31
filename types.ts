
export interface Message {
    role: 'user' | 'assistant';
    content: string;
}

export interface EmotionalState {
    sentiment: string;
    intensity: number;
    primary_emotion: string | null;
}

export interface ThoughtContext {
    raw_input: string;
    conversation_history: Message[];
    processed_input: string;
    emotional_state: EmotionalState;
    identified_intent: string | null;
    retrieved_memories: string[];
    response_strategy: string | null;
    final_prompt_for_llm: string | null;
    metadata: {
        [key: string]: any;
        neocortex_features?: string[];
        neocortex_patterns?: string[];
        neocortex_concepts?: string[];
        neocortex_understanding?: string;
    };
}

export interface CognitiveTrace {
    thalamus: { identified_intent: string | null };
    amygdala: { emotional_state: EmotionalState };
    hippocampus: { retrieved_memories: string[] };
    neocortex: {
        features: string[];
        patterns: string[];
        concepts: string[];
        understanding: string;
    };
    prefrontal_cortex: {
        strategy: string | null;
        final_prompt: string | null;
    };
}
