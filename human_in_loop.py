import asyncio
from autogen_agentchat.agents import AssistantAgent, UserProxyAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from dotenv import load_dotenv
from autogen_agentchat.ui import Console
import os

load_dotenv()
api_key= os.getenv("OPENAI_API_KEY")
model_client= OpenAIChatCompletionClient(model="gpt-4o", api_key=api_key)

assistant= AssistantAgent(name="assistant",
                          description="You are a great assistant",
                         model_client=model_client,
                           system_message="You are a helpful assitant who help on the task given.")

user_agent= UserProxyAgent(name="UserProxy",
                            description="A proxy agent that represent the user",
                            input_func=input)


termincation_condition= TextMentionTermination("STOP")

team= RoundRobinGroupChat([assistant, user_agent], termination_condition=termincation_condition)

stream= team.run_stream(task="Write a nice 4 line about india")

async def main():
    await Console(stream)

if(__name__=="__main__"):
    asyncio.run(main())

