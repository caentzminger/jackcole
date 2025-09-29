import os

from agents import Agent, Runner
from agents.extensions.visualization import draw_graph

from jackcole.utils import configure_lm_studio_client, console


def main() -> None:
    """Execute the starter agent once and export the interaction graph.

    The function configures the LM Studio-backed OpenAI client, verifies the
    required `DEFAULT_MODEL` environment variable, and then runs the agent
    against a single greeting prompt. A conversation graph image named
    `conversation_graph.png` is written to the working directory to aid
    debugging.

    Returns:
        None: This function is executed for its side effects.
    """
    # 1. initialize the LM Studio client to be used by the Agents SDK
    configure_lm_studio_client()

    # 2. verify the model ID is set in the environment
    model = os.environ.get("DEFAULT_MODEL")
    if not model:
        console.log(
            "Set DEFAULT_MODEL to the model ID served by your LM Studio server."
        )
        return

    agent = Agent(
        name="Starter Agent",
        instructions="You are a concise assistant for quick demos.",
        model=model,
    )
    user_msg = "Say hello from the jackcole project in one short sentence."
    console.print(f"User: {user_msg}")

    result = Runner.run_sync(
        starting_agent=agent,
        input=user_msg,
    )

    console.print(f"Agent: {result.final_output}")

    draw_graph(agent=agent, filename="data/starter_agent_graph")


if __name__ == "__main__":
    main()
