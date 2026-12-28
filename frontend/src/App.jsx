
import { useState } from "react";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const askQuestion = async (e) => {
    e.preventDefault();

    if (!question.trim() || loading) return;

    const userQuestion = question.trim();

    setMessages((prev) => [
      ...prev,
      { role: "user", content: userQuestion },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch("http://localhost:8000/ask", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question: userQuestion }),
      });

      if (!response.ok) {
        throw new Error("Unable to get an answer from the server.");
      }

      const data = await response.json();

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data.answer,
          sources: data.sources || [],
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: error.message || "Something went wrong.",
          sources: [],
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <aside className="sidebar">
        <div className="brand">
          <span className="brand-icon">F</span>
          <h2>FinAssist</h2>
        </div>

        <button
          className="new-chat"
          onClick={() => setMessages([])}
        >
          + New Conversation
        </button>

        <div className="sidebar-info">
          <h4>AI Financial Assistant</h4>
          <p>
            Ask questions about your financial documents
            and get answers grounded in their content.
          </p>
        </div>

        <div className="sidebar-footer">
          Powered by RAG + Gemini
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div>
            <h3>Customer Support Assistant</h3>
            <p>Financial Document Intelligence</p>
          </div>
          <span className="status">● Online</span>
        </header>

        <section className="chat-area">
          {messages.length === 0 ? (
            <div className="welcome">
              <div className="welcome-icon">✦</div>
              <h1>How can I help you today?</h1>
              <p>
                Ask questions about your financial policies,
                loans, charges, and other uploaded documents.
              </p>

              <div className="suggestions">
                {[
                    "What are the FD interest rates for regular and senior citizens?",
  "What is the penalty for premature FD withdrawal?",
  "What are the TDS rules for senior citizens?",
  "What is the minimum SIP investment amount?",
  "How can I purchase and redeem digital gold?",
  "What is the instant redemption limit for liquid funds?"
                ].map((item) => (
                  <button
                    key={item}
                    onClick={() => setQuestion(item)}
                  >
                    {item} →
                  </button>
                ))}
              </div>
            </div>
          ) : (
            <div className="messages">
              {messages.map((message, index) => (
                <div
                  key={index}
                  className={`message ${message.role}`}
                >
                  <div className="avatar">
                    {message.role === "user" ? "U" : "F"}
                  </div>

                  <div className="message-body">
                    <strong>
                      {message.role === "user"
                        ? "You"
                        : "FinAssist"}
                    </strong>

                    <p>{message.content}</p>

                    {message.sources?.length > 0 && (
                      <div className="sources">
                        <strong>Sources</strong>

                        {message.sources.map((source, i) => (
                          <div key={i} className="source-item">
                            📄 {source.source?.split(/[\\/]/).pop()}
                            {source.page != null &&
                              ` — Page ${Number(source.page) + 1}`}
                          </div>
                        ))}
                      </div>
                    )}
                  </div>
                </div>
              ))}

              {loading && (
                <div className="loading">
                  <span className="spinner"></span>
                  Searching documents and generating answer...
                </div>
              )}
            </div>
          )}
        </section>

        <form className="input-area" onSubmit={askQuestion}>
          <input
            type="text"
            placeholder="Ask a question about your financial documents..."
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            disabled={loading}
          />

          <button
            type="submit"
            disabled={!question.trim() || loading}
          >
            {loading ? "..." : "Send ↑"}
          </button>
        </form>

        <footer className="disclaimer">
          AI-generated responses are based on retrieved documents.
          Always verify important financial information.
        </footer>
      </main>
    </div>
  );
}

export default App;
