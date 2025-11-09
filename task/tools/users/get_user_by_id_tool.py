from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.user_client import UserClient


class GetUserByIdTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "get_user_by_id"

    @property
    def description(self) -> str:
        return 'Get a user by ID'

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
                        "id": {
                            "type": "integer",
                            "description": "The unique numeric ID of the user to retrieve."
                        }
                    },
                    "required": ["id"]
                },
            },
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        user_id = arguments["id"]
        user_client = UserClient()
        try:
            retrieved_user = user_client.get_user(user_id)
            return retrieved_user
        except Exception as e:
            return f"Error while retrieving user by id: {str(e)}"
        #TODO:
        # 1. Get int `id` from arguments
        # 2. Call user_client get_user and return its results
        # 3. Optional: You can wrap it with `try-except` and return error as string `f"Error while retrieving user by id: {str(e)}"`
