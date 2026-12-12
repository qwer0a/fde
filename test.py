import todolib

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
x.mark_done(1)
check("标记完成后 count 是 0", x.count() == 0)
check("越界 mark_done 返回 False", x.mark_done(99) == False)
x.add("BBB")
x.add("CCC")
check("add了两次之后 count是 2",x.count() == 2)
x.todos = [{"任务": "写周报", "完成": True, "创建": "2026-12-12 10:00"}]
check("lines 一行带时间", x.lines() == ["1. [x] 写周报(2026-12-12 10:00)"])

x.todos = [{"任务": "买牛奶", "完成": False}]
check("lines 缺时间显示时间未知", x.lines() == ["1. [ ] 买牛奶(时间未知)"])

while not x.is_empty():
    x.delete(len(x.todos))
check("把唯一一条删掉之后，is_empty又变回True",x.is_empty() == True)
check("delete越界（传 99）时，返回的应该是None.",x.delete(99) == None)
print(f"通过 {ok} 条，失败 {bad} 条")

