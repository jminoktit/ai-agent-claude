import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from agent_back.brain.planner import run_agent

TOOLS = [
    {"icon": "🧮", "label": "calculator"},
    {"icon": "📅", "label": "datetime"},
    {"icon": "🔡", "label": "text_tool"},
    {"icon": "🌐", "label": "web_search"},
    {"icon": "📁", "label": "file_tool"},
]

def home(request):
    return render(request, "index.html", {"tools": TOOLS})

@csrf_exempt
def chat(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)
    try:
        body = json.loads(request.body)
        message = body.get("message", "").strip()
        history = body.get("history", [])
        if not message:
            return JsonResponse({"error": "رسالة فاضية"}, status=400)
        result = run_agent(message, history)
        return JsonResponse(result)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)
