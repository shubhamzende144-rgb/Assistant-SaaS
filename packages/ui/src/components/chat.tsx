import React from 'react';
import { ChatMessage } from '@campus-ai/types';

export interface ChatContainerProps {
  messages: ChatMessage[];
  onSendMessage: (text: string) => void;
  isLoading?: boolean;
}

export const ChatContainer: React.FC<ChatContainerProps> = ({ messages, onSendMessage, isLoading }) => {
  const [input, setInput] = React.useState('');

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;
    onSendMessage(input);
    setInput('');
  };

  return (
    <div className="flex flex-col h-full border rounded-lg overflow-hidden bg-card">
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((msg) => (
          <div
            key={msg.id}
            className={`p-3 rounded-lg max-w-[80%] ${
              msg.role === 'user' ? 'ml-auto bg-primary text-primary-foreground' : 'bg-muted'
            }`}
          >
            <p className="text-sm">{msg.content}</p>
            {msg.citations && msg.citations.length > 0 && (
              <div className="mt-2 text-xs border-t pt-1 border-muted-foreground/20">
                <span className="font-semibold">Sources:</span>
                {msg.citations.map((c, i) => (
                  <span key={i} className="ml-1 underline cursor-pointer">
                    [{i + 1}] {c.documentTitle || 'Ref'}
                  </span>
                ))}
              </div>
            )}
          </div>
        ))}
      </div>
      <form onSubmit={handleSubmit} className="p-4 border-t flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask your campus assistant..."
          className="flex-1 px-3 py-2 border rounded-md text-sm bg-background"
          disabled={isLoading}
        />
        <button
          type="submit"
          className="px-4 py-2 bg-primary text-primary-foreground text-sm rounded-md font-medium"
          disabled={isLoading}
        >
          Send
        </button>
      </form>
    </div>
  );
};
