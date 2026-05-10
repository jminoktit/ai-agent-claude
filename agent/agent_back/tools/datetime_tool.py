from datetime import datetime
import pytz

ARABIC_DAYS = ["الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت","الأحد"]
ARABIC_MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو",
                 "يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]

def get_datetime(query: str = "") -> str:
    try:
        tz = pytz.timezone("Africa/Cairo")
        now = datetime.now(tz)
        day = ARABIC_DAYS[now.weekday()]
        month = ARABIC_MONTHS[now.month - 1]
        return f"{day}، {now.day} {month} {now.year} — الساعة {now.strftime('%I:%M %p')}"
    except Exception:
        now = datetime.now()
        return now.strftime("%Y-%m-%d %H:%M:%S")
