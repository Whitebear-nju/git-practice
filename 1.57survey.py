print("="*30)
print("南大工龄调查")
print("="*30)

name = input("你的名字：")
years = int(input("你在南大工作几年了："))
birth = int(input("你是哪年出生的:"))
age = 2026-birth
percent = years/age

print()
print("问卷调查结果")
print("="*30)
print(f"姓名：{name}")
if age < 18:
    print("年龄小于18岁")
print(f"工龄：{years}")
print(f"从出生开始在南大工作的时间占比：{percent:.2f}")