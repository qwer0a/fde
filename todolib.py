import json
file = "mytodo.json"
def load_todos():
    try:
        with open(file,"r",encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_todos(todos):
    with open(file,"w",encoding="utf-8") as f:
        json.dump(todos,f,ensure_ascii=False,indent=2)
def add_todo(todos,task):
    todos.append({"任务":task,"完成":False})
    save_todos(todos)
    return todos
def show_todos(todos):
    if len(todos) == 0:
        print("清单是空的")
        return
    k=1
    for t in todos:
        if t["完成"]:
            mark = "[x]"
        else:
            mark = "[ ]"
        print(f"{k}.{mark}{t["任务"]}")
        k=k+1
def mark_done(todos,index):
    if index<1 or index >len(todos):
        print("没有这一项")
        return todos
    else:
        todos[index-1]["完成"] = True
        save_todos(todos)
        return todos