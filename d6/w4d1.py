total = 0
for i in [1, 2, 3]:
    total = total + i
print(total)

def find(nums, target):
    for n in nums:
        if n == target:
            return True
    return False

print(find([1, 2, 3], 3))

def show(nums):
    for n in nums:
        print(n)

show([1, 2, 3])

try:
    n = int("abc") 
except ValueError:
    print("不是数字")
print("转换成功")
y = 0
for a in [1, 2, 3]:
    for b in ["x", "y"]:
        y = y + 1
    print(a, y)
print("总", y)
#输出4行，第一行1 2;第二行2 4;第三行3 6；第四行总 6，count = count + 1一共执行6次，父类for循环有3项需要跑3次，每跑1次父类其下面的嵌套for都需要跑2两次
coun= 0
for j in [1,2,3]:
    for k in [1,2]:
        coun = coun + 1
        print(f"{j}-{k}")