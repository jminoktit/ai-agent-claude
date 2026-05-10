import ollama
import re
from agent_back.brain.prompt import SYSTEM_PROMPT
from agent_back.tools.calculator_tool import calculator
from agent_back.tools.datetime_tool import get_datetime
from agent_back.tools.text_tool import text_tool
from agent_back.tools.web_tool import web_search
from agent_back.tools.file_tool import file_tool

TOOLS_MAP = {
    "calculator": calculator,
    "datetime": get_datetime,
    "text_tool": text_tool,
    "web_search": web_search,
    "file_tool": file_tool,
}

def parse_response(text):
    thought = re.search(r'THOUGHT:\s*(.+?)(?=\nTOOL:)', text, re.DOTALL)
    tool = re.search(r'TOOL:\s*(.+?)(?=\nTOOL_INPUT:)', text, re.DOTALL)
    tool_input = re.search(r'TOOL_INPUT:\s*(.+?)(?=\nRESULT:)', text, re.DOTALL)
    result = re.search(r'RESULT:\s*(.+?)(?=\nANSWER:)', text, re.DOTALL)
    answer = re.search(r'ANSWER:\s*([\s\S]+)', text)

    return {
        "thought": thought.group(1).strip() if thought else "",
        "tool": tool.group(1).strip() if tool else "none",
        "tool_input": tool_input.group(1).strip() if tool_input else "",
        "result": result.group(1).strip() if result else "",
        "answer": answer.group(1).strip() if answer else text.strip(),
    }

def run_agent(user_message, history=None):
    
    
    messages = []
    if history:
        for h in history:
            messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": user_message})

    response = ollama.chat(model="qwen2.5:3b", messages=messages)
    raw_text = response["message"]["content"]
    
    parsed = parse_response(raw_text)

    # تشغيل الأداة إذا كانت موجودة
    tool_name = parsed["tool"].lower().strip()
    if tool_name != "none" and tool_name in TOOLS_MAP:
        try:
            real_result = TOOLS_MAP[tool_name](parsed["tool_input"])
            parsed["result"] = str(real_result)
        except Exception as e:
            parsed["result"] = f"خطأ في الأداة: {str(e)}"

    return parsed
