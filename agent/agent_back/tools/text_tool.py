def text_tool(instruction: str) -> str:
    instruction_lower = instruction.lower()
    
    if ":" in instruction:
        parts = instruction.split(":", 1)
        operation = parts[0].strip().lower()
        text = parts[1].strip()
    else:
        return f"النص المُدخل: {instruction}"
    
    if any(w in operation for w in ["عكس", "reverse"]):
        return text[::-1]
    elif any(w in operation for w in ["كبير", "uppercase", "upper"]):
        return text.upper()
    elif any(w in operation for w in ["صغير", "lowercase", "lower"]):
        return text.lower()
    elif any(w in operation for w in ["كلمات", "words", "count"]):
        count = len(text.split())
        return f"عدد الكلمات: {count}"
    elif any(w in operation for w in ["حروف", "chars", "characters"]):
        return f"عدد الحروف: {len(text)}"
    elif any(w in operation for w in ["كرر", "repeat"]):
        return text * 3
    else:
        return f"تمت المعالجة: {text}"
