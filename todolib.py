import json
import datetime
FILE = "mytodo.json"


class TodoList:
    def __init__(self):
        self.todos = self.load()
    def load(self):
        try:
            with open(FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
    def save(self):
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(self.todos, f, ensure_ascii=False, indent=2)
    def add(self, task,due=""):
        self.todos.append({"任务": task, "完成": False,"创建":datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),"截止":due,})
        self.save()
    def is_empty(self):
        return len(self.todos) == 0
    def mark_of(self, t):
        if t["完成"]:
            return "[x]"
        return "[ ]"
    def due_text(self, t):
        截止日期 = t.get("截止", "")
        if 截止日期 == "":
            return "未设截止"
        目标 = datetime.datetime.strptime(截止日期, "%Y-%m-%d").date()
        今天 = datetime.date.today()
        差 = 目标 - 今天
        if 差.days > 0:
            return f"剩 {差.days} 天"
        elif 差.days == 0:
            return "今天到期"
        else:
            return f"已过 {-差.days} 天"
    def one_line(self, i, t):
        return f"{i}. {self.mark_of(t)} {t['任务']}({t.get('创建','时间未知')})[{self.due_text(t)}]"
    def lines(self):
        result = []
        for i, t in enumerate(self.todos, 1):
            result.append(self.one_line(i, t))
        return result
    def show(self):
        if self.is_empty():
            print("清单是空的")
            return
        for line in self.lines():
            print(line)
    def mark_done(self, index):
        if index < 1 or index > len(self.todos):
            return False
        self.todos[index - 1]["完成"] = True
        self.save()
        return True
    def count(self):
        g=0
        for l in self.todos:
            if not l["完成"]:
                g =g+1
        return g
    def delete(self,index):
        if index<1 or index > len(self.todos):
            return None
        x = self.todos.pop(index-1)
        self.save()
        return x
    def update(self,index,new_task):
        if index<1 or index>len(self.todos):
            return False
        self.todos[index - 1]['任务'] = new_task
        self.save()
        return True
    def search_lines(self, keyword):
        result = []
        for i, t in enumerate(self.todos, 1):
            if keyword in t["任务"]:
                result.append(self.one_line(i, t))
        return result
    def search(self,keyword):
        lines = self.search_lines(keyword)
        for line in lines:
            print(line)
        return len(lines)