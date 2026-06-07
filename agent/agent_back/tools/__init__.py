from calculator_tool import calculator
from datetime_tool import get_datetime
from file_tool import file_tool
from web_tool import web_search
from text_tool import text_tool



TOOLS_MAP = {
    "calculator": calculator,
    "datetime": get_datetime,
    "text_tool": text_tool,
    "web_search": web_search,
    "file_tool": file_tool,
}