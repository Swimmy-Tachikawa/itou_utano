"""ch4_ex04.py
引数で指定された年が、うるう年かどうかを判定する関数「check_leap_year」を定義し、実行してみましょう。
引数にはシェルから入力した数字を渡すようにしてください。

うるう年のルール：
・4で割り切れる年はうるう年である
・ただし、その年が100でも割り切れる場合はうるう年ではない
・ただし、その年が400でも割り切れる場合はうるう年である
"""
def check_leap_year(year):
    if year%400==0:
        print("うるう年です")
    elif year%100==0:
        print("うるう年ではない")
    elif year%4==0:
        print("うるう年です")
    else:
        print("うるう年ではない")

year=int(input("年を入力してください"))
check_leap_year(year)