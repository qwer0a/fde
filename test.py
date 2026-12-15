import todolib
import datetime

todolib.FILE = "test_todo.json"
ok = 0
bad = 0

def check(name, cond):
    global ok, bad
    if cond:
        print(f"OK   {name}")
        ok = ok + 1
    else:
        print(f"FAIL {name}")
        bad = bad + 1

x = todolib.TodoList()
x.todos = []

check("空清单 is_empty 是 True", x.is_empty() == True)
x.add("AAA")
check("加一条后 is_empty 是 False", x.is_empty() == False)
check("加一条后长度是 1", len(x.todos) == 1)
check("mark_of 未完成给 [ ]", x.mark_of({"任务": "A", "完成": False}) == "[ ]")
check("mark_of 已完成给 [x]", x.mark_of({"任务": "A", "完成": True}) == "[x]")
check("count 未完成是 1", x.count() == 1)
x.toggle_done(1)
check("标记完成后 count 是 0", x.count() == 0)
check("越界 toggle_done 返回 None", x.toggle_done(99) == None)
x.add("BBB")
x.add("CCC")
check("add了两次之后 count是 2",x.count() == 2)
x.todos = [{"任务": "写周报", "完成": True, "创建": "2026-12-12 10:00"}]
check("lines 一行带时间", x.lines() == ["1. [x] 写周报(2026-12-12 10:00)[未设截止]"])

x.todos = [{"任务": "买牛奶", "完成": False}]
check("lines 缺时间显示时间未知", x.lines() == ["1. [ ] 买牛奶(时间未知)[未设截止]"])
三天后 = (datetime.date.today() + datetime.timedelta(days=3)).strftime("%Y-%m-%d")
x.todos = [{"任务": "交周报", "完成": False, "创建": "2026-12-12 10:00", "截止": 三天后}]
check("due_text 三天后是 剩 3 天", x.due_text(x.todos[0]) == "剩 3 天")

while not x.is_empty():
    x.delete(len(x.todos))
check("把唯一一条删掉之后，is_empty又变回True",x.is_empty() == True)
check("delete越界（传 99）时，返回的应该是None.",x.delete(99) == None)
x.todos = [
    {"任务": "洗衣服", "完成": False},
    {"任务": "买牛奶", "完成": False},
]
check("search_lines 序号是原始序号", x.search_lines("牛奶") == ["2. [ ] 买牛奶(时间未知)[未设截止]"])
x.todos = [{"任务": "AAA", "完成": False, "创建": "2026-12-01 09:00", "截止": ""}]
x.update(1, "BBB", "2026-12-20")
check("update 改完之后截止真的变了", x.todos[0]["截止"] == "2026-12-20")
x.todos = [{"任务": "逾期的", "完成": False, "创建": "c", "截止": "2026-12-01"}]
check("过去的截止是逾期", x.is_overdue(x.todos[0]) == True)

x.todos = [{"任务": "过期的但做完了", "完成": True, "创建": "c", "截止": "2026-12-01"}]
check("做完的不算逾期", x.is_overdue(x.todos[0]) == False)
with open("test_todo.json", "w", encoding="utf-8") as f:
    f.write("{坏的}")
y = todolib.TodoList()
check("坏数据文件不崩，返回空清单", y.todos == [])


print(f"通过 {ok} 条，失败 {bad} 条")
