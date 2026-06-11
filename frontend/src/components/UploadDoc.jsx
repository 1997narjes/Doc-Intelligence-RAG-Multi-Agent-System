import { useState } from "react"

export default function UploadDoc() {
  const [status, setStatus] = useState("")
  const [uploading, setUploading] = useState(false)

  const handleUpload = async (e) => {
    const file = e.target.files[0]
    if (!file) return

    setUploading(true)
    setStatus("⏳ Ingestion en cours...")

    const formData = new FormData()
    formData.append("file", file)

    try {
      const res = await fetch("http://127.0.0.1:8000/ingest", {
        method: "POST",
        body: formData
      })
      const data = await res.json()


      setStatus(`${data.filename} — ${data.chunks_created} chunks créés`)
    } catch {
      setStatus("❌ Erreur upload")
    }
    setUploading(false)
  }

  return (
    <div style={styles.box}>
      <h3 style={styles.title}>📤 Ajouter un document</h3>
      <input
        type="file"
        accept=".pdf,.docx"
        onChange={handleUpload}
        disabled={uploading}
        style={styles.input}
      />
      {status && <p style={styles.status}>{status}</p>}
    </div>
  )
}

const styles = {
  box: {
    background: "#f7fafc",
    border: "2px dashed #cbd5e0",
    borderRadius: "8px",
    padding: "20px",
    marginBottom: "20px",
    textAlign: "center"
  },
  title: { margin: "0 0 10px", color: "#4a5568" },
  input: { cursor: "pointer" },
  status: { color: "#48bb78", fontWeight: "bold" }
}