
with open("note.txt","a",encoding="utf-8") as f:
    for nums in range(3):
        i = input("请输入你的内容")
        f.write(f"{i}\n")
with open("note.txt","r",encoding="utf-8") as f:
    print(f.read())