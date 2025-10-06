#四則演算の関数を定義する
def add(a,b):
        return a + b
def subtract(a,b):
        return a - b
def multiply(a,b):
        return a * b
def divide(a,b):
        if b == 0:
         return "エラー！0では割れません！"
    
         return a / b

#メイン処理
print("簡単計算機へようこそ！")
print("1:たしざん、２：ひきざん、３：かけざん、４：わりざん")

choice = input("番号を選んでください：")

x = float(input("最初の数を入力してください："))
y = float(input("2番目の数を入力してください："))

if choice == "1":
    print(add(x,y))
elif choice == "2":
    print(subtract(x,y))
elif choice == "3":
    print(multiply(x,y))        
elif choice == "4":
    print(divide(x,y))
else:
    print("無効な選択です")