# Calculator Agent (Tool-Calling from Scratch)

A minimal example of LLM tool-calling, built directly against the Groq API
(no agent framework — raw HTTP-style API calls) to understand the mechanics
before relying on libraries that hide them.

## What it demonstrates

- Defining a tool schema the model can choose to call
- Sending a user message and letting the model decide whether to call `add_numbers`
- Parsing the model's tool-call request (`json.loads` on the arguments string)
- Actually executing the Python function locally
- Sending the result back to the model with `role: "tool"`
- Letting the model produce a final natural-language reply using that result

## Flow

```
User input → Model decides to call add_numbers(a, b)
           → Your code executes add_numbers()
           → Result sent back to model as a "tool" message
           → Model replies in plain English using the result
```

## Setup

```bash
pip install groq python-dotenv
```

Create a `.env` file in this folder (not committed — see `.gitignore`) with:

```
GROQ_API_KEY=your_key_here
```

Get a free key at [console.groq.com](https://console.groq.com).

## Run

```bash
python basicmodel.py
```

You'll be prompted for input — try something like:
`What is 47 plus 89?`

## Next steps (planned)

- Generalize beyond a single hardcoded tool to multi-tool routing
- Wrap the request/response cycle in a loop so the agent can keep
  calling tools until it has a final answer
- Add file-based memory so conversation history persists across runs
