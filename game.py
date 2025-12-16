# 这是你的第一个 Python 程序！
# 以 # 开头的行是"注释"，电脑会忽略它们
# 注释是给人看的，帮助理解代码

import random  # 导入随机数模块

print("欢迎来到猜数字游戏！")
print("我心里想了一个 1 到 100 之间的数字")
print("你能猜到是多少吗？")
print()

# 让电脑随机选一个 1-100 的数字
secret_number = random.randint(1, 100)

# 记录猜了多少次
attempts = 0

# 游戏循环 - 一直玩直到猜对
while True:
    # 获取用户输入
    guess = input("请输入你猜的数字: ")

    # 把输入的文字转换成数字
    guess = int(guess)

    # 每猜一次，次数加 1
    attempts = attempts + 1

    # 判断猜得对不对
    if guess < secret_number:
        print("太小了！再试试 ⬆️")
    elif guess > secret_number:
        print("太大了！再试试 ⬇️")
    else:
        print(f"恭喜你猜对了！答案就是 {secret_number}")
        print(f"你一共猜了 {attempts} 次")
        break  # 退出循环，游戏结束
