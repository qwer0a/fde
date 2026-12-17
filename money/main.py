import moneylib
import datetime
import sys
账 = moneylib.MoneyList()
def 初始化菜单选项():
    while True:
        choice = input("请选择").strip()
        if choice in ["1","2","3","4","5","6","7"]:
            return choice
        print("选择范围仅为1到7，请重新选择")
def 内部选择():
    while True:
        try:
            indexs = int(input("请选择你要操作的项:"))
        except ValueError:
            print("请输入整数")
            continue
        if indexs<1 or indexs >len(账.记录):
            print("要操作的项不存在")
        else:
            return indexs
def 问一笔():
    项目 = input("请输入项目名").strip()
    while True:
        try:
            金额 = int(input("请输入金额")) * 100
            break
        except ValueError:
            print("请输入数字")
    类型 = 问类型()
    while True:
        输入日期 = input("请输入日期（回车用今天）").strip()
        if 输入日期 == "":
            日期 = str(datetime.date.today())
            break
        try:
            datetime.datetime.strptime(输入日期, "%Y-%m-%d")
            日期 = 输入日期
            break
        except ValueError:
            print("日期格式不对，应该是 2026-12-20 这样")
    return 项目, 金额, 类型, 日期
def 问类型():
    while True:
        x = input("1 支出 / 2 收入：").strip()
        if x == "1":
            return "支出"
        if x == "2":
            return "收入"
        print("只能选 1 或 2")
if __name__ == "__main__":
    if len(sys.argv)>1:
        if sys.argv[1] == "add":
            if len(sys.argv) != 6:
                print("输入错误，请以 main.py add 项目 金额 类型 日期 这样的格式输入") 
            else:
                try:
                    快速加一笔 = [sys.argv[2],int(sys.argv[3])*100,sys.argv[4],sys.argv[5]]
                except ValueError:
                    print("金额输入错误")
                else:
                    账.add(*快速加一笔)
                    print("已记账")
        else:
            print("用法：python main.py add 项目 金额 类型 日期")
    else:
        while True:
            print("1 记一笔  2 看全部  3 统计 4 删除 5 修改 6 搜索 7 退出")
            选择 = 初始化菜单选项()
            if 选择 =="1":
                项目,金额,类型,日期 = 问一笔()
                账.add(项目,金额,类型,日期)
                print("已完成记录一笔")
            elif 选择 == "2":
                账.show()
            elif 选择 == "3":
                账.summary()
            elif 选择 == "4":
                if len(账.记录) == 0:
                    print("还没有任何记录")
                    continue
                账.show()
                index =内部选择()
                删掉的 = 账.delete(index)
                if 删掉的 is None:
                    print("没有这条记录")
                else:
                    print(f"已删除:{删掉的["项目"]}")
            elif 选择 == "5":
                if len(账.记录) == 0:
                    print("还没有任何记录")
                    continue
                账.show()
                index = 内部选择()
                项目,金额,类型,日期 = 问一笔()
                if 账.update(index, 项目, 金额, 类型, 日期):
                    print("已修改")
                else:
                    print("没有这条记录")
            elif 选择 == "6":
                关键词 = input("请输入要查找的内容：").strip()
                搜索内容 = 账.search_lines(关键词)
                if len(搜索内容) == 0:
                    print(f"没找到包含{关键词}的记录")
                else:  
                    for i in 搜索内容:
                        print(i)
                    print(f"共找到{len(搜索内容)}条")
            elif 选择 == "7":
                print("再见")
                break