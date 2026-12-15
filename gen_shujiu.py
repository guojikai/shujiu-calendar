from datetime import date, timedelta

def winter_solstice(year):
    # 简化：12月21日。若需要精确到小时/闰年差异，可换天文算法库
    return date(year, 12, 21)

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

uid_counter = 0

for year in range(2025, 2036):
    start = winter_solstice(year)
    for i in range(9):
        seg_start = add_days(start, i * 9)
        seg_end = add_days(seg_start, 8)  # 全天事件结束日期为最后一天+1，下面处理
        uid_counter += 1
        uid = f"shujiu-{year}-{i+1}@local"
        summary = f"{['一','二','三','四','五','六','七','八','九'][i]}九"
        desc = f"{seg_start.isoformat()} 至 {add_days(seg_start, 8).isoformat()}"
        lines += [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{date.today().strftime('%Y%m%d')}T000000Z",
            f"DTSTART;VALUE=DATE:{seg_start.strftime('%Y%m%d')}",
            f"DTEND;VALUE=DATE:{add_days(seg_start, 9).strftime('%Y%m%d')}",  # 全天事件结束为次日
            f"SUMMARY:{summary}",
            f"DESCRIPTION:{desc}",
            "TRANSP:TRANSPARENT",
            "END:VEVENT",
        ]

lines.append("END:VCALENDAR")

with open("shujiu.ics", "w", encoding="utf-8") as f:
    f.write("\r\n".join(lines))

print("生成完成：shujiu.ics")
