import json
from typing import Any

import requests

from task.models.message import Message
from task.models.role import Role
from task.tools.base import BaseTool


class OpenAIClient:

    def __init__(self, model: str, api_key: str, tools: list[BaseTool] | None = None):
        if not api_key:
            raise ValueError('API key is required')
        self._api_key = api_key
        self._endpoint = "https://api.openai.com/v1/chat/completions"
        self._model = model
        self._tools_dict = {tool.name: tool for tool in tools}
        self._tool_schemas = [tool.input_schema for tool in tools]
        print(self._tool_schemas)


    def get_completion(self, messages: list[Message], print_request: bool = True) -> Message:
        headers = {"Authorization": f"Bearer {self._api_key}", "Content-Type": "application/json"}
        request_data = {
            "model": self._model,
            "messages": [msg.to_dict() for msg in messages],
            "tools": self._tool_schemas,
        }
        response = requests.post(self._endpoint, json=request_data, headers=headers)
        if response.status_code == 200:
            data = response.json()
            choice = data["choices"][0]
            print(choice)
            message_data = choice["message"]
            content = message_data["content"]
            tool_calls = message_data.get("tool_calls")
            ai_response = Message(role=Role.AI, content=content, tool_calls=tool_calls)
            if choice["finish_reason"] == "tool_calls":
                tool_messages = self._process_tool_calls(tool_calls)
                messages.extend(tool_messages)
                return self.get_completion(messages, print_request=print_request)
            else:
                return ai_response
        else:
            print(response)
            print(response.content)

    def _process_tool_calls(self, tool_calls: list[dict[str, Any]]) -> list[Message]:
        tool_messages = []
        for tool_call in tool_calls:
            tool_call_id = tool_call["id"]
            function = tool_call["function"]
            function_name = function["name"]
            arguments = function["arguments"]
            tool_execution_result = self._call_tool(function_name, json.loads(arguments))
            tool_messages.append(Message(role=Role.USER, name=function_name,
                                         tool_call_id=tool_call_id, content=tool_execution_result))
            print(f"FUNCTION '{function_name}'\n{tool_execution_result}\n{'-'*50}")
        return tool_messages

    def _call_tool(self, function_name: str, arguments: dict[str, Any]) -> str:
        if function_name in self._tools_dict:
            tool = self._tools_dict[function_name]
            return tool.execute(arguments)
        else:
            return f"Unknown function: {function_name}"

