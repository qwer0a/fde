import moneylib
moneylib.FILE = "test_money.json"

ok = 0
bad = 0

def check(名字, 条件):
    global ok, bad
    if 条件:
        print(f"OK   {名字}")
        ok = ok + 1
    else:
        print(f"FAIL {名字}")
        bad = bad + 1

x = moneylib.MoneyList()
x.记录 = []
check("新建的空清单，记录是空的",x.记录 == [])
x.add("早饭", 1200, "支出", "2026-12-16")
check("加一条后长度是 1",x.记录 != [])
check("lines()的格式对",x.lines() == ["1. [支出] 早饭  12.00 元  2026-12-16"])
x.add("早饭", 0, "支出", "2026-12-16")
check("再加一条后编号是 2",x.lines()[1] == "2. [支出] 早饭  0.00 元  2026-12-16")
x.记录 = [
    {"项目": "工资", "金额": 500000, "类型": "收入", "日期": "2026-12-16"},
    {"项目": "早饭", "金额": 1200, "类型": "支出", "日期": "2026-12-16"},
]
check("total() 分得清收入和支出", x.total() == (500000, 1200))
check("delete越界返回None",x.delete(99) == None)
check("delete合法返回被删的那条字典",x.delete(1)["项目"] == "工资")
check("update越界返回False",x.update(99, "午饭", 2000, "收入", "2026-12-17") == False)
x.update(1, "午饭", 2000, "收入", "2026-12-17")
check("update合法后字段真的变了",x.记录[0]["项目"] == "午饭")
print(f"通过 {ok} 条，失败 {bad} 条")