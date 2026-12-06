# 搞了好久才略懂些，题1
def average(nums):
    total=0
    for i in nums:
        total = total+i
    return total/len(nums)
print(average([80,90,100]))
#题2
def safe_int(text):
    try:
        return int(text)
    except:
        return None
print(safe_int("12"))
print(safe_int("abc"))
#题3
scores = {"张三": 90, "李四": 75}
names = input("请输入你的名字：")
score =scores.get(names)
if scores is None:
    print("查无此人")
else:
    print(f"你的分数是{scores}分")
#题4
fruits =["苹果","香蕉","橘子"]
with open("fruits.txt","w",encoding="utf-8") as f:
    for y in fruits:
        f.write(f"{y}\n")
with open("fruits.txt","r",encoding="utf-8") as f:
    t=1
    for g in f:
        print(f"{t}.{g.strip()}")
        t =t+1
# 有点大脑宕机，不回头 看复习根本想不出来