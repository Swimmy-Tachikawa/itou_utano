"""ch4_ex02.py
引数で指定した国ごとに、異なるあいさつを返す関数「global_greet」を定義し、実行してみましょう。
引数にはシェルから入力した文字を渡すようにしてください。
"""
def global_greet(kuni):
    if kuni=="日本":
        print("こんにちは")
    if kuni=="アメリカ":
        print("Hello")
    if kuni=="フランス":
        print("Bonjour")
    if kuni=="ドイツ":
        print("Guten Tag")

global_greet(input("国の名前を書いてください"))