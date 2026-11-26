import { useEffect, useState } from "react"
import { Link, useParams } from "react-router-dom"
import {
  Carousel,
  CarouselContent,
  CarouselItem,
  CarouselNext,
  CarouselPrevious,
} from "@/components/ui/carousel"
import FlipCard from "@/components/FlipCard"
import { getDocument } from "@/api"
import type { Doc } from "@/types"

export default function StudyPage() {
  const { id } = useParams()
  const [doc, setDoc] = useState<Doc | null>(null)

  useEffect(() => {
    if (id) getDocument(id).then(setDoc)
  }, [id])

  if (!doc) return <p className="p-8">Loading...</p>

  return (
    <div className="mx-auto max-w-xl p-8">
      <Link className="underline" to="/">
        Back
      </Link>
      <h1 className="my-4 text-xl font-bold">{doc.title}</h1>
      <div className="px-12">
        <Carousel opts={{ loop: true }}>
          <CarouselContent>
            {doc.flashcard_set.map((card, index) => (
              <CarouselItem key={card.id}>
                <FlipCard card={card} number={index+1}/>
              </CarouselItem>
            ))}
          </CarouselContent>
          <CarouselPrevious />
          <CarouselNext />
        </Carousel>
      </div>
    </div>
  )
}