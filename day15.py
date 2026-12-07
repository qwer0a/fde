import datetime
y=input("输入你的年")
m=input("输入你的月")
d=input("输入你的日")
t=f"{y}-{m}-{d}"
birth_day = datetime.datetime(int(y),int(m),int(d))
NOW = datetime.datetime.now()
cha = NOW-birth_day
print(f"你已经度过{cha.days}天了。")
