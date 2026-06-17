import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # loads variables from .env (e.g. GROQ_API_KEY)

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def add_numbers(a, b):
    return a + b


# Tool definition: tells the model what functions it can request,
# and what arguments each one needs. The model reads "description"
# to decide WHEN to use this tool.
tools = [
    {
        "type": "function",
        "function": {
            "name": "add_numbers",
            "description": "Add two numbers",
            "parameters": {
                "type": "object",
                "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
                "required": ["a", "b"],
            },
        },
    }
]

messages = [
    {"role": "system", "content": "You are a calculator assistant."},
    {"role": "user", "content": input("You: ")},
]

# First API call: model decides whether to call a tool
completion = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

tool_call = completion.choices[0].message.tool_calls[0]
name = tool_call.function.name
arguments = json.loads(tool_call.function.arguments)  # JSON string -> dict
print(name)
print(arguments)

# Actually execute the function the model requested
result = add_numbers(**arguments)
print(result)

# Append the model's tool call request, then our tool's result,
# back into the messages list so the model has full context
messages.append(completion.choices[0].message)
messages.append(
    {
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": json.dumps(result),  # dict -> JSON string
    }
)

# Second API call: model reads the tool result and replies in natural language
completion_2 = client.chat.completions.create(
    model="llama-3.3-70b-versatile", messages=messages
)

print(completion_2.choices[0].message.content)
