# 题7
class B:
    def __init__(self):
        self.v = 10
    def jian(self, k):
        self.v = self.v - k

p = B()
q = B()
p.jian(3)
q.jian(1)
print(p.v, q.v)
#输出7，9
# 题8
class B:
    def __init__(self):
        self.s = ""
    def jia(self, w):
        self.s = self.s + w

x = B()
x.jia("A")
x.jia("B")
print(x.s)
#输出AB
# 题9
class B:
    def __init__(self):
        self.v = 1
    def ti(self):
        self.v = self.v * 2

x = B()
x.ti()
x.ti()
print(x.v)
#输出4