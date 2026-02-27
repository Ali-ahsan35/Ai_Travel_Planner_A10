import os
import requests
from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field


# SERPER TOOL - for web search

class SerperSearchInput(BaseModel):
    query: str = Field(description="The search query to look up on the web")


class SerperSearchTool(BaseTool):
    name: str = "web_search_tool"        # ✅
    description: str = (
        "Use this tool to search the web for real and up-to-date information "
        "about travel destinations, attractions, costs, and travel tips."
    )
    args_schema: Type[BaseModel] = SerperSearchInput

    def _run(self, query: str) -> str:
        api_key = os.getenv("SERPER_API_KEY")

        if not api_key:
            return "Error: SERPER_API_KEY not found in environment variables."

        url = "https://google.serper.dev/search"

        headers = {
            "X-API-KEY": api_key,
            "Content-Type": "application/json"
        }

        payload = {
            "q": query,
            "num": 5
        }

        try:
            response = requests.post(url, headers=headers, json=payload)
            response.raise_for_status()
            results = response.json()

            # Extract useful information from results
            output = []

            # Snippet results
            if "organic" in results:
                for item in results["organic"][:5]:
                    title = item.get("title", "")
                    snippet = item.get("snippet", "")
                    link = item.get("link", "")
                    output.append(f"Title: {title}\nSummary: {snippet}\nSource: {link}\n")

            if output:
                return "\n".join(output)
            else:
                return "No results found for this search query."

        except requests.exceptions.RequestException as e:
            return f"Search failed due to network error: {str(e)}"
        except Exception as e:
            return f"Unexpected error during search: {str(e)}"


# CALCULATOR TOOL - for budget calculations

class CalculatorInput(BaseModel):
    operation: str = Field(
        description="Simple math expression. Examples: '120*5' or '300+200+150'"
    )

class CalculatorTool(BaseTool):
    name: str = "calculator_tool"
    description: str = "Evaluates a math expression. Input must be a simple expression like '120*5'."
    args_schema: Type[BaseModel] = CalculatorInput

    def _run(self, operation: str) -> str:
        try:
            allowed_chars = set("0123456789+-*/(). ")
            if not all(c in allowed_chars for c in operation):
                return "Error: Invalid characters"
            result = eval(operation)
            return f"{operation} = {result}"
        except ZeroDivisionError:
            return "Error: Division by zero"
        except Exception as e:
            return f"Error: {str(e)}"
