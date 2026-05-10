import math

def calculator(expression: str) -> str:
    try:
        # تنظيف المدخل
        expr = expression.replace('×', '*').replace('÷', '/').replace('،', ',')
        # حساب آمن
        allowed = {k: getattr(math, k) for k in dir(math) if not k.startswith('_')}
        result = eval(expr, {"__builtins__": {}}, allowed)
        if isinstance(result, float) and result.is_integer():
            return str(int(result))
        return f"{result:,}"
    except Exception as e:
        return f"خطأ في الحساب: {e}"
