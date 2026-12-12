import datetime

while True:
    s = input("目标日期（如 2026-12-25）：")

    try:
        目标 = datetime.datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        print("格式不对，要像 2026-12-25 这样")
        continue

    今天 = datetime.date.today()
    差 = 目标 - 今天

    if 差.days > 0:
        print(f"还有 {差.days} 天")
    elif 差.days == 0:
        print("就是今天")
    else:
        print(f"已经过了 {-差.days} 天")

    break
