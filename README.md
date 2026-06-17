# AI Agents From Scratch

Learning AI agent engineering by building directly against LLM APIs
(no framework — raw HTTP/SDK calls) to understand what frameworks like
LangChain are actually doing under the hood before relying on them.

## Why no framework (yet)

Frameworks are convenient, but they hide the exact mechanics of how an LLM
"agent" actually works: how the messages list functions as memory, how a
tool call is requested vs. executed, and how results get fed back in. This
repo is about building that mental model first.

## What's in here

| Folder | Contents |
|---|---|
| [`notes/`](./notes) | Core mechanics (messages, roles, tool-calling) and a map of agent workflow patterns |
| [`calculator-agent/`](./calculator-agent) | First working tool-calling agent — a single tool, single call |

## Progress log

| Date | What I did |
|---|---|
| 2026 | Learned JSON/HTTP fundamentals, the messages architecture, and tool-calling mechanics directly against the Groq API |
| 2026 | Built a working calculator agent using `llama-3.3-70b-versatile` via Groq, with one tool (`add_numbers`) |
| 2026 | Learned the six major agent workflow patterns (prompt chaining → full agent) conceptually — implementation still pending |

## Next steps

- [ ] Turn the single tool call into a proper agent **loop** (keep calling
      tools until the model has a final answer)
- [ ] Add a second tool and implement multi-tool **routing**
- [ ] Add file-based memory so conversation history persists across runs
- [ ] Implement at least one of the workflow patterns above as actual code

## Setup

```bash
git clone https://github.com/<your-username>/ai-agents-from-scratch.git
cd ai-agents-from-scratch
pip install -r requirements.txt
```

Each subfolder with runnable code has its own README with specific
instructions and required environment variables.
