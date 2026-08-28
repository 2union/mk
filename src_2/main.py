import asyncio

from app.agents.chef.agent import ChefAgent

if __name__ == "__main__":
    agent = ChefAgent()
    try:
        asyncio.run(agent.chat())
    except KeyboardInterrupt:
        print("\nВыход.")
    except Exception:
        pass
