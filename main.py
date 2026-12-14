import todolib
import datetime

todo = todolib.TodoList()
#选择需要标记为完成的项
def ask_index():
        while True:
            s = input("第几项：").strip()
            try:
                n = int(s)
            except ValueError:
                print("请输入数字，别输入文字")
                continue
            if n<1 or n>len(todo.todos):
                print(f"清单只有{len(todo.todos)}项")
                continue
            return n
#需要添加的内容
def ask_task():
    while True:
        s = input("要做什么：").strip()
        if s == "":
            print("任务不能是空的")
            continue
        return s
#问时间格式直到合适的
def ask_due():
    while True:
        s = input("截止日期（如 2026-12-25，直接回车不设）：").strip()
        if s == "":
            return ""
        try:
            datetime.datetime.strptime(s, "%Y-%m-%d")
        except ValueError:
            print("格式不对，要像 2026-12-25 这样")
            continue
        return s
#范围内选择
def ask_choice():
    while True:
        s = input("请选择:").strip()
        if s in ["1","2","3","4","5","6","7","8"]:
            return s
        print("只能输入 1 到 8 请重问")
if __name__ == "__main__":
    while True:
        print("1 添加  2 查看  3 退出  4 标记完成 5 统计 6 删除 7 修改 8 搜索")
        choice = ask_choice()

        if choice == "1":
            task = ask_task()
            due = ask_due()
            todo.add(task,due)
            print("已添加")
        elif choice == "2":
            todo.show()
        elif choice == "3":
            print("再见")
            break
        elif choice == "4":
            index = ask_index()
            if todo.mark_done(index):
                print("标记完成")
        elif choice == "5":
            print(f"还有{todo.count()}项未完成")
        elif choice =="6":
            if todo.is_empty():
                print("无内容可删")
            else:
                todo.show()
                index = ask_index()
                x = todo.delete(index)
                print(f"{x['任务']}已被删除")
        elif choice =="7":
            if todo.is_empty():
                print("清单是空的，无法修改")
            else:
                todo.show()
                index = ask_index()
                new_task = ask_task()
                todo.update(index,new_task)
                print("已修改")
        elif choice =="8":
            if todo.is_empty():
                print("清单是空的，没得搜")
            else:
                keyword = input("请输入关键词；").strip()
                found = todo.search(keyword)
                if found == 0:
                    print("没有找到")
                else:
                    print(f"找到{found}条数据")

        else:
            print("没有这个选择")