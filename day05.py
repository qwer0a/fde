i = 1
answer = 7
while i<=3:
    guess = int(input("猜一个数："))
    if guess == answer:
        print("猜对了")
        break
    else:
        print("猜错了")
        i=i+1
else:
    print("游戏结束")