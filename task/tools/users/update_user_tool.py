from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import UserUpdate
from task.tools.users.user_client import UserClient


class UpdateUserTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "update_user"

    @property
    def description(self) -> str:
        return "Update user"

    @property
    def input_schema(self) -> dict[str, Any]:
        """Return OpenAI-compatible function schema."""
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
                            "description": "The unique ID of the user to update."
                        },
                        "new_info": UserUpdate.model_json_schema()
                    },
                    "required": ["id", "new_info"]
                }
            }
        }


    def execute(self, arguments: dict[str, Any]) -> str:
        user_id = arguments["id"]
        user_new_info  = arguments["new_info"]
        user_update_request = UserUpdate.model_validate(user_new_info)
        user_client = UserClient()
        try:
            deleted_user = user_client.update_user(user_id, user_update_request)
            return deleted_user
        except Exception as e:
            return f"Error while updating user: {str(e)}"