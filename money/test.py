import moneylib
import os
if os.path.exists("test_money.json"):
    os.remove("test_money.json")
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
check("分转元 1200 → 12.00", moneylib.分转元(1200) == "12.00")
check("分转元 1205 → 12.05", moneylib.分转元(1205) == "12.05")
check("分转元 100 → 1.00", moneylib.分转元(100) == "1.00")
check("分转元 0 → 0.00", moneylib.分转元(0) == "0.00")
check("分转元 -3750 → -37.50", moneylib.分转元(-3750) == "-37.50")
x = moneylib.MoneyList()
check("文件不存在时，load 返回空清单", x.记录 == [])
x.add("早饭", 1200, "支出", "2026-12-16")
check("加一条后长度是 1", len(x.记录) == 1)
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
x.记录 = [
    {"项目": "午饭", "金额": 2550, "类型": "支出", "日期": "2026-12-16"},
    {"项目": "早饭", "金额": 1200, "类型": "支出", "日期": "2026-12-16"},
]
check("x.记录搜早饭搜索出来是对的",x.search_lines("早饭") == ["2. [支出] 早饭  12.00 元  2026-12-16"])
check("搜不到返回的是[]",x.search_lines("不存在") == [])
x = moneylib.MoneyList()
x.add("测试项", 100, "支出", "2026-12-17")
y = moneylib.MoneyList()
check("add 之后长度为2，新读出来的有 2 条",len(y.记录) == 2)
check("add 之后重新读出来还在", y.记录[1] == {"项目": "测试项", "金额": 100, "类型": "支出", "日期": "2026-12-17"})
y = moneylib.MoneyList()
y.delete(1)
y.delete(1)
z = moneylib.MoneyList()
check("删光之后重新读出来是空",z.记录 == [])
w = moneylib.MoneyList()
z.add("测试", 1000, "支出", "2026-12-17")
w = moneylib.MoneyList()
z.update(1, "改过的", 200, "收入", "2026-12-18")
w = moneylib.MoneyList()
check("第一项被改了",w.记录[0]["项目"] == "改过的")
with open("test_money.json", "w", encoding="utf-8") as f:
    f.write("{坏的}")
v = moneylib.MoneyList()
check("坏数据文件不崩，返回空清单", v.记录 == [])

print(f"通过 {ok} 条，失败 {bad} 条")