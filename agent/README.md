# 🤖 Ollama Agent — Django + Claude AI

Agent ذكي مبني على Django ومتصل بـ Claude API، مع واجهة عربية جاهزة.

## 🚀 تشغيل المشروع

### 1. تثبيت المكتبات
```bash
pip install -r requirements.txt
```

### 2. إضافة الـ API Key
```bash
# Linux/Mac
export ANTHROPIC_API_KEY="sk-ant-..."

# Windows
set ANTHROPIC_API_KEY=sk-ant-...
```

### 3. تشغيل السيرفر
```bash
python manage.py migrate
python manage.py runserver
```

### 4. افتح المتصفح
```
http://127.0.0.1:8000
```

---

## 📁 هيكل المشروع

```
agent/
├── manage.py
├── requirements.txt
├── agent/                   # إعدادات Django
│   ├── settings.py
│   └── urls.py
└── agent_back/              # التطبيق الرئيسي
    ├── views.py             # API endpoints
    ├── urls.py              # الروابط
    ├── brain/
    │   ├── planner.py       # منطق الـ Agent
    │   └── prompt.py        # الـ System Prompt
    ├── tools/
    │   ├── calculator_tool.py
    │   ├── datetime_tool.py
    │   ├── text_tool.py
    │   ├── web_tool.py
    │   └── file_tool.py
    └── templates/
        └── index.html       # الواجهة
```

## 🛠 الأدوات المتاحة

| الأداة | الوظيفة |
|--------|---------|
| calculator | حسابات رياضية |
| datetime | التاريخ والوقت بالعربي |
| text_tool | معالجة النصوص |
| web_search | بحث على الويب |
| file_tool | قراءة وكتابة ملفات |

## 🔗 API Endpoints

- `GET /` — الواجهة الرئيسية
- `POST /api/chat/` — إرسال رسالة للـ Agent

### مثال على الـ API:
```json
POST /api/chat/
{
  "message": "كم ناتج 25 × 48؟",
  "history": []
}
```

### الرد:
```json
{
  "thought": "المستخدم يريد ضرب عددين",
  "tool": "calculator",
  "tool_input": "25 * 48",
  "result": "1200",
  "answer": "ناتج 25 × 48 = 1,200"
}
```
