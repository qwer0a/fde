import datetime

s = "2026-12-25"
目标 = datetime.datetime.strptime(s, "%Y-%m-%d").date()
今天 = datetime.date.today()
差 = 目标 - 今天
print("差这个值:", 差)
print("差.days:", 差.days)
print(f"距离 {s} 还有 {差.days} 天")
