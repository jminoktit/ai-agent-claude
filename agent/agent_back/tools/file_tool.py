import os

ALLOWED_DIR = "/tmp/agent_files"
os.makedirs(ALLOWED_DIR, exist_ok=True)

def file_tool(instruction: str) -> str:
    parts = instruction.split(":", 1)
    if len(parts) < 2:
        return "الاستخدام: read:filename أو write:filename:محتوى"
    
    operation = parts[0].strip().lower()
    rest = parts[1].strip()
    
    if operation == "read":
        path = os.path.join(ALLOWED_DIR, rest)
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        return f"الملف '{rest}' غير موجود."
    
    elif operation == "write":
        if ":" in rest:
            fname, content = rest.split(":", 1)
            path = os.path.join(ALLOWED_DIR, fname.strip())
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content.strip())
            return f"تم حفظ الملف '{fname.strip()}' بنجاح."
        return "الاستخدام: write:filename:محتوى"
    
    elif operation == "list":
        files = os.listdir(ALLOWED_DIR)
        return "الملفات: " + ", ".join(files) if files else "لا توجد ملفات."
    
    return "عملية غير معروفة."
