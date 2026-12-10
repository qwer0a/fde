class cun:
    def __init__(self):
        self.dongxi = []
    def jia(self,东西):
        self.dongxi.append(东西)
    def shu(self):
        return len(self.dongxi)
c = cun()
print(len(c.dongxi))

c = cun()
c.jia("苹果")
c.jia("香蕉")
c.jia("橘子")
print(len(c.dongxi))
   
c = cun()
c.jia("苹果")
c.jia("香蕉")
print(c.shu())

c1 = cun()
c1.jia("苹果")
c1.jia("香蕉")
c2 = cun()
c2.jia("橘子")
print(c1.shu(), c2.shu())
