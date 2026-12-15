import json
import datetime
import os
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
        except json.JSONDecodeError:
            备份 = FILE + "." + datetime.datetime.now().strftime("%Y%m%d%H%M%S%f") + ".bad"
            os.rename(FILE, 备份)
            print(f"数据文件损坏，已备份为 {备份}，本次用空清单启动")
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
    def due_key(self, p):
        截止 = p[1].get("截止", "")
        if 截止 == "":
            return "9999"
        return 截止
    def sorted_lines(self):
        pairs = []
        for i, t in enumerate(self.todos, 1):
            pairs.append([i, t])
        pairs = sorted(pairs, key=self.due_key)
        result = []
        for p in pairs:
            result.append(self.one_line(p[0], p[1]))
        return result
    def show_sorted(self):
        if self.is_empty():
            print("清单是空的")
            return
        for line in self.sorted_lines():
            print(line)
    def show(self):
        if self.is_empty():
            print("清单是空的")
            return
        for line in self.lines():
            print(line)
    def toggle_done(self, index):
        if index < 1 or index > len(self.todos):
            return None
        t = self.todos[index - 1]
        t["完成"] = not t["完成"]
        self.save()
        return t["完成"]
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
    def update(self,index,new_task, new_due):
        if index<1 or index>len(self.todos):
            return False
        self.todos[index - 1]['任务'] = new_task
        self.todos[index - 1]["截止"] = new_due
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
    def is_overdue(self, t):
        if t["完成"]:
            return False
        截止 = t.get("截止", "")
        if 截止 == "":
            return False
        目标 = datetime.datetime.strptime(截止, "%Y-%m-%d").date()
        今天 = datetime.date.today()
        return (目标 - 今天).days < 0
    def overdue_count(self):
        n = 0
        for t in self.todos:
            if self.is_overdue(t):
                n = n + 1
        return n