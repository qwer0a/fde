names = ["张三", "李四", "王五"]
print(names[0])
print(names[2])
print(len(names))
for n in names:
    print(f"你好，{n}")
names.append("赵六")
print(names[3])
nums =[3, 8, 1, 10, 7]
total = 0
for n in nums:
    total = total + n
print(total,max(nums),min(nums))