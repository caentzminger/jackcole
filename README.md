# jackcole

This repo is to serve as a collaborative workspace to share some demo code.

## Prereqs

### Code stuff

1. `uv` for python

I highly suggest using `uv` to run/manage this project--it makes life very easy.

To install `uv`, run either of the following:

```bash
make install-uv
```

OR

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

See the `uv` [docs](https://docs.astral.sh/uv) for more information.

2. Install Deps/Setup .venv

By running the following command, you will install python 3.12 if it's not already available,
then it instantiates a virtual environment, and finally installs the project's dependencies.

```bash
uv sync
```

3. Set environment variables

Create the `.env` file, and edit as necessary.

```bash
cp .env.example .env
```

Note: this is where you place your API credentials such as "OPENAI_API_KEY". If you run the previous command without further configuration, it will be configured to hit an instance of LM Studio running on http://localhost:1234/api/v0

### Model Stuff

I like to use the following for serving my models:

- [LM Studio](https://lmstudio.ai)
  - this is great for running local open source models available on Huggingface
  - i run this on my MacBook pro, and i have it running on a machine with a couple gpu's.
  - _Do not expect performance if running a model without proper resources (GPU's)_
- [OpenRouter](https://openrouter.ai)
  - this is an "LLM Gateway" where you can access pretty much any model from wherever it's hosted.
  - i prefer this over the main OpenAI API because more models, and more control over the model i'm paying for.
  - Bonus: you can top up you balance with crypto/stablecoins by generating an invoice. check the docs for more.

## Demos

This project includes demo scripts to showcase OpenAI Agents SDK features:

- `demos/demo_tools.py`: Demonstrates agent tool usage with a simple weather tool.

Run demos with:

```bash
make demo-tools
```

## Demos

This project includes demo scripts to showcase OpenAI Agents SDK features:

- `demos/demo_tools.py`: Demonstrates agent tool usage with a simple weather tool.

Run demos with:

```bash
make demo-tools
```

## Notes

See [Makefile](./Makefile) for regularly used commands I've set aside for ease. You can also see more info by running the following command:

```bash
make help
```

## Reference

1. [Docs: `uv`](https://docs.astral.sh/uv)
2. [Docs: LM Studio](https://lmstudio.ai/docs)
3. [Docs: OpenRouter](https://openrouter.ai/docs)
4. [Docs: `openai-agents`](https://openai.github.io/openai-agents-python/)
5. [Examples: `openai-agents`](https://github.com/openai/openai-agents-python/tree/main/examples)
