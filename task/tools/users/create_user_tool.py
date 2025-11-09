from typing import Any

from task.tools.users.base import BaseUserServiceTool
from task.tools.users.models.user_info import UserCreate
from task.tools.users.user_client import UserClient


class CreateUserTool(BaseUserServiceTool):

    @property
    def name(self) -> str:
        return "add_user"

    @property
    def description(self) -> str:
        return "Add a user"

    @property
    def input_schema(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": UserCreate.model_json_schema(),
            },
        }

    def execute(self, arguments: dict[str, Any]) -> str:
        user_create_request = UserCreate.model_validate(arguments)
        user_client = UserClient()
        try:
            created_user = user_client.add_user(user_create_request)
            return created_user
        except Exception as e:
            return f"Error while creating a new user: {str(e)}"

