import ollama
import os

def run_command(cmd):
    return os.popen(cmd).read()

tools = {
    "terminal": run_command
}

SYSTEM = """
أنت AI Agent.

لو المستخدم طلب تشغيل أمر:
رد بهذا الشكل:

TOOL:terminal:الأمر

ولو لا يحتاج أداة رد عادي.
"""

while True:
    msg = input(">>> ")

    response = ollama.chat(
        model="codegeex4",
        messages=[
            {
                "role": "system",
                "content": SYSTEM
            },
            {
                "role": "user",
                "content": msg
            }
        ]
    )

    text = response["message"]["content"]

    print("AI:", text)

    if text.startswith("TOOL:"):
        _, tool_name, tool_input = text.split(":", 2)

        result = tools[tool_name](tool_input)

        print("RESULT:")
        print(result)