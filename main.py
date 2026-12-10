import todolib
todos = todolib.load_todos()
while True:
    print("1 添加\n2 查看\n3 退出\n4 标记完成")
    choice = input("请选择：")
    if choice == "1":
        task = input("要做什么:")
        todolib.add_todo(todos,task)
        print("已添加")
    elif choice == "2":
        todolib.show_todos(todos)
    elif choice == "3":
        print("再见")
        break
    elif choice == "4":
            index = int(input("第几项："))
            todolib.mark_done(todos,index)
            print("标记完成")
    else:
        print("没有这个选择")