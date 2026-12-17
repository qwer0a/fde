import json
import os
import datetime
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
        except json.JSONDecodeError:
            备份名 = FILE + "." + datetime.datetime.now().strftime("%Y%m%d%H%M%S%f") + ".bad"
            os.rename(FILE, 备份名)
            print(f"数据文件坏了，已备份为 {备份名}，本次用空清单启动")
            return []
    def save(self):
        with open(FILE,"w",encoding="utf-8") as f:
            json.dump(self.记录,f,ensure_ascii=False,indent=2)
    def add(self,项目,金额,类型,日期):
        账面  = {"项目":项目,"金额":金额,"类型":类型,"日期":日期}
        self.记录.append(账面)
        self.save()
    def 显示规范(self,i,t):
        return f"{i}. [{t["类型"]}] {t["项目"]}  {t["金额"]//100}.{t["金额"]%100:02d} 元  {t["日期"]}"
    def search_lines(self, 关键词):
        列表 = []
        for i,t in enumerate(self.记录,1):
            if 关键词 in t["项目"]:    
                列表.append(self.显示规范(i,t))
        return 列表
    def lines(self):
        输出内容 = []
        for i,t in enumerate(self.记录,1):
            输出内容.append(self.显示规范(i,t))
        return 输出内容
    def show(self):
        if len(self.记录) ==0:
            print("还没有任何记录")
            return 
        for line in self.lines():
            print(line)
    def total(self):
        总收入 = 0
        总支出 = 0
        for i in self.记录:
            if i["类型"] == "收入":
                总收入 = 总收入 + int(i["金额"])
            elif i["类型"]== "支出":
                总支出 = 总支出 + int(i["金额"])
        return 总收入,总支出
    def summary(self):
        y = self.total()
        print(f"总收入: {int(y[0])//100}.{int(y[0])%100:02d} 元")
        print(f"总支出: {int(y[1])//100}.{int(y[1])%100:02d} 元")
        结余 = int(y[0]) - int(y[1])
        if 结余 < 0:
            符号 = "-"
            绝对 = -结余
        else:
            符号 = ""
            绝对 = 结余
        print(f"结余: {符号}{绝对 // 100}.{绝对 % 100:02d} 元")
    def delete(self, index):
        if index < 1 or index > len(self.记录):
            return None
        x = self.记录.pop(index - 1)
        self.save()
        return x
    def update(self, index, 项目, 金额, 类型, 日期):
        if index < 1 or index > len(self.记录):
            return False
        账面 = {"项目": 项目, "金额": 金额, "类型": 类型, "日期": 日期}
        self.记录[index - 1] = 账面
        self.save()
        return True
    