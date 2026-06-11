import { useState } from "react"
import UploadDoc from "./components/UploadDoc"
import ChatBox from "./components/ChatBox"

export default function App() {
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)

  const sendQuestion = async (question) => {
    setMessages(prev => [...prev, { role: "user", text: question }])
    setLoading(true)
    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question })
      })
      const data = await res.json()
      setMessages(prev => [...prev, {
        role: "assistant",
        text: data.answer,
        sources: data.sources
      }])
    } catch (e) {
      setMessages(prev => [...prev, {
        role: "assistant",
        text: "❌ Erreur de connexion à l'API",
        sources: []
      }])
    }
    setLoading(false)
  }

  return (
    <div style={styles.app}>
      <h1 style={styles.title}>📄 Doc Intelligence</h1>
      <UploadDoc />
      <ChatBox
        messages={messages}
        onSend={sendQuestion}
        loading={loading}
      />
    </div>
  )
}

const styles = {
  app: {
    maxWidth: "800px",
    margin: "0 auto",
    padding: "20px",
    fontFamily: "sans-serif"
  },
  title: {
    textAlign: "center",
    color: "#2d3748"
  }
}