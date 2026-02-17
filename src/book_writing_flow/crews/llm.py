import os
from typing import Any, Optional, Union

import requests
from crewai import BaseLLM
from dotenv import load_dotenv

load_dotenv()


class CustomLLM(BaseLLM):
    def __init__(
        self,
        model: str,
        api_key: str,
        endpoint: str,
        temperature: Optional[float] = None,
    ):
        super().__init__(model=model, temperature=temperature)
        self.api_key = api_key
        self.endpoint = endpoint

    def call(
        self,
        messages: Union[str, list[dict[str, str]]],
        tools: Optional[list[dict]] = None,
        callbacks: Optional[list[Any]] = None,
        available_functions: Optional[dict[str, Any]] = None,
    ) -> Union[str, Any]:
        """Call the LLM with the given messages."""
        if isinstance(messages, str):
            messages = [{"role": "user", "content": messages}]

        payload: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
        }

        if tools and self.supports_function_calling():
            payload["tools"] = tools

        response = requests.post(
            self.endpoint,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            json=payload,
            timeout=120,
        )
        response.raise_for_status()

        result = response.json()
        return result["choices"][0]["message"]["content"]

    def supports_function_calling(self) -> bool:
        """Whether this LLM supports function calling."""
        return True

    def get_context_window_size(self) -> int:
        """Return the context window size."""
        return 131_000


MODEL = "databricks-meta-llama-3-3-70b-instruct"
ENDPOINT = (
    f"https://cust-e2-us-west-2.cloud.databricks.com"
    f"/serving-endpoints/{MODEL}/invocations"
)
llm = CustomLLM(
    model=MODEL,
    api_key=os.getenv("DATABRICKS_TOKEN"),
    endpoint=ENDPOINT,
    temperature=0.0,
)
