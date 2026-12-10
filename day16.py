import json
try:
    with open("todos.json","r",encoding="utf-8") as f:
        todos = json.load(f)
except FileNotFoundError:
    todos = []
while True:
    print("1 添加\n2 查看\n3 退出")
    choice= input("请选择：")
    if choice == "1":
        i = input("要做什么：")
        todos.append({"任务": i, "完成": False})
        with open("todos.json","w",encoding="utf-8") as f:
            json.dump(todos,f,ensure_ascii=False,indent=2)
            print("已添加")
    elif choice == "2":
        k =1
        for t in todos:
            if t["完成"]:
                mark = "[x]"
            else:
                mark = "[ ]"
            print(f'{k}.{mark}{t["任务"]}')
            k=k+1
    elif choice == "3":
        print("再见")
        break
    else:
        print("没有这个选项")
