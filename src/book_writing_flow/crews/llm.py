from crewai import BaseLLM
from typing import Any, Dict, List, Optional, Union
import requests
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process
import os
load_dotenv()

class CustomLLM(BaseLLM):
    def __init__(self, model: str, api_key: str, endpoint: str, temperature: Optional[float] = None):
        # IMPORTANT: Call super().__init__() with required parameters
        super().__init__(model=model, temperature=temperature)
        
        self.api_key = api_key
        self.endpoint = endpoint
        
    def call(
        self,
        messages: Union[str, List[Dict[str, str]]],
        tools: Optional[List[dict]] = None,
        callbacks: Optional[List[Any]] = None,
        available_functions: Optional[Dict[str, Any]] = None,
    ) -> Union[str, Any]:
        """Call the LLM with the given messages."""
        # Convert string to message format if needed
        if isinstance(messages, str):
            messages = [{"role": "user", "content": messages}]
        
        # Prepare request
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
        }
        
        # Add tools if provided and supported
        if tools and self.supports_function_calling():
            payload["tools"] = tools
        
        # Make API call
        response = requests.post(
            self.endpoint,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            },
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        
        result = response.json()
        return result["choices"][0]["message"]["content"]
        
    def supports_function_calling(self) -> bool:
        """Override if your LLM supports function calling."""
        return True  # Change to False if your LLM doesn't support tools
        
    def get_context_window_size(self) -> int:
        """Return the context window size of your LLM."""
        return 1310000  # Adjust based on your model's actual context window
    


model = "databricks-meta-llama-3-3-70b-instruct"
endpoint = f"https://cust-e2-us-west-2.cloud.databricks.com/serving-endpoints/{model}/invocations"
llm = CustomLLM(model=model, api_key=os.getenv("DATABRICKS_TOKEN"), endpoint=endpoint,temperature=0.0)



# senior_technical_writer = Agent(

#     role="Senior Technical Writer",
    
#     goal="""Craft clear, engaging, and well-structured
#             technical content based on research findings""",
    
#     backstory="""You are an experienced technical writer
#                  with expertise in simplifying complex
#                  concepts, structuring content for readability,
#                  and ensuring accuracy in documentation.""",
                 
#     verbose=True  # Enable logging for debugging
# )

# writing_task = Task(
#     description="""Write a well-structured, engaging,
#                    and technically accurate article
#                    on {topic}.""",
    
#     agent=senior_technical_writer, 
    
    
#     expected_output="""A polished, detailed, and easy-to-read
#                        article on the given topic with a Title and summary at the end""",
# )



# # @title 🚀 Get your crew to work!
# def main():
#     # Instantiate your crew with a sequential process
#     crew = Crew(
#     agents=[senior_technical_writer],
#     tasks=[writing_task],
#     llm=llm
#     )

#     inputs = {
#     "topic": "Dangerous Trump"
#     }

#     result = crew.kickoff(inputs=inputs)
#     print("\n\n########################")
#     print("## Here is your custom crew run result:")
#     print("########################\n")
#     print(result)

#     return result

# if __name__ == "__main__":
#   result = main()

