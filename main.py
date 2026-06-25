import click
from agent import build_graph, AgentState

@click.command()
@click.argument("task")
@click.option("--max-attempts", default=3, help="Maximum number of attempts")
def main(task: str, max_attempts: int):
    graph = build_graph()
    initial_state: AgentState = {
        "task": task,
        "result": None,
        "attempts": 0,
        "status": "pending",
        "error": None,
        "max_attempts": max_attempts,
    }
    final_state = graph.invoke(initial_state)
    click.echo(f"Task: {task}")
    click.echo(f"Attempts: {final_state['attempts']}")
    click.echo(f"Status: {final_state['status']}")
    if final_state['result']:
        click.echo(f"Result: {final_state['result']}")
    if final_state['error']:
        click.echo(f"Error: {final_state['error']}")

if __name__ == "__main__":
    main()
