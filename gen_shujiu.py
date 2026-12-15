from datetime import date, timedelta

SOLSTICE = {
    2025: date(2025, 12, 21),
    2026: date(2026, 12, 22),
    2027: date(2027, 12, 22),
    2028: date(2028, 12, 21),
    2029: date(2029, 12, 21),
    2030: date(2030, 12, 22),
    2031: date(2031, 12, 22),
    2032: date(2032, 12, 21),
    2033: date(2033, 12, 21),
    2034: date(2034, 12, 22),
    2035: date(2035, 12, 22),
}

def winter_solstice(year):
    return SOLSTICE[year]

def add_days(d, n):
    return d + timedelta(days=n)

lines = [
    "BEGIN:VCALENDAR",
    "VERSION:2.0",
    "PRODID:-//ShuJiu Calendar//CN",
    "CALSCALE:GREGORIAN",
    "METHOD:PUBLISH",
    "X-WR-CALNAME:数九",
    "X-WR-TIMEZONE:Asia/Shanghai",
]

names = ["一", "二", "三", "四", "五", "六", "七", "八", "九"]

for year in range(2025, 2036):
    start = winter_solstice(year)
    for i in range(9):
        day = add_days(start, i * 9)          # 每个九的第一天
        uid = f"shujiu-{year}-{i+1}@local"
        summary = f"{names[i]}九"
        desc = f"{names[i]}九第1天（{day.isoformat()}）"
        lines += [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{date.today().strftime('%Y%m%d')}T000000Z",
            f"DTSTART;VALUE=DATE:{day.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{add_days(day, 1).strftime('%Y%m%d')}",  # 全天事件，结束为次日
            f"SUMMARY:{summary}",
            f"DESCRIPTION:{desc}",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]

lines.append("END:VCALENDAR")

with open("shujiu.ics", "w", encoding="utf-8") as f:
    f.write("\r\n".join(lines))

print("生成完成：shujiu.ics")
