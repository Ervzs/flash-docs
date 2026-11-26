import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import type { Flashcard } from "@/types"

export default function FlipCard({ card, number }: { card: Flashcard; number: number }) {
  const [flipped, setFlipped] = useState(false)

  return (
    <Card
      className={`cursor-pointer border-2 ${
        flipped
          ? "border-green-500 bg-green-50"
          : "border-blue-500 bg-blue-50"
      }`}
      onClick={() => setFlipped(!flipped)}
    >
      <CardHeader>
        <CardTitle>
          {flipped ? "Answer" : "Question"} #{number}
        </CardTitle>
      </CardHeader>
      <CardContent className="flex min-h-48 items-center justify-center text-center text-lg">
        {flipped ? card.answer : card.question}
      </CardContent>
    </Card>
  )
}