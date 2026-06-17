# Agent Workflow Patterns

A map of the common patterns for structuring LLM-based systems, from the most
controlled (you decide every step) to the most autonomous (the LLM decides
everything). No code written for these yet — `calculator-agent/` is the only
pattern implemented so far (a single tool call, not yet looped).

| Pattern | Who decides the steps? | Best for |
|---|---|---|
| **Prompt Chaining** | You | Sequential, predictable tasks |
| **Routing** | You (via a classifier) | Different input types needing different handling |
| **Parallelization** | You | Speed, or confidence via running multiple times |
| **Orchestrator–Workers** | An LLM (the "boss") | Subtasks that are unpredictable in advance |
| **Evaluator–Optimizer** | Two LLMs (one generates, one critiques) | Output quality that improves through feedback |
| **Full Agent** | The LLM entirely | Open-ended, multi-step problems with no fixed path |

## Notes on each

**Prompt Chaining** — Break a task into a fixed sequence of LLM calls, where
each step's output feeds the next step's input. Predictable and easy to
debug since the path is fixed by you.

**Routing** — A first (often cheaper/faster) LLM call classifies the input,
then directs it to a specialized prompt or tool suited to that category.

**Parallelization** — Run multiple LLM calls at once, either to split work
(sectioning) or to get multiple independent attempts at the same task and
pick the best (voting), trading cost for either speed or confidence.

**Orchestrator–Workers** — A central LLM breaks a task into subtasks at
runtime and dispatches them to worker LLM calls, since the subtasks aren't
knowable ahead of time the way they are in prompt chaining.

**Evaluator–Optimizer** — One LLM generates a candidate output, a second LLM
evaluates it against criteria and gives feedback, and the loop repeats until
the output passes — useful when "good" is hard to define in one shot.

**Full Agent** — The LLM has access to tools and loops on its own: deciding
which tool to call, executing it, evaluating the result, and deciding the
next action, until it determines the task is complete. The calculator agent
in this repo is a first step toward this, but currently only makes a single
tool call rather than looping.
