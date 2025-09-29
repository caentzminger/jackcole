import os
import random

from agents import Agent, Runner, function_tool
from agents.extensions.visualization import draw_graph

from jackcole.utils import configure_lm_studio_client, console


@function_tool
def get_weather(city: str) -> str:
    """Generate a deterministic-looking weather update for the provided city.

    Args:
        city: Name of the location the agent is asking about.

    Returns:
        str: A short sentence describing a randomly selected weather condition.
    """
    choices = ["sunny", "cloudy", "rainy", "snowy"]
    return f"The weather in {city} is {random.choice(choices)}."


def main() -> None:
    """Demonstrate tool-enabled agent execution and export a visualization asset.

    The demo wires the LM Studio-backed client, ensures the `DEFAULT_MODEL`
    environment variable is present, and runs a single query that exercises the
    `get_weather` tool. A conversation graph is written to
    `data/demo_tools_graph.png` for later inspection.

    Returns:
        None: The function performs I/O and logging as its primary side effects.
    """
    # Configure LM Studio client
    configure_lm_studio_client()

    # Verify model is set
    model = os.environ.get("DEFAULT_MODEL")
    if not model:
        console.log(
            "Set DEFAULT_MODEL to the model ID served by your LM Studio server."
        )
        return

    # Create agent with tool
    agent = Agent(
        name="Weather Assistant",
        instructions="You are a helpful assistant that can check weather using tools.",
        model=model,
        tools=[get_weather],
    )

    # Run demo query
    user_msg = "What's the weather in Paris?"
    console.print(f"User: {user_msg}")

    try:
        result = Runner.run_sync(
            starting_agent=agent,
            input=user_msg,
        )
        console.print(f"Agent: {result.final_output}")
    except Exception as e:
        console.log(f"Error running agent: {e}")
        return

    # Export visualization
    draw_graph(agent=agent, filename="data/demo_tools_graph")


if __name__ == "__main__":
    main()
