import json
class lei:
    def __init__(self):
        self.todos = self.load()
    def search(self,keyword):
        y=0
        for i,t in enumerate(self.todos,1):
            if keyword in t.get('任务',''):
                y = y+1
                if t['完成']:
                    mark = '[x]'
                else:
                    mark = '[ ]'
                print(f"{i}. {mark} {t['任务']}")
        return y
