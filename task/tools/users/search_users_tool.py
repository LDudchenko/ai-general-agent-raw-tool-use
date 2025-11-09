from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.user_client import UserClient


class SearchUsersTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "search_users"

    @property
    def description(self) -> str:
        return "Search users by name"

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
                        "name": {
                            "type": "string",
                            "description": "User's first name to search for (optional)."
                        },
                        "surname": {
                            "type": "string",
                            "description": "User's last name to search for (optional)."
                        },
                        "email": {
                            "type": "string",
                            "description": "User's email address to search for (optional)."
                        },
                        "gender": {
                            "type": "string",
                            "description": "User's gender to search for (optional, e.g., 'male' or 'female')."
                        }
                    },
                    "required": []
                },
            },
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        user_client = UserClient()
        try:
            search_result = user_client.search_users(**arguments)
            return search_result
        except Exception as e:
            return f"Error while searching users: {str(e)}"