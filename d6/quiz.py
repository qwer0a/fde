#题1
class A:
    def __init__(self):
        self.x = 1

a = A()
a.x = a.x + 1
print(a.x)
#输出：2
#题2
class A:
    def __init__(self):
        x = 1
        x = x + 1
        print(x)

a = A()
print(a.x)
#出错
#题3
class A:
    def __init__(self):
        self.n = []
    def add(self, t):
        self.n.append(t)

a = A()
b = A()
a.add("x")
print(len(a.n), len(b.n))
#输出0，1
#题4
class A:
    def __init__(self):
        self.n = 0
    def jia(self):
        self.n = self.n + 1

a = A()
a.jia()
a.jia()
a.jia()
print(a.n)
#输出1，1，1
#题5
class A:
    def __init__(self):
        self.n = 0
    def jia(self):
        n = 0
        n = n + 1

a = A()
a.jia()
a.jia()
print(a.n)
#出错
#题6
class A:
    def __init__(self):
        self.n = []

a = A()
b = a
a.n.append("x")
print(len(b.n))
#输出1