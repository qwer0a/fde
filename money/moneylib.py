import json
FILE = "money.json"

class MoneyList:
    def __init__(self):
        self.记录 = self.load()
    def load(self):
        try:
            with open(FILE,"r",encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    def save(self):
        with open(FILE,"w",encoding="utf-8") as f:
            json.dump(self.记录,f,ensure_ascii=False,indent=2)
    def add(self,项目,金额,类型,日期):
        账面  = {"项目":项目,"金额":金额,"类型":类型,"日期":日期}
        self.记录.append(账面)
        self.save()
    def lines(self):
        输出内容 = []
        for i,t in enumerate(self.记录,1):
            输出内容.append(f"{i}. [{t["类型"]}] {t["项目"]}  {t["金额"]//100}.{t["金额"]%100:02d} 元  {t["日期"]}")
        return 输出内容
    def show(self):
        if len(self.记录) ==0:
            print("还没有记录")
            return 
        for i in self.lines():
            print(i)
账 = MoneyList()
账.show()
