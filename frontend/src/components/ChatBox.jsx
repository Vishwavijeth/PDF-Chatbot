import React, { useState } from 'react';
import axios from 'axios';

const ChatBox = () => {
    const [question, setQuestion] = useState('');
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);

    const handleSend = async () => {
        if (!question.trim()) return;

        const newMessages = [...messages, { role: 'user', content: question }];
        setMessages(newMessages);
        setQuestion('');
        setLoading(true);

        try {
            const response = await axios.post('http://localhost:8000/chat', { question });
            setMessages([...newMessages, { role: 'bot', content: response.data.answer }]);
        } catch (error) {
            console.error('Error sending message:', error);
            setMessages([...newMessages, { role: 'bot', content: 'Error getting response.' }]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="p-4 border rounded shadow-md bg-white mt-4 h-96 flex flex-col">
            <h2 className="text-xl font-bold mb-4">Chat</h2>
            <div className="flex-1 overflow-y-auto mb-4 border p-2 rounded bg-gray-50">
                {messages.map((msg, index) => (
                    <div key={index} className={`mb-2 ${msg.role === 'user' ? 'text-right' : 'text-left'}`}>
                        <span className={`inline-block p-2 rounded ${msg.role === 'user' ? 'bg-blue-100' : 'bg-gray-200'}`}>
                            {msg.content}
                        </span>
                    </div>
                ))}
                {loading && <div className="text-gray-500 italic">Thinking...</div>}
            </div>
            <div className="flex">
                <input
                    type="text"
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && handleSend()}
                    placeholder="Ask a question..."
                    className="flex-1 border p-2 rounded-l"
                />
                <button
                    onClick={handleSend}
                    disabled={loading}
                    className="bg-green-500 text-white px-4 py-2 rounded-r hover:bg-green-600 disabled:bg-gray-400"
                >
                    Send
                </button>
            </div>
        </div>
    );
};

export default ChatBox;
