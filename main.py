from dotenv import load_dotenv
load_dotenv()

from rich import print 
from rich.console import Console
from rich.markdown import Markdown
console = Console() 

from agent import agent,config



console.print("[bold cyan] CITY AGENT [/bold cyan]")

while True: 
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit","quit","q"]: 
        console.print(f"\n[bold cyan]Agent:[/bold cyan] Thanks for using City Agent!")
        break 
    response = agent.invoke(
        {"messages":[{"role": "user", "content": user_input}]},
        config = config
    )
    console.print(f"\n[bold cyan]Agent: [/bold cyan]",end = "")
    console.print(Markdown(response['messages'][-1].content))