import json
import requests
from typing import Any

from task.tools.base import BaseTool


class WebSearchTool(BaseTool):

    def __init__(self, open_ai_api_key: str):
        self.__api_key = open_ai_api_key
        self.__endpoint = "https://api.openai.com/v1/chat/completions"

    @property
    def name(self) -> str:
        return "web_search_tool"

    @property
    def description(self) -> str:
        return "Tool for WEB searching."

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": {
                    "type": "object",
                    "properties": {
                        "request": {
                            "type": "string",
                            "description": "The search query or question to search for on the web"
                        }
                    },
                    "required": ["request"]
                }
            }
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        if isinstance(arguments, str):
            arguments = json.loads(arguments)

        headers = {
            "Authorization": f"Bearer {self.__api_key}",
            "Content-Type": "application/json"
        }

        request_data = {
            "model": "gpt-4o",
            "messages": [{"role": "user", "content": str(arguments["request"])}],
            "tools": [{
                "type": "function",
                "function": {
                    "name": "google_search",
                    "description": "Grounding with Google Search",
                    "configuration": {}
                }
            }],
            "temperature": 0
        }

        response = requests.post(self.__endpoint, headers=headers, json=request_data)
        if response.status_code == 200:
            data = response.json()
            return data["choices"][0]["message"]["content"]
        else:
            return f"Error: {response.status_code} {response.text}"
