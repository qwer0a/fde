scores = {"张三": 90, "李四": 75, "王五": 88}
name = input("请输入学生姓名: ")
if scores.get(name) != None:
    print(f"{name}的成绩是:{scores[name]})")
else:
    print(f"没有找到{name}的成绩")
