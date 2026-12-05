def greet(name):
    print(f"你好，{name}")

greet("张三")
greet("李四")
def check(score):
    if score >=80:
        print("优秀",score)
    elif score >=50:
        print("及格",score)
    else:
        print("不及格",score)
check(90)
check(70)
check(30)