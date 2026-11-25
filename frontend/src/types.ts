export type Flashcard = {
  id: number
  question: string
  answer: string
}

export type Doc = {
  id: number
  title: string
  created_at: string
  flashcard_set: Flashcard[]
}