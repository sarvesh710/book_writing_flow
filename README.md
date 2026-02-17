# Book Writing Flow

Welcome to the Book Writing Flow project, powered by [crewAI](https://crewai.com). This project uses a multi-agent AI system to automatically generate structured books on any topic, leveraging the powerful and flexible framework provided by crewAI. Agents collaborate to first create an outline, then write chapters in parallel.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```

### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**

- Modify `src/book_writing_flow/config/agents.yaml` to define your agents
- Modify `src/book_writing_flow/config/tasks.yaml` to define your tasks
- Modify `src/book_writing_flow/crew.py` to add your own logic, tools and specific args
- Modify `src/book_writing_flow/main.py` to add custom inputs for your agents and tasks

## Running the Project

To kickstart your flow and begin execution, run this from the root folder of your project:

```bash
crewai run
```

This command initializes the book_writing_flow Flow as defined in your configuration.

This will run the flow and generate a book in markdown format in the project directory.

## Understanding the Flow

The Book Writing Flow uses two specialized crews working in sequence:

1. **Outline Crew** — Analyzes the given topic and generates a structured book outline with chapter titles
2. **Writer Crew** — Takes each chapter title and writes the full chapter content, running in parallel via `asyncio` for faster generation

The flow is defined in `src/book_writing_flow/main.py`. Agent roles and tasks are configured in `config/agents.yaml` and `config/tasks.yaml` within each crew's directory.

## Support

For support, questions, or feedback regarding the Book Writing Flow project or crewAI.

- Visit our [documentation](https://docs.crewai.com)
- Reach out to us through our [GitHub repository](https://github.com/joaomdmoura/crewai)
- [Join our Discord](https://discord.com/invite/X4JWnZnxPb)
- [Chat with our docs](https://chatg.pt/DWjSBZn)

Let's create wonders together with the power and simplicity of crewAI.
