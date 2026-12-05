# 第一题
num1 = float(input("请输入一个数"))
num2 = float(input("请输入第二个数"))
print("两个数的和为：",num1+num2)
print("两个数的差为：",num1-num2)
# 第二题
score = float(input("请输入你的分数："))
if score >=85:
    print("优秀")
elif score >=60:
    print("及格")
else:
    print("不及格")
# 第三题
for i in range (1,11,2):
    print(i)
# 第四题
num = int(input("输入你的数字"))
total = 0
while True:
    if num != 0:
        total =total + num
        num = int(input("继续输入你的数字"))
    else:
        print("总和为:",total)
        break
# 第五题
fruits = ["苹果","香蕉","橘子"]
k = 1
for n in fruits:
    print(f"第{k}个:",n)
    k = k + 1
# 目前的代码是为了应付达到出题条件的代码，真实的还差很远，还有坑