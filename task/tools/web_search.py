from typing import Any

import requests

from task.tools.base import BaseTool


class WebSearchTool(BaseTool):

    def __init__(self, open_ai_api_key: str):
        self.__api_key = f"Bearer {open_ai_api_key}"
        self.__endpoint = "https://api.openai.com/v1/chat/completions"

    # Sample of tool config:
    # {
    #     "type": "function",
    #     "function": {
    #         "name": "web_search_tool",
    #         "description": "Tool for WEB searching.",
    #         "parameters": {
    #             "type": "object",
    #             "properties": {
    #                 "request": {
    #                     "type": "string",
    #                     "description": "The search query or question to search for on the web"
    #                 }
    #             },
    #             "required": [
    #                 "request"
    #             ]
    #         }
    #     }
    # }

    @property
    def name(self) -> str:
        return "web_search_tool"

    @property
    def description(self) -> str:
        return "The search query or question to search for on the web"

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "object",
            "properties": {
                "request": {
                    "type": "string",
                    "description": "The search query or question to search for on the web"
                }
            },
            "required": ["request"]
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        headers = {"Authorization": f"Bearer {self.__api_key}", "Content-Type": "application/json"}
        request_data = {
            "model": "gpt-4o-search-preview",
            "messages": [{"role": "user", "content": str(arguments["request"])}],
            "tools": [{"type": "static_function",
                       "static_function": {"name": "google_search", "description": "Grounding with Google Search",
                                           "configuration": {}}}],
            "temperature": 0
        }
        response = requests.post(self.__endpoint, headers=headers, json=request_data)
        if response.status_code == 200:
            data = response.json()
            message = data["choices"][0]["message"]["content"]
            return message
        else:
            return f"Error: {response.status_code} {response.text}"
        #TODO:
        # https://platform.openai.com/docs/guides/tools-web-search?api-mode=chat
        # 2. Create `request_data` dict with:
        #    - "model": "gpt-4o-search-preview"
        #    - "messages": [{"role": "user", "content": str(arguments["request"])}]
        #    - "tools": [{"type": "static_function", "static_function": {"name": "google_search", "description": "Grounding with Google Search","configuration": {}}}]
        #    - "temperature": 0
        # 3. Make POST call with `requests` lib: `url=self.__endpoint, headers=headers, json=request_dat`
        # 4. Check if response status is 200 and if yes then return message content, otherwise return `f"Error: {response.status_code} {response.text}"`
