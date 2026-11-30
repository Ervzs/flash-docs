import axios from "axios"
import type { Doc } from "@/types"

const api = axios.create({ baseURL: "http://127.0.0.1:8000/api" })

export const getDocuments = () =>
  api.get<Doc[]>("/documents/").then((res) => res.data)

export const getDocument = (id: string) =>
  api.get<Doc>(`/documents/${id}/`).then((res) => res.data)

export const uploadDocument = (file: File) => {
  const formData = new FormData()
  formData.append("file", file)
  return api.post<Doc>("/documents/", formData).then((res) => res.data)
}

export const deleteDocument = (id: number) =>
  api.delete(`/documents/${id}/`).then((res) => res.data)