from nanobot import Nanobot
from openserv import Agent

# Wrap Nanobot inside OpenServ agent shell
agent = Agent(name="nanobot-shell")
bot = Nanobot()

@agent.task
def run(command: str):
    return bot.execute(command)

agent.run()
