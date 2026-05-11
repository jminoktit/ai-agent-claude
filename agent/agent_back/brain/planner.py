import ollama
import re
from agent_back.brain.prompt import SYSTEM_PROMPT, ANSWER_PROMPT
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

MODEL = "qwen2.5-coder:14b"

def parse_action(text):
    thought = re.search(r'THOUGHT:\s*(.+?)(?=\nTOOL:|\Z)', text, re.DOTALL)
    tool = re.search(r'TOOL:\s*(.+?)(?=\nTOOL_INPUT:|\Z)', text, re.DOTALL)
    tool_input = re.search(r'TOOL_INPUT:\s*(.+?)(?=\nRESULT:|\Z)', text, re.DOTALL)
    answer = re.search(r'ANSWER:\s*([\s\S]+)', text)

    return {
        "thought": thought.group(1).strip() if thought else "",
        "tool": tool.group(1).strip() if tool else "none",
        "tool_input": tool_input.group(1).strip() if tool_input else "",
        "answer": answer.group(1).strip() if answer else text.strip(),
    }

def run_agent(user_message, history=None):
    messages = []
    if history:
        for h in history:
            messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": user_message})

    # Step 1: Model decides which tool to use
    response = ollama.chat(model=MODEL, messages=[{"role": "system", "content": SYSTEM_PROMPT}] + messages)
    raw = response["message"]["content"]
    parsed = parse_action(raw)

    final_answer = parsed["answer"]
    tool_name = parsed["tool"].lower().strip()

    # Step 2: Execute tool if needed
    if tool_name != "none" and tool_name in TOOLS_MAP:
        try:
            real_result = TOOLS_MAP[tool_name](parsed["tool_input"])
        except Exception as e:
            real_result = f"خطأ في الأداة: {str(e)}"

        # Step 3: Feed result back to model for final answer
        messages.append({"role": "assistant", "content": raw})
        if tool_name == "web_search" and not real_result:
            messages.append({
                "role": "user",
                "content": "لم أعثر على نتائج من البحث. استخدم معرفتك الخاصة للإجابة على سؤال المستخدم بإجابة مختصرة ومفيدة."
            })
        else:
            messages.append({
                "role": "user",
                "content": ANSWER_PROMPT.format(tool_result=real_result)
            })
        final_resp = ollama.chat(model=MODEL, messages=[{"role": "system", "content": SYSTEM_PROMPT}] + messages)
        final_raw = final_resp["message"]["content"]
        final_parsed = parse_action(final_raw)
        final_answer = final_parsed["answer"] or final_raw.strip()

        return {
            "thought": parsed["thought"],
            "tool": tool_name,
            "tool_input": parsed["tool_input"],
            "result": str(real_result) if real_result else "لا توجد نتائج",
            "answer": final_answer,
        }

    return {
        "thought": parsed["thought"],
        "tool": "none",
        "tool_input": "",
        "result": "",
        "answer": final_answer,
    }
