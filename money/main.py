import moneylib
import datetime

账 = moneylib.MoneyList()
def 初始化菜单选项():
    while True:
        choice = input("请选择").strip()
        if choice in ["1","2","3"]:
            return choice
        print("选择范围仅为1到3，请重新选择")
while True:
    print("1 记一笔  2 看全部  3 退出")
    选择 = 初始化菜单选项()
    if 选择 =="1":
        项目 = input("请输入项目名")
        金额 = int(input("请输入金额"))*100
        while True:
            类型选择= input("请选择类型：1 支出/2收入")
            if 类型选择 =="1":
                类型 = "支出"
                break
            elif 类型选择 =="2":
                类型 = "收入"
                break
            else:
                print("请选择1或2")
        while True:
            输入日期 = input("请输入日期").strip()
            if 输入日期 == "":
                日期 = str(datetime.date.today())
                break
            try:
                datetime.datetime.strptime(输入日期, "%Y-%m-%d")
                日期 = 输入日期
                break
            except ValueError:
                print("日期格式不对，应该是 2026-12-20 这样")
        账.add(项目,金额,类型,日期)
        print("已完成记录一笔")
    elif 选择 == "2":
        账.show()
    elif 选择 == "3":
        print("再见")
        break