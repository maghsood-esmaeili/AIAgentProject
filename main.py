from dotenv import load_dotenv
import os 
import asyncio
from agents import Agent, Runner, AsyncOpenAI, set_default_openai_client, set_tracing_disabled


load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

set_tracing_disabled(disabled=True)
set_default_openai_client(client)

agent = Agent(
    name="DevOps Bot", 
    instructions="Help DevOps engineer to solve daily rutine tasks ...",
    model="gpt-6.2-sol"
)

async def run_agent(agent, user_prompt):
    result = await Runner.run(agent, user_prompt)
    response = result.final_output
    print("chatBot: ", response)
chat_history = []


if __name__ == "__main__":
    while True:
        user_prompt = input("Ask DevOps Issues: ")

        if user_prompt.lower() in ["exit", "quit"]:
            print("GoodBye")
            break
        elif user_prompt.lower() == "hisotry":
            for i, (prompt, ai_awnser) in enumerate(chat_history):
                print(f"{i+1}. {prompt} : {ai_awnser}")
            continue
        asyncio.run(run_agent(agent, user_prompt))
