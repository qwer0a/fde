while True:
    print("1 添加,2 查看,3 退出")
    choice=input("请选择：")
    if choice == "1" :
        i = input("要做什么:")
        with open("todo.txt","a",encoding="utf-8") as f:
            f.write(f"{i}\n")
            print(f"已添加{i}进入文本")
    elif choice == "2":
        with open("todo.txt","r",encoding="utf-8") as f:
            k=1
            for h in f:
                print(f"第{k}项 {h.strip()}")
                k =k+1
    elif choice == "3":
        print("再见")
        break
    else:
        print("没有这个选项")