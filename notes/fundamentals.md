# AI Agent Fundamentals — Notes

Core mechanics behind LLM tool-calling, learned by working directly against
an API (Groq) rather than starting with a framework like LangChain.

---

## JSON: loads vs dumps

| Method | What it does | When to use it |
|---|---|---|
| `json.loads(string)` | JSON string → Python dict | You **received** data (e.g. from an API response) |
| `json.dumps(dict)` | Python dict → JSON string | You're **sending** data (e.g. back to an API) |

> Easy to mix up with `json.load()` / `json.dump()` (no "s") — those work on
> **file objects**, not strings. APIs send/receive strings, so the `s`-versions
> (`loads`/`dumps`) are almost always the ones you want here.

Data traveling over the internet must be a string — JSON is that format.

---

## The `requests` library

```python
response = requests.get("https://some-api.com/data")
```

| Property | What it gives you |
|---|---|
| `response.status_code` | `200` = success, `404` = not found, `500` = server error |
| `response.json()` | Parses the response body → Python dict |
| `response.text` | Raw response as a plain string |

Always check `status_code` before trusting the response.

---

## Pydantic — validating LLM output

Define the shape of data you expect back from the model, so bad output is
caught immediately instead of breaking something deep in your code:

```python
class WeatherResponse(BaseModel):
    temperature: float
    response: str
```

| Thing | What it does |
|---|---|
| `BaseModel` | Base class — inherit from it to define any data structure |
| `Field(ge=0, le=100)` | Add constraints to a field |
| `Optional[str] = None` | Field is not required, defaults to `None` |
| `.model_dump()` | Pydantic object → Python dict |
| `.model_dump_json()` | Pydantic object → JSON string |
| `.content` | Raw text string from the model (unvalidated) |
| `.parsed` | Validated Pydantic object (only when using `.parse()`) |

---

## The Messages List = the Model's Memory

The model has no memory of its own. Every API call starts from zero context.
**You** are responsible for sending the entire conversation history, every time.

```python
messages = [
    {"role": "system",    "content": "You are a helpful assistant."},
    {"role": "user",      "content": "My name is Ayan."},
    {"role": "assistant", "content": "Nice to meet you Ayan!"},
    {"role": "user",      "content": "What is my name?"},
]
```

### The four roles

| Role | Who writes it | Purpose |
|---|---|---|
| `system` | You (developer) | Instructions for how the model should behave. Always goes first. |
| `user` | The human | What the user said |
| `assistant` | The model | What the model previously replied — append back to preserve history |
| `tool` | Your code | The result of a function you executed on the model's behalf |

---

## Tool Calling

**The model never calls functions itself.** It only tells you *what* to call
and *with what arguments*. Your code does the actual execution — this is the
single most important mental model to hold onto.

### The flow

```
1. You define a tool (name, description, parameters)
2. Model reads the description, decides whether to use it
3. Model returns a tool_call (name + arguments) instead of plain text
4. Your code runs the real Python function
5. Your code sends the result back with role "tool"
6. Model reads that result and produces the final reply
```

### Defining a tool

```python
tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current temperature for a location.",  # model reads this to decide WHEN to use it
        "parameters": {
            "type": "object",
            "properties": {
                "latitude":  {"type": "number"},
                "longitude": {"type": "number"},
            },
            "required": ["latitude", "longitude"],
        },
    },
}]
```

### What the model sends back

```python
{
    "role": "assistant",
    "tool_calls": [{
        "id": "call_abc123",
        "function": {
            "name": "get_weather",
            "arguments": '{"latitude": 31.5, "longitude": 74.3}'  # a JSON string — needs json.loads()
        }
    }]
}
```

### What you send back

```python
{
    "role": "tool",
    "tool_call_id": "call_abc123",   # must match the id above
    "content": json.dumps(result)    # always a string
}
```

### Extracting the call details

```python
name = tool_call.function.name
args = json.loads(tool_call.function.arguments)   # string → dict
```

---

## Full Tool-Call Sequence

```python
# 1. Start the conversation
messages = [
    {"role": "system", "content": "You are a weather assistant."},
    {"role": "user",   "content": "What's the weather in Lahore?"},
]

# 2. First call — model decides whether to request a tool
completion = client.chat.completions.create(model="gpt-4o", messages=messages, tools=tools)

# 3. Save the model's tool-call request into history
messages.append(completion.choices[0].message)

# 4. Actually run the function
args = json.loads(completion.choices[0].message.tool_calls[0].function.arguments)
result = get_weather(**args)

# 5. Send the result back as a "tool" message
messages.append({
    "role": "tool",
    "tool_call_id": completion.choices[0].message.tool_calls[0].id,
    "content": json.dumps(result)
})

# 6. Second call — model reads the result and gives a final natural-language reply
completion_2 = client.chat.completions.create(model="gpt-4o", messages=messages)
print(completion_2.choices[0].message.content)
```

---

## Key Rules to Remember

- `json.loads()` — string **in** → dict
- `json.dumps()` — dict **out** → string
- The messages list is the model's *only* memory
- Always append both the model's tool-call reply **and** the tool's result back into `messages`
- `tool_call_id` links each result to the specific request that asked for it
- The `description` field on a tool is what the model uses to decide *when* to call it — write it clearly
- `.content` = raw text | `.parsed` = validated Pydantic object
