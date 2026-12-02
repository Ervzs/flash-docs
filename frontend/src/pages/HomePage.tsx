import { useEffect, useState } from "react"
import { Link } from "react-router-dom"
import { Button } from "@/components/ui/button"
import { getDocuments, uploadDocument, deleteDocument } from "@/api"
import type { Doc } from "@/types"

export default function HomePage() {
  const [documents, setDocuments] = useState<Doc[]>([])
  const [file, setFile] = useState<File | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")

  useEffect(() => {
    getDocuments().then(setDocuments)
  }, [])

  const handleUpload = async () => {
    if (!file) return
    setLoading(true)
    setError("")
    try {
      const doc = await uploadDocument(file)
      setDocuments((prev) => [...prev, doc])
    } catch {
      setError("Upload failed. Check the Django terminal.")
    } finally {
      setLoading(false)
    }
  }

  const handleDeleteDocument = async (id: number) => {
    await deleteDocument(id);
    setDocuments((prev) => prev.filter((item) => item.id !== id));
  };

  return (
    <div className="mx-auto max-w-xl space-y-6 p-8">
      <h1 className="text-2xl font-bold">Flashcard Generator</h1>

      <div className="flex items-center gap-4">
        <input
          type="file"
          accept=".pdf, .md"
          onChange={(e) => setFile(e.target.files?.[0] ?? null)}
        />
        <Button onClick={handleUpload} disabled={!file || loading}>
          {loading ? "Generating..." : "Generate flashcards"}
        </Button>
      </div>
      {error && <p className="text-red-600">{error}</p>}

      <ul className="space-y-2">
        {documents.map((doc) => (
          <li key={doc.id} className="flex items-center justify-between gap-4">
            <Link className="underline" to={`/documents/${doc.id}`}>
              {doc.title}
            </Link>
            <button
              type="button"
              onClick={() => handleDeleteDocument(doc.id)}>
              Delete
            </button>
          </li>
        ))}
      </ul>
    </div>
  )
}