import todolib

todo = todolib.TodoList()

while True:
    print("1 添加  2 查看  3 退出  4 标记完成 5 统计")
    choice = input("请选择：")

    if choice == "1":
        task = input("要做什么：")
        todo.add(task)
        print("已添加")
    elif choice == "2":
        todo.show()
    elif choice == "3":
        print("再见")
        break
    elif choice == "4":
        index = int(input("第几项："))
        if todo.mark_done(index):
            print("标记完成")
        else:
            print("没有这一项")
    elif choice == "5":
        print(f"还有{todo.count()}项未完成")
    else:
        print("没有这个选择")
a = todolib.TodoList()
b = todolib.TodoList()
a.add("只属于a的任务")
print(len(a.todos), len(b.todos))