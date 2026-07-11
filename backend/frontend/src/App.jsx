import { useState, useEffect, useRef } from "react";
import "./App.css";

function App() {

  const [query, setQuery] = useState("");
  const [messages, setMessages] = useState([]);
  const [history, setHistory] = useState([]);
  const [chatLoading, setChatLoading] = useState(false);
  const [file, setFile] = useState(null);
  const chatEndRef = useRef(null);

  useEffect(() => {
    const saved = JSON.parse(localStorage.getItem("history")) || [];
    setHistory(saved);
  }, []);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages]);

  const handleChat = async () => {

    if (!query.trim()) return;

    const updatedHistory = [
      query,
      ...history.filter((item) => item !== query),
    ].slice(0, 10);

    setHistory(updatedHistory);

    localStorage.setItem(
      "history",
      JSON.stringify(updatedHistory)
    );

    const userMessage = {
      sender: "user",
      text: query,
    };

    setMessages((prev) => [...prev, userMessage]);

    setChatLoading(true);

    try {

      const response = await fetch(
        "http://127.0.0.1:8000/chat",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            query: query,
          }),
        }
      );

      const data = await response.json();

      setMessages((prev) => [
        ...prev,
        {
          sender: "ai",
          text: data.answer,
          source: data.source,
        },
      ]);

    } catch (err) {

      setMessages((prev) => [
        ...prev,
        {
          sender: "ai",
          text: "Backend not connected.",
          source: "System",
        },
      ]);

    }

    setQuery("");
    setChatLoading(false);

  };

  const handleUpload = async () => {

  if (!file) {
    alert("Please select a JSON file");
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  try {

    const response = await fetch(
      "http://127.0.0.1:8000/upload",
      {
        method: "POST",
        body: formData,
      }
    );

    const data = await response.json();

    alert(data.message);

  } catch (err) {

    console.error(err);
    alert("Upload Failed");

  }

};
const copyMessage = (text) => {
  navigator.clipboard.writeText(text);
  alert("Copied!");
};

  const newChat = () => {
    setMessages([]);
    setQuery("");
  };
  return (
  <div className="app">

    <aside className="sidebar">

      <h2>ARTEM</h2>

      <button
        className="new-chat"
        onClick={newChat}
      >
        + New Chat
      </button>

      <h3>Recent Searches</h3>

      <div className="history">

        {history.map((item, index) => (

          <div
            key={index}
            className="history-item"
            onClick={() => setQuery(item)}
          >
            🔍 {item}
          </div>

        ))}

      </div>

    </aside>

    <main className="chat-page">
      <div className="topbar">

      <div>
      <h2>ARTEM AI Assistant</h2>
      <p>Hybrid Event Retrieval + LLM</p>
      </div>

      <div className="status">
        🟢 Online
      </div>

      </div>
      <div className="upload-box">

  <input
    type="file"
    accept=".json"
    onChange={(e)=>setFile(e.target.files[0])}
  />

  <button onClick={handleUpload}>
      Upload Dataset
  </button>

</div>
      <div className="chat-box">

        {messages.length === 0 && (

          <div className="welcome">

            <h1>ARTEM AI Assistant</h1>

            <p>
              Ask anything about your events or any general question.
            </p>
            <div className="suggestions">

  <button
    onClick={() => setQuery("Where did Alice meet Bob?")}
  >
    📍 Where did Alice meet Bob?
  </button>

  <button
    onClick={() => setQuery("Show all events of Alice")}
  >
    👤 Show all events of Alice
  </button>

  <button
    onClick={() => setQuery("When was the ARTEM project completed?")}
  >
    📅 ARTEM Project
  </button>

  <button
    onClick={() => setQuery("Who is the President of India?")}
  >
    🌍 General Question
  </button>

</div>

          </div>

        )}

        {messages.map((msg, index) => (

          <div
            key={index}
            className={
              msg.sender === "user"
                ? "user-message"
                : "ai-message"
            }
          >

            <div className="message-header">

  {msg.sender === "user" ? (
    <span className="user-badge">
      👤 You
    </span>
  ) : (
    <span
      className={
        msg.source === "ARTEM"
          ? "artem-badge"
          : "groq-badge"
      }
    >
      {msg.source === "ARTEM"
        ? "🟢 ARTEM"
        : "🧠 Groq"}
    </span>
  )}

</div>
  <div className="message-body">

  {msg.source === "ARTEM" ? (

    msg.text.split("\n").map((line, index) => (

      line.trim() && (

        <div
          key={index}
          className="event-line"
        >
          {line}
        </div>

      )

    ))

  ) : (

    msg.text

  )}

</div>
{msg.sender === "ai" && (
  <button
    className="copy-btn"
    onClick={() => copyMessage(msg.text)}
  >
    📋 Copy
  </button>
)}

          </div>

        ))}

        {chatLoading && (

          <div className="ai-message">

            <div className="message-header">
              🤖 Thinking...
            </div>

            <div className="message-body">
              Please wait...
            </div>

          </div>

        )}

        <div ref={chatEndRef}></div>

      </div>

      <div className="input-area">

        <input
          type="text"
          placeholder="Ask anything..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") {
              handleChat();
            }
          }}
        />

        <button
          onClick={handleChat}
        >
          {chatLoading ? "Thinking..." : "Send"}
        </button>

      </div>

    </main>

  </div>
);
}
export default App;