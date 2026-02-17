#!/usr/bin/env python
import asyncio

from dotenv import load_dotenv
from pydantic import BaseModel

from crewai.flow import Flow, listen, start

from book_writing_flow.crews.Outline_crew.outline_crew import OutlineCrew
from book_writing_flow.crews.Writer_crew.writer_crew import WriterCrew

load_dotenv()


class Chapter(BaseModel):
    title: str = ""
    content: str = ""


class BookState(BaseModel):
    topic: str = "Preparing for system design interview"
    total_chapters: int = 0
    titles: list[str] = []
    chapters: list[Chapter] = []


class BookFlow(Flow[BookState]):
    @start()
    def generate_outline(self):
        print("Generating outline...")
        outline = OutlineCrew().crew().kickoff(inputs={"topic": self.state.topic})

        # Collect the total number of chapters and titles of each chapter
        self.state.total_chapters = outline.pydantic.total_chapters
        self.state.titles = outline.pydantic.titles

    @listen(generate_outline)
    async def generate_chapters(self):
        print("Generating chapters...")
        tasks = []

        async def write_single_chapter(title: str):
            result = (
                WriterCrew()
                .crew()
                .kickoff(inputs={
                    "title": title,
                    "topic": self.state.topic,
                    "chapters": [ch.title for ch in self.state.chapters],
                })
            )
            return result.pydantic

        for title in self.state.titles:
            task = asyncio.create_task(write_single_chapter(title))
            tasks.append(task)

        chapters = await asyncio.gather(*tasks)
        print(f"Generated {len(chapters)} chapters")
        self.state.chapters.extend(chapters)

    @listen(generate_chapters)
    def save_book(self):
        print("Saving book...")
        with open("book1.md", "w") as f:
            for i, chapter in enumerate(self.state.chapters):
                f.write(f"# Chapter {i + 1}: {chapter.title}\n\n")
                f.write(f"{chapter.content}\n\n")


def kickoff():
    book_flow = BookFlow()
    book_flow.kickoff()


def plot():
    book_flow = BookFlow()
    book_flow.plot()


if __name__ == "__main__":
    kickoff()
