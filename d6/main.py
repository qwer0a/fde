import w4d6
todo = w4d6()
if __name__ == "__main__":
    while True:
        print("8 搜索")
        choice = input("请选择：")
        if choice == "8":
            if len(todo.todos) == 0:
                print("没有可搜索内容")
            else:
                keyword = input("请输入要找的内容:")
                found = todo.todos.search(keyword)
                if found ==0:
                    print("没找到")
                else:
                    print(f"找到{found}条数据")