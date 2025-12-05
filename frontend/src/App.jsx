import React, { useState } from 'react';
import FileUpload from './components/FileUpload';
import ChatBox from './components/ChatBox';
import './App.css';

function App() {
  const [isUploaded, setIsUploaded] = useState(false);

  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-3xl font-bold text-center mb-8 text-blue-600">PDF Chatbot</h1>
        <FileUpload onUploadSuccess={() => setIsUploaded(true)} />
        {isUploaded && <ChatBox />}
      </div>
    </div>
  );
}

export default App;
