from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool
from pydantic import BaseModel

from crews.llm import llm


class Outline(BaseModel):
    """Outline of the book."""

    total_chapters: int
    titles: list[str]


@CrewBase
class OutlineCrew:
    """Outline Crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def research_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["research_agent"],  # type: ignore[index]
            tools=[SerperDevTool()],
            llm=llm,
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config["research_task"],  # type: ignore[index]
        )

    @agent
    def outline_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["outline_writer"],  # type: ignore[index]
            llm=llm,
        )

    @task
    def write_outline(self) -> Task:
        return Task(
            config=self.tasks_config["write_outline"],  # type: ignore[index]
            output_pydantic=Outline,
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Outline Crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
