import os

from task.openai_client import OpenAIClient
from task.models.conversation import Conversation
from task.models.message import Message
from task.models.role import Role
from task.prompts import SYSTEM_PROMPT
from task.tools.users.create_user_tool import CreateUserTool
from task.tools.users.delete_user_tool import DeleteUserTool
from task.tools.users.get_user_by_id_tool import GetUserByIdTool
from task.tools.users.search_users_tool import SearchUsersTool
from task.tools.users.update_user_tool import UpdateUserTool
from task.tools.users.user_client import UserClient
from task.tools.web_search import WebSearchTool

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

def main():
    user_client = UserClient()
    open_ai_client = OpenAIClient(model="gpt-4o", api_key=OPENAI_API_KEY, tools=[
        WebSearchTool(open_ai_api_key=OPENAI_API_KEY),
        GetUserByIdTool(user_client),
        SearchUsersTool(user_client),
        CreateUserTool(user_client),
        UpdateUserTool(user_client),
        DeleteUserTool(user_client),
    ])
    conversation=Conversation()
    message=Message(role=Role.SYSTEM, content=SYSTEM_PROMPT)
    conversation.add_message(message)

    while True:
        user_message = input("> ").strip()
        if user_message.lower() in ("bye", "quite"):
            break
        conversation.add_message(Message(role=Role.USER, content=user_message))
        ai_message = open_ai_client.get_completion(messages=conversation.get_messages())
        conversation.add_message(ai_message)
        print(ai_message.content)


main()

#TODO:
# Implement it with Anthropic orchestration model
# https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview#single-tool-example