import { useState, useRef, useEffect } from "react"

export default function ChatBox({ messages, onSend, loading }) {
  const [input, setInput] = useState("")
  const bottomRef = useRef(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages])

  const handleSend = () => {
    if (!input.trim() || loading) return
    onSend(input.trim())
    setInput("")
  }

  return (
    <div style={styles.container}>
      {/* Messages */}
      <div style={styles.messages}>
        {messages.length === 0 && (
          <p style={styles.placeholder}>
            💬 Posez une question sur vos documents...
          </p>
        )}
        {messages.map((msg, i) => (
          <div key={i} style={{
            ...styles.message,
            alignSelf: msg.role === "user" ? "flex-end" : "flex-start",
            background: msg.role === "user" ? "#4299e1" : "#edf2f7",
            color: msg.role === "user" ? "white" : "#2d3748"
          }}>
            <p style={{ margin: 0 }}>{msg.text}</p>
            {msg.sources?.length > 0 && (
              <div style={styles.sources}>
                <small>📚 Sources :</small>
                {msg.sources.map((s, j) => (
                  <small key={j} style={styles.source}>
                    📄 {s.file} p.{s.page}
                  </small>
                ))}
              </div>
            )}
          </div>
        ))}
        {loading && (
          <div style={{ ...styles.message, background: "#edf2f7" }}>
            <p style={{ margin: 0 }}>⏳ Analyse en cours...</p>
          </div>
        )}
        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div style={styles.inputRow}>
        <input
          style={styles.input}
          value={input}
          onChange={e => setInput(e.target.value)}
          onKeyDown={e => e.key === "Enter" && handleSend()}
          placeholder="Votre question..."
          disabled={loading}
        />
        <button
          style={styles.button}
          onClick={handleSend}
          disabled={loading}
        >
          Envoyer
        </button>
      </div>
    </div>
  )
}

const styles = {
  container: {
    border: "1px solid #e2e8f0",
    borderRadius: "8px",
    overflow: "hidden"
  },
  messages: {
    display: "flex",
    flexDirection: "column",
    gap: "10px",
    padding: "20px",
    minHeight: "400px",
    maxHeight: "500px",
    overflowY: "auto",
    background: "white"
  },
  placeholder: { color: "#a0aec0", textAlign: "center", margin: "auto" },
  message: {
    maxWidth: "75%",
    padding: "10px 14px",
    borderRadius: "12px",
    wordBreak: "break-word"
  },
  sources: {
    display: "flex",
    flexDirection: "column",
    marginTop: "8px",
    gap: "2px",
    opacity: 0.8
  },
  source: { display: "block" },
  inputRow: {
    display: "flex",
    borderTop: "1px solid #e2e8f0"
  },
  input: {
    flex: 1,
    padding: "14px",
    border: "none",
    outline: "none",
    fontSize: "14px"
  },
  button: {
    padding: "14px 24px",
    background: "#4299e1",
    color: "white",
    border: "none",
    cursor: "pointer",
    fontWeight: "bold",
    fontSize: "14px"
  }
}