from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.user_client import UserClient


class DeleteUserTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "delete_user"

    @property
    def description(self) -> str:
        return "Delete a user by ID"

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
                            "description": "The unique numeric ID of the user to delete"
                        }
                    },
                    "required": ["id"]
                }
            }
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        user_id = arguments["id"]
        user_client = UserClient()
        try:
            deleted_user = user_client.delete_user(user_id)
            return deleted_user
        except Exception as e:
            return f"Error while deleting user by id: {str(e)}"