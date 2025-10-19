from random import randint
from time import sleep
right_number=randint(1,100)
counter=0
guess_number=None
while guess_number !=right_number:
    guess_number=int(input(f"""
    猜一个[1,100]的随机数
    请输入你的第{counter+1}次猜测"""))
    counter+=1
    if guess_number>right_number:
        print("猜大了")
    elif guess_number<right_number:
        print("猜小了")
    else:break
print(f"哥们蒙了{counter}次终于猜对了！")
sleep(1000000)
