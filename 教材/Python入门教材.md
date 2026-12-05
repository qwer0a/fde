# Python 入门实用教材

> 配套《FDE 零基础手册》前 4 周使用。
> **本教材所有「输出」都是在这台电脑上用&#x20;**
> `py`
> **&#x20;真跑出来的**
> ，不是手写的想象结果。你照着抄，屏幕上出现的东西应该和这里一字不差。如果不一样，就是代码有出入，不是电脑有问题。



***

## 怎么用这本教材

每个知识点固定四块：



| 块        | 作用                 |
| -------- | ------------------ |
| **写法**   | 语法的准确形状，可以照抄       |
| **真实输出** | 这段代码在这个电脑上跑出来的原样结果 |
| **为什么**  | 它解决什么问题，什么时候该用它    |
| **易错**   | 新手最常踩的坑，以及它报什么错    |

**用法**：写代码卡住时查这里，不要背。第 2 周开始你会反复回来翻 K6 和 K9。

标 **⚠ 先跳过** 的段落现在不用懂，等后面学到自然会懂。



***

# K1　print —— 程序的嘴

## 写法



```
print(要输出的东西)
```

括号里可以放文字、数字、变量、算式。文字要用引号包起来（单引号双引号都行）。

## 真实输出



```
print("你好")          # → 你好
print(1 + 1)           # → 2
print("1" + "1")       # → 11
print(1, 2, 3)         # → 1 2 3
print("2026", "12", "04", sep="-")   # → 2026-12-04
print("A", end="")     # → A（不换行）
print("B")             # → B
```

连着两行 `print("A", end="")` 和 `print("B")`，屏幕上是 `AB` 挤在一行。

## print 的两个隐藏参数：sep 和 end

`print` 其实一直带着两个默认值，你没写它也在用：



```
print(东西1, 东西2, 东西3, sep=" ", end="\n")
#                            ↑分隔符   ↑结尾符
```



* `sep` 决定多个东西**中间**用什么隔开，默认是一个空格

* `end` 决定这一行**结尾**放什么，默认是 `\n`（换行）

所以**每次&#x20;**`print`**&#x20;结束都会自动换行**，不是它 "顺便" 换的，是 `end="\n"` 干的。你现在把 `end` 改掉，就等于把那个自动换行换成了别的东西。

真实输出（每行末尾标了 `<行尾>`，方便你看清到底换没换行）：



```
print("A")
print("B")
# → A<行尾>
# → B<行尾>          默认 end 是换行，所以分两行

print("A", end="")
print("B")
# → AB<行尾>         end 换成"什么都没有"，两行粘成一行

print("A", end=" ")
print("B")
# → A B<行尾>        end 换成空格，中间空一格

print("A", end="---")
print("B")
# → A---B<行尾>      end 想放什么都行
```

循环里最能看出区别：



```
for i in range(1, 4):
    print(i)
# → 1<行尾>
# → 2<行尾>
# → 3<行尾>          竖着三行

for i in range(1, 4):
    print(i, end=" ")
print()
# → 1 2 3 <行尾>     横着一行，末尾那个 print() 是用来补一个换行的
```

`sep` 同理：



```
print(1, 2, 3)             # → 1 2 3
print(1, 2, 3, sep="-")    # → 1-2-3
print("2026", "12", "04", sep="-")   # → 2026-12-04
```

**一句话记住**：`sep` 管中间，`end` 管结尾；不写就是用默认（空格和换行）。

## 为什么

`print` 是程序和人的**唯一出口**。没有它，程序算完什么都不给你看。所以它也是调试的第一工具：不确定某个变量是什么，就 `print` 出来看一眼。这个动作后面会跟你一辈子。

## 易错



| 写法                       | 会怎样                                                         |
| ------------------------ | ----------------------------------------------------------- |
| `print("你好"`             | `SyntaxError`：括号没闭合                                         |
| `print(你好)`              | `NameError: name '你好' is not defined`：没加引号，Python 以为你在叫一个变量 |
| `print("1" + "1")` 想得到 2 | 得到 `11`：带引号的是文字，文字相加是拼接                                     |

**记住这条**：引号里的是**文字**，没引号的是**代码**。`print("1+1")` 输出 `1+1`，`print(1+1)` 输出 `2`。



***

# K2　变量与赋值 `=`

## 写法



```
变量名 = 值
```

`=` 不是 "等于"，是 "**把右边的东西装进左边的盒子**"。盒子的名字随你起，以后叫这个名字就是取出里面的东西。

## 真实输出



```
name = "尘封"
age = 25
print(name, age)     # → 尘封 25

age = 26             # 同一个盒子换了新东西
print(age)           # → 26

x = y = 0
print(x, y)          # → 0 0
```

## 为什么

变量是程序记住东西的唯一方式。`input` 拿到的回答要存起来、循环里要记累加和、后面接口返回的数据要接住 —— 全靠它。

命名规则：字母、数字、下划线，**不能以数字开头**，不能用中文标点，区分大小写（`Age` 和 `age` 是两个盒子）。

## 易错



| 写法                        | 会怎样                                    |
| ------------------------- | -------------------------------------- |
| `2name = "a"`             | `SyntaxError`：不能以数字开头                  |
| `print(nam)`（少个 e）        | `NameError: name 'nam' is not defined` |
| `age = "25"` 然后 `age + 1` | `TypeError`：引号让它变成了文字                  |

**⚠ 一个反直觉的细节**：`a = a + 1` 在 Python 里合法 —— 先算右边（取出 a 加 1），再装回左边。这在循环里天天用，见 K11。



***

# K3　四种基本类型 + `type()`

## 写法



```
type(东西)      # 查这个东西是什么类型
```

## 真实输出



```
print(type(1))       # → <class 'int'>
print(type(1.5))     # → <class 'float'>
print(type("1"))     # → <class 'str'>
print(type(True))    # → <class 'bool'>
```



| 类型      | 中文 | 长相         | 例子                 |
| ------- | -- | ---------- | ------------------ |
| `int`   | 整数 | 没有小数点、没有引号 | `25`、`-7`、`0`      |
| `float` | 小数 | 有小数点       | `1.7`、`0.5`、`25.0` |
| `str`   | 文字 | 有引号        | `"25"`、`"你好"`、`""` |
| `bool`  | 真假 | 只有两个值      | `True`、`False`     |

## 为什么

**类型决定这个值能干什么。** `25 + 1` 能算，`"25" + 1` 直接崩。所以你每拿到一个值，第一个该问的问题是 "它是什么类型"。`type()` 就是回答这个问题的工具，卡住时随手打一行 `print(type(那个东西))`，比猜快一百倍。

## 易错



* `25` 和 `"25"` 在人眼里一样，在 Python 里是两种东西。这是初学者 80% 报错的根源。

* `True` / `False` 首字母必须大写。写 `true` 会 `NameError`。

* `type()` 本身也是要 `print` 才看得见，光写 `type(1)` 什么都不显示。



***

# K4　算术运算符

## 写法与真实输出



```
print(7 + 2)      # → 9     加
print(7 - 2)      # → 5     减
print(7 * 2)      # → 14    乘
print(7 / 2)      # → 3.5   除（结果一定是小数）
print(7 // 2)     # → 3     整除（只留整数部分，不四舍五入）
print(7 % 2)      # → 1     取余（除完剩多少）
print(2 ** 10)    # → 1024  乘方
```

## 为什么

`%` 是这里最值得单独记住的：**它能判断整除**。`n % 2 == 0` 就是偶数，`n % 3 == 0` 就是 3 的倍数。后面做分页、做轮询、判断奇偶，全靠它。

`//` 和 `/` 的差别也常考：`7 / 2` 得 `3.5`，`7 // 2` 得 `3`。

## 易错



* `/` 永远给小数：`4 / 2` 是 `2.0` 不是 `2`。

* `2 ** 10` 是乘方不是异或，别和别的语言搞混。

* 优先级和数学一样：先乘除后加减，不确定就加括号。



***

# K5　input —— 程序的耳朵

## 写法



```
变量 = input("提示语")
```

程序会**停在那里**，等你在终端里打字并按回车，然后把你打的那一行装进变量。

## 真实输出



```
name = input("你叫什么：")
print(name)
```

运行后屏幕显示 `你叫什么：`，光标停住等你。你打 `尘封` 回车，才输出 `尘封`。

**关键事实**：`input()` 拿回来的**永远是文字（str）**，哪怕你打的是 `25`。



```
s = input("随便打：")     # 你打 25
print(type(s))            # → <class 'str'>
```

## 为什么

这是程序和人的**唯一入口**。但正因为它是入口，所有外面进来的东西都不可信 —— 用户会打字母、打小数、直接回车、打空格。所以进来第一件事就是**确认类型、确认内容**，这就是下一节 K6 存在的理由。

## 易错



| 现象              | 原因                               |
| --------------- | -------------------------------- |
| 程序 "卡住" 了、光标不回来 | 正常，它在等你输入。打字回车即可                 |
| 想算术却得到拼接        | 忘记转换类型，见 K6                      |
| 输入带空格，结果多了空格    | `input` 原样接收，必要时用 `.strip()` 去空格 |



***

# K6　类型转换 `int()` / `float()` / `str()`

## 写法



```
int(东西)      # 变成整数
float(东西)    # 变成小数
str(东西)      # 变成文字
```

## 真实输出



```
print(int("25") + 1)       # → 26
print(float("1.3") + 1)    # → 2.3
print(str(25) + "岁")      # → 25岁
print(int(1.9))            # → 1      （直接砍掉小数，不四舍五入）
```

失败的三种，报错原文：



```
int("1.3")    # → ValueError: invalid literal for int() with base 10: '1.3'
int("abc")    # → ValueError: invalid literal for int() with base 10: 'abc'
"25" + 1      # → TypeError: can only concatenate str (not "int") to str
```

## 为什么

**这是本教材最重要的一节。** 现实里所有数据从外部进来（键盘输入、文件、接口）都是文字，要参与计算必须显式转换；算完要拼进一句话里，又得转回文字。这就是 "类型转换" 存在的全部理由。

**报错的区别要背下来：**



| 报错           | 含义          | 人话                    |
| ------------ | ----------- | --------------------- |
| `ValueError` | 类型对，**值**不行 | 我确实拿到了文字，但这段文字不是合法的整数 |
| `TypeError`  | **类型**根本不匹配 | 文字和数字没法相加，你得先转        |

`int` 只认整数写法，碰到小数点就 `ValueError`。拿不准就 `float`，它接受 `"25"` 也接受 `"1.3"`。

## 易错



* `int("1.3")` 必崩。要先 `float("1.3")` 再 `int()`，或者直接就用 `float`。

* `int(1.9)` 是 `1`，不是 `2`。要四舍五入用 `round(1.9)` 得 `2`。

* `round` 有个怪癖：`round(1.5)` 和 `round(2.5)` 都是 `2`（不是四舍五入，是 "四舍六入五成双"）。做钱相关的计算别靠 `round`，这个坑后面 W6 会专门处理。



***

# K7　f-string —— 把变量塞进话里

## 写法



```
f"前面的字 {变量或算式} 后面的字"
```

字符串前面加一个 `f`，里面的大括号 `{}` 就变成**插口**：里面的东西会被算一遍，结果转成文字放进去。

## 真实输出



```
name = "尘封"
age = 25

print(f"{name} 明年 {age + 1} 岁")   # → 尘封 明年 26 岁
print(f"{1 + 1}")                   # → 2
print(f"身高 {1.7} 米")              # → 身高 1.7 米

price = 9.876
print(f"{price:.2f}")               # → 9.88
```

对比不用 f 的写法：



```
print("我今年 " + age + " 岁")        # → TypeError
print("我今年 " + str(age) + " 岁")   # → 我今年 25 岁
print(f"我今年 {age} 岁")             # → 我今年 25 岁
```

## 为什么

它是**拼接的免手动机器**。不用 f，每个数字都得手动 `str()` 包一层，少包一个就 `TypeError`。用 f，数字、算式、函数结果都能直接往里放，Python 自己处理转换。

`{price:.2f}` 是保留两位小数，做金额、做报表天天用。

## 易错



* **忘写&#x20;**`f`：`print("{name}")` 会原样输出 `{name}`。这个错非常隐蔽 —— 不报错，只是结果不对。

* 大括号里写引号要小心：`f"{name}"` 对，`f"{"name"}"` 在旧版本会报错。

* `f` 和引号之间不能有空格。



***

# K8　比较运算符与布尔值

## 写法与真实输出



```
print(3 > 2)        # → True
print(3 == 3)       # → True
print(3 != 3)       # → False
print(60 >= 60)     # → True
print("a" == "a")   # → True
```



```
print(True and False)   # → False    两个都真才真
print(True or False)    # → True     一个真就真
print(not True)         # → False    取反
```



| 符号        | 含义          | 注意               |
| --------- | ----------- | ---------------- |
| `==`      | 等于          | **两个等号**，一个等号是赋值 |
| `!=`      | 不等于         |                  |
| `>=` `<=` | 大于等于 / 小于等于 | 等号在后面            |
| `>` `<`   | 大于 / 小于     |                  |

## 为什么

比较运算的结果是 `bool`（`True` / `False`），而 `bool` 正是 `if` 要吃的东西 —— 下一节的全部前提。

## 易错



* `=`**&#x20;和&#x20;**`==`**&#x20;搞混**是最常见的错。`if score = 60:` 会直接 `SyntaxError`，Python 这里保护了你；但 `if score == 60` 写成 `if score` 就完全变意思了（判断 "是不是非零"，永远为真）。

* 文字比较也分大小写：`"A" == "a"` 是 `False`。

* 数字和文字比较不报错但结果反直觉：`"25" == 25` 是 `False`（类型不同）。所以先转类型再比较。



***

# K9　if /elif/else 与缩进

## 写法



```
if 条件1:
    条件1成立时做的事
elif 条件2:
    条件1不成立、条件2成立时做的事
else:
    前面全不成立时做的事
```

**冒号不能省，下一行必须缩进 4 格（一个 Tab）。**

## 真实输出



```
score = int(input("你得了多少分："))

if score >= 85:
    print("优秀")
elif score >= 60:
    print("及格")
else:
    print("不及格")
```



| 输入   | 输出  |
| ---- | --- |
| `90` | 优秀  |
| `60` | 及格  |
| `30` | 不及格 |

## 为什么

**这是 "程序会思考" 的起点。** 逻辑是漏斗，从上往下检查，**命中一个就出去，后面不再看**。所以顺序至关重要：

如果写成 `if score >= 60` 在前、`>= 85` 在后，那么 `90` 会在第一关就被判成 "及格"，永远到不了 "优秀"。**这条 bug 不报错，只是答错**，最难查。

缩进不是排版好看，是**语法**。Python 用缩进标记 "哪些行属于这个 if"，没有大括号兜底，所以缩进错了程序的意思就变了。

## 易错



| 现象             | 报错原文                                                                          | 原因                        |
| -------------- | ----------------------------------------------------------------------------- | ------------------------- |
| 冒号后没缩进         | `IndentationError: expected an indented block after 'if' statement on line 2` | if 下面必须有缩进块               |
| 忘了冒号           | `SyntaxError: expected ':'`                                                   | 语法错，程序一行都不执行              |
| 缩进空格数不一致       | `IndentationError: unindent does not match any outer indentation level`       | 混用了 Tab 和空格，统一用 4 空格      |
| 该用 `==` 用了 `=` | `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`   | 注意这版 Python 会主动提示你改成 `==` |

**SyntaxError / IndentationError 在程序跑起来之前就会被发现，看到它们别去找逻辑，直接找标点、括号、缩进。**



***

# K10　for 循环与 range

## 写法



```
for 变量 in range(...):
    每一圈要做的事（缩进）
```

## 真实输出



```
for i in range(1, 6):
    print(i, end=" ")
# → 1 2 3 4 5

for i in range(5):
    print(i, end=" ")
# → 0 1 2 3 4

for i in range(1, 11, 3):
    print(i, end=" ")
# → 1 4 7 10
```

> 这里的 
>
> `end=" "`
>
>  就是 K1 里说的那个参数：不加它，每个数字会各占一行；加了它，数字横着排一排。

`range` 的三种写法：



| 写法                | 含义                 | 结果        |
| ----------------- | ------------------ | --------- |
| `range(5)`        | 从 0 数 5 个          | 0,1,2,3,4 |
| `range(1, 6)`     | 从 1 到 6，**不含 6**   | 1,2,3,4,5 |
| `range(1, 11, 3)` | 从 1 开始，每次加 3，不到 11 | 1,4,7,10  |

## 为什么

循环是 "同一件事重复做" 的唯一办法。手工写十行 `print` 谁都会，写一万行就不行。`for` 让你写一行、跑一万次。

`i` 这个变量每圈都会被换掉：第一圈 `i` 是 1，第二圈 2…… 缩进里的代码就跟着处理不同的值。

## 易错



* `range(1, 6)`**&#x20;不含 6**，这是记错率最高的一条。要 1 到 6 就写 `range(1, 7)`。

* 忘了冒号 → `SyntaxError: expected ':'`。

* 循环里的代码没缩进 → `IndentationError`。

* 循环结束后想用 `i`，它保留的是最后一圈的值，不是 "循环里所有的值"。要收集每个值，得用列表（W2 学）。



***

# K11　累加模式：第一个真正的 "程序套路"

## 写法



```
total = 0                    # ① 先准备一个空盒子
for i in range(1, 11):
    total = total + i        # ② 每圈往里加（缩进里）
print(total)                 # ③ 循环结束后才看结果（缩进外）
```

## 真实输出



```
# → 55
```

## 为什么

这四行是**所有统计类程序的祖宗**：求和、计数、找最大值、拼字符串，形状完全一样 —— 先备一个初始值，循环里更新它，循环外看结果。

理解它的关键在于**缩进的内外**：



* `total = total + i` 在缩进里 → 每圈执行 10 次

* `print(total)` 在缩进外 → 只执行 1 次

如果你把 `print` 也缩进进去，会打出 1、3、6、10、15…… 十个中间结果。**这个差别不是风格问题，是逻辑问题。**

## 易错



* `total` 忘了先定义 → `NameError: name 'total' is not defined`。

* 把 `total = 0` 写进循环里 → 每圈清零，最后结果永远是最后一个数。

* `print` 缩进错位置 → 输出一堆中间值。



***

# K12　列表 list —— 一列东西

## 写法



```
变量 = [元素1, 元素2, 元素3]
变量[序号]              # 取第几个（从 0 开始数）
```

## 真实输出



```
nums = [3, 1, 2]
print(nums)              # → [3, 1, 2]
print(nums[0], nums[-1], len(nums))   # → 3 2 3

nums.append(5)           # 往末尾加一个
print(nums)              # → [3, 1, 2, 5]

nums.sort()              # 原地排序（小的在前）
print(nums)              # → [1, 2, 3, 5]

print(nums[0:2])         # → [1, 2]      取第 0、1 个，不含 2

nums[0] = 9              # 直接改
print(nums)              # → [9, 2, 3, 5]

for n in nums:
    print(n, end=" ")    # → 9 2 3 5
```

## 为什么

**列表解决 "一列同类的东西" 这个问题。** 十个学生、一百条日志、一万行数据，都不能用十个变量名去装，装不了。列表让它们排成一队，用 "第几个" 去取。

三个必须记住的属性：



* **从 0 开始数**：第一个是 `[0]`，不是 `[1]`

* `[-1]`**&#x20;是最后一个**，`[-2]` 是倒数第二个

* `len()`**&#x20;数个数**，`nums[0:2]` 是切片（含头不含尾，和 `range` 一个规矩）

## 易错



| 现象                       | 报错原文                                  | 原因                     |
| ------------------------ | ------------------------------------- | ---------------------- |
| 取超了范围                    | `IndexError: list index out of range` | 3 个元素你取 `[10]`         |
| `nums.sort()` 想拿到新列表     | 它返回 `None`，但 `nums` 本身被改了             | `sort` 是 "原地" 操作，别接返回值 |
| `nums[0]` 取到 3 却以为是第 1 个 | ——                                    | 从 0 数，这是设计不是 bug       |



***

# K13　字典 dict —— 按名字取东西

## 写法



```
变量 = {"键1": 值1, "键2": 值2}
变量["键"]
```

## 真实输出



```
p = {"name": "尘封", "age": 25}
print(p["name"])                    # → 尘封

p["city"] = "重庆"                  # 加一对
print(p)                            # → {'name': '尘封', 'age': 25, 'city': '重庆'}

print(p.get("job", "没有这个键"))    # → 没有这个键
print(p.keys())                     # → dict_keys(['name', 'age', 'city'])

for k, v in p.items():
    print(k, "=", v)
# → name = 尘封
# → age = 25
# → city = 重庆
```

## 为什么

**列表按 "第几个" 取，字典按 "叫什么" 取。** 后面你接的所有接口返回、所有配置、每一行数据库记录，几乎都是字典 —— 因为现实里的数据都有名字，不是有编号。

`p.get("job", "没找到")` 是安全取法：键不存在时给你一个默认值，不崩。**读外部数据一律用&#x20;**`get`**，不要用&#x20;**`p["job"]`**。**

## 易错



| 现象     | 报错原文                             |
| ------ | -------------------------------- |
| 取不存在的键 | `KeyError: 'job'`                |
| 键写成数字  | `p[0]` 不等于 `p["0"]`，报 `KeyError` |

遍历时 `.items()` 一次拿键和值，`.keys()` 只拿键，`.values()` 只拿值。



***

# K14　字符串常用方法

## 真实输出



```
s = "  Hello FDE  "

print(repr(s.strip()))                  # → 'Hello FDE'   （去掉首尾空格）
print(s.strip().upper())                # → HELLO FDE
print(s.strip().lower())                # → hello fde
print(s.strip().replace("Hello", "Hi")) # → Hi FDE

print("a,b,c".split(","))               # → ['a', 'b', 'c']   切成列表
print("-".join(["a", "b", "c"]))        # → a-b-c             拼成字符串

print("abc".startswith("a"), "abc".endswith("z"))   # → True False
print(len("  Hello FDE  "))             # → 13
print("hello".count("l"))               # → 2
print("abc"[0], "abc"[-1])              # → a c
```

## 为什么

字符串是最脏的数据类型 —— 用户输入带空格、带换行、大小写乱、分隔符不统一。这四个方法（`strip` / `split` / `replace` / `lower`）能解决 80% 的清洗问题，后面做数据处理天天用。

`split` 和 `join` 是一对反向操作：一个把字符串切散，一个把列表粘起来。

## 易错



* **方法不改变原字符串**：`s.strip()` 返回新的，`s` 本身没变。要生效得 `s = s.strip()`。这是和 `list.sort()` 最大的不同（那个是原地改）。

* `split()` 不传参数时按任意空白切；`split(",")` 只按逗号切。

* `join` 的调用顺序反直觉：`"-".join(列表)`，分隔符在前。



***

# K15　while / break / continue

## 写法



```
while 条件:
    条件为真就一直重复的事
```

## 真实输出



```
i = 1
while i <= 3:
    print(i, end=" ")
    i = i + 1
# → 1 2 3
```



```
for x in range(1, 6):
    if x == 3:
        break          # 直接跳出整个循环
    print(x, end=" ")
# → 1 2
```



```
for x in range(1, 6):
    if x % 2 == 0:
        continue       # 跳过这一圈，继续下一圈
    print(x, end=" ")
# → 1 3 5
```

## 为什么

`for` 是 "我知道要转几圈"，`while` 是 "转到条件不成立为止"—— 比如 "一直问用户，直到他输入 quit"。真实程序里大量是后者。

`break` 是**整个退出**，`continue` 是**跳过这一圈接着下一圈**。两个词别记反。

## 易错



* **死循环**：忘了 `i = i + 1`，条件永远为真，终端刷屏。按 `Ctrl+C` 强制停。

* `for` 里用 `break` 之后，循环外拿不到 "完整跑完" 的信号 —— 后面学 `for...else` 再说。

* `while` 的条件里变量没更新，是最常见的死循环成因。



***

# K16　函数 def —— 把一段逻辑封起来

## 写法



```
def 函数名(参数1, 参数2):
    ...
    return 结果
```

## 真实输出



```
def add(a, b):
    return a + b
print(add(2, 3))          # → 5

def greet(name="同学"):    # 默认参数
    return f"你好，{name}"
print(greet())            # → 你好，同学
print(greet("尘封"))       # → 你好，尘封

def nothing():
    print("我做了件事")
r = nothing()             # → 我做了件事
print("返回值是:", r)      # → 返回值是: None

def stats(ns):
    return len(ns), sum(ns)
print(stats([1, 2, 3]))   # → (3, 6)    返回多个值，实际是个元组
```

## 为什么

函数解决的是 "这段逻辑我要用第二次"。复制粘贴三次以上，就该封成函数 —— 改的时候只改一处。

`return`**&#x20;和&#x20;**`print`**&#x20;是两件事**，这是初学者最大的坎：



* `print` 是**往外说给人看**，说完了东西就没了

* `return` 是**把结果交回给调用者**，程序后续能接着用

一个函数不写 `return`，它就返回 `None`。上面 `nothing()` 就是这个情况。

## 易错



| 现象                                    | 原因                                                        |
| ------------------------------------- | --------------------------------------------------------- |
| `x = add(2, 3)` 然后 `print(x + 1)` 得 6 | 正常，`return` 给了 5                                          |
| `print` 里写了结果却没 `return`，外面拿到 `None`  | 只打印了，没交回                                                  |
| `def` 忘了冒号 / 函数体没缩进                   | `SyntaxError` / `IndentationError`                        |
| 参数个数不对                                | `TypeError: add() missing 1 required positional argument` |



***

# K17　文件读写

## 写法



```
with open("文件名", "w", encoding="utf-8") as f:   # w=写入（会清空）
    f.write("内容\n")

with open("文件名", "r", encoding="utf-8") as f:   # r=读取
    print(f.read())

with open("文件名", "a", encoding="utf-8") as f:   # a=追加
    f.write("再来一行\n")
```

## 真实输出



```
with open("demo.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")

with open("demo.txt", "r", encoding="utf-8") as f:
    print(f.read())
# → 第一行
# → 第二行

with open("demo.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(repr(line))
# → '第一行\n'
# → '第二行\n'
```

## 为什么

`with`**&#x20;是必须用的写法**，它保证文件用完自动关掉。不写 `with` 就得手动 `f.close()`，忘了关就是资源泄漏 —— 面试会问，工作会出事。

三种模式的差别：`w` 会**清空原文件**再写，`a` 是**加到末尾**，`r` 是读。搞错 `w` 和 `a` 会把数据冲掉。

`encoding="utf-8"` 在 Windows 上**必须写**，否则中文可能变成乱码或报 `UnicodeDecodeError`。

`repr(line)` 能看见每行末尾的 `\n`—— 这解释了为什么 `print` 输出时每行之间有空行（`\n` + print 自己加的换行）。

## 易错



* 文件不存在还 `r` → `FileNotFoundError: [Errno 2] No such file or directory: 'xxx.txt'`

* 忘了 `encoding="utf-8"` → 中文乱码

* `w` 模式打开已存在的文件 → 内容瞬间清空，无法撤销



***

# K18　try /except —— 接住报错

## 写法



```
try:
    可能出错的代码
except 错误类型:
    出错时怎么办
```

## 真实输出



```
try:
    int("abc")
except ValueError:
    print("输入不合法，已拦住")
# → 输入不合法，已拦住

try:
    print(1 / 0)
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)
# → ZeroDivisionError: division by zero

def safe_int(s, default=0):
    try:
        return int(s)
    except ValueError:
        return default
print(safe_int("25"), safe_int("abc"))
# → 25 0
```

## 为什么

前面所有报错都是 "程序崩了"。`try` 是唯一能让程序**崩了还继续跑**的东西 —— 用户输错不该让整个服务挂掉。

`as e` 把错误对象接住，能拿到原始错误文字，方便打日志。

## 易错



* `except:`**&#x20;什么都不写会吞掉所有错误**，包括你自己的代码 bug。永远写具体类型（`ValueError`、`KeyError`）。

* 把整个程序包进一个 `try` → 出错时你不知道哪儿出的。范围要小，越小越好。

* `try` 里做的事太多，出错后状态可能已经乱了一半。原则：**只包真正会出错的那一行**。



***

# K19　SQLite —— 用 SQL 存数据

> 这是 W5 开始的内容，现在先看个样子，不用会写。

## 写法



```
import sqlite3

conn = sqlite3.connect("数据.db")     # 文件数据库；":memory:" 是内存里的临时库
cur = conn.cursor()
cur.execute("CREATE TABLE 表名 (列1 类型, 列2 类型)")
cur.execute("INSERT INTO 表名 (列1, 列2) VALUES (?, ?)", ("值1", "值2"))
conn.commit()                          # 写入必须 commit，否则不落盘
cur.execute("SELECT 列1, 列2 FROM 表名 WHERE 条件")
rows = cur.fetchall()
conn.close()
```

## 真实输出



```
import sqlite3
conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE student (id INTEGER PRIMARY KEY, name TEXT, score INTEGER)")
cur.executemany("INSERT INTO student (name, score) VALUES (?, ?)",
                [("尘封", 90), ("小明", 75)])
conn.commit()

cur.execute("SELECT id, name, score FROM student")
for row in cur.fetchall():
    print(row)
# → (1, '尘封', 90)
# → (2, '小明', 75)

cur.execute("SELECT name, score FROM student WHERE score >= 80")
print(cur.fetchall())
# → [('尘封', 90)]
```

## 为什么

前三天的数据都在内存里，程序一关就没了。数据库解决 "**关掉还在**"。SQLite 是唯一不用装服务、不用配账号的数据库 —— 一个文件就是整个库，所以选它给你入门。后面 W16 装 Docker 之后换 PostgreSQL，SQL 语法几乎一样。

注意 `?` 这个占位符：**永远用它传值，不要用字符串拼接 SQL**（拼字符串会导致 SQL 注入，是安全红线，W11 会专门讲）。

## 易错



* 忘了 `conn.commit()` → 插入了但查不到，程序一关全没

* `fetchall()` 返回的是**元组列表**，不是字典 —— 取值靠下标 `row[1]`

* 表已存在还 `CREATE TABLE` → `OperationalError: table student already exists`



***

# 附录 A　报错速查表

看到报错先做三件事：**① 只看最后一行　② 抄出英文关键词　③ 拿关键词 + 一句人话去查或问**。



| 报错关键词                                                     | 中文意思       | 通常原因                      | 去哪修            |
| --------------------------------------------------------- | ---------- | ------------------------- | -------------- |
| `SyntaxError: expected ':'`                               | 少冒号        | if/for 后忘写 `:`            | 该行末尾           |
| `SyntaxError: invalid syntax`                             | 语法不合法      | 括号不配对、用了中文标点              | 报错行的前一行也要看     |
| `IndentationError: expected an indented block`            | 该缩进没缩进     | 冒号后直接顶格                   | 下一行开头          |
| `IndentationError: unindent does not match...`            | 缩进对不齐      | Tab 和空格混用                 | 全选后统一转空格       |
| `NameError: name 'xxx' is not defined`                    | 这个名字不存在    | 拼错、没赋值、引号忘了加              | 查拼写和赋值顺序       |
| `ValueError: invalid literal for int()`                   | 这段文字不是合法整数 | 输入了字母或小数还硬转 `int`         | 换 `float` 或先校验 |
| `TypeError: can only concatenate str (not "int") to str`  | 文字不能和数字相加  | 忘了 `str()` 或忘了 `f`        | 用 f-string     |
| `TypeError: 'xxx' object is not callable`                 | 这东西不能当函数用  | 变量名撞了函数名（如 `print = 1`）   | 改名             |
| `TypeError: add() missing 1 required positional argument` | 少传参数       | 函数要 2 个你给了 1 个            | 补参数            |
| `IndexError: list index out of range`                     | 下标超范围      | 列表 3 个元素取了 `[10]`         | 先看 `len()`     |
| `KeyError: 'xxx'`                                         | 字典里没这个键    | 键名拼错，或该用 `.get()`         | 见 K13          |
| `FileNotFoundError: [Errno 2] No such file or directory`  | 文件不存在      | 路径错，或终端不在那个目录             | 先 `dir` 看目录    |
| `ZeroDivisionError: division by zero`                     | 除以零        | 分母算出来是 0                  | 加判断            |
| `OperationalError: table xxx already exists`              | 表已存在       | 重复建表                      | 换表名或先删表        |
| `UnicodeDecodeError`                                      | 解码失败       | 文件不是 utf-8，或没写 `encoding` | 见 K17          |

**中文全角标点**是隐形杀手：`（`、`"`、`：`、`，` 都会导致 `SyntaxError`。输入法切到英文再写代码。



***

# 附录 B　最容易混的七组



| 混点                               | 区别                              |
| -------------------------------- | ------------------------------- |
| `=` / `==`                       | 赋值 / 判断相等                       |
| `25` / `"25"`                    | 整数 / 文字，长得一样但完全不同               |
| `int` / `float`                  | 只认整数 / 都认，但结果带 `.0`             |
| `print` / `input`                | 往外说 / 往里听，input 拿回的一定是文字        |
| 缩进内 / 缩进外                        | 每圈做 / 只做一次                      |
| `print(x)` / `print(x, end=" ")` | 每次打完自动换行 / 打完后停在原地，接着往后写        |
| `sep` / `end`                    | 管多个值**中间**用什么隔开 / 管这一行**结尾**放什么 |



***

# 附录 C　自测（答案都在上面章节里）



1. `print("1" + "1")` 输出什么？为什么不是 2？

2. `int("1.3")` 会怎样？怎么改才对？

3. `7 / 2` 和 `7 // 2` 分别是什么？

4. `input()` 拿回来的类型是什么？

5. 忘写 f 的 `print("{name}")` 会输出什么？

6. `range(1, 5)` 会数到几？

7. 为什么 `if score >= 60` 不能写在 `if score >= 85` 前面？

8. `total = total + i` 放在缩进外会怎样？

9. `ValueError` 和 `TypeError` 的区别？

10. 看到 `IndentationError` 该去哪一行找问题？

11. `nums.sort()` 之后 `print(nums.sort())` 为什么会打出 `None`？

12. 字典取不存在的键，用 `[]` 和用 `.get()` 有什么区别？

13. `s.strip()` 之后 `s` 变了吗？

14. `break` 和 `continue` 的区别？

15. 函数里只 `print` 不 `return`，调用者拿到的是什么？

16. 打开文件为什么必须写 `encoding="utf-8"`？

17. `except:` 什么都不写有什么风险？

18. SQLite 插入数据后忘了 `commit()` 会怎样？



***

## 这本教材会长大

每学一个新语法，就往这本加一节，格式不变：**写法 → 真实输出 → 为什么 → 易错**。

**已收（K1–K19）**：print、变量、类型、运算符、input、类型转换、f-string、比较与布尔、if/elif/else、for/range、累加模式、列表、字典、字符串方法、while/break/continue、函数 def、文件读写、try/except、SQLite。

**排队的**：模块与 `import`、类与对象（W3）、虚拟环境与依赖管理、`requests` 调接口（W6）、FastAPI 写服务（W8 起）、日志 `logging`（W3）、pytest 写测试、`git` 分支与冲突。

看不懂的地方，就把那一段贴给我，我拆开讲。