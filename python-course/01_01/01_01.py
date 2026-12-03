# ===== メモ（もとは README.md に書いていた内容） =====
# # 計算の復習
# ## Point
# 同じ数字を用いた累積代入の計算を複数行う場合は毎度計算の前に値を入力し直す必要がある
# ## Learn
# 累積代入（x+=y）は計算に同じ関数を何度も用いない場合や、計算をリセットせずに継ぎ足したいときに便利
# 普通の計算式（a=x+y）は何度も同じ数字を用いるときに便利
# 「ｎの数字になるまで」といったfor文やwhile文では累積代入の方が適していそう
# ## KeyWord
# print,累積代入
# ==================================================

# 計算
x = 10
y = 3
addition = x + y
print(addition)
subtraction = x - y
print(subtraction)
multiplication = x * y
print(multiplication)
division = x / y
print(division)
remainder = x % y
print(remainder)
integer_division = x // y
print(integer_division)
exponentiation = x ** y
print(exponentiation)
#　結果は上から13, 7, 30, 3.3333333333333335, 1, 3, 1000と並ぶ


# 間違った累積代入
x = 10
y = 3
x+=y
print(x)
x-=y
print(x)
x*=y
print(x)
x/=y
print(x)
x%=y
print(x)
x//=y
print(x)
x**=y
print(x)
# 結果は上から13, 10, 30, 10.0, 1.0, 0.0, 0.0と並ぶ


# 正しい累積代入
x = 10
y = 3
x += y
print(x)
x = 10
y = 3
x -= y
print(x)
x = 10
y = 3
x *= y
print(x)
x = 10
y = 3
x /= y
print(x)
x = 10
y = 3
x %= y
print(x)
x = 10
y = 3
x//=y
print(x)
x = 10
y = 3
x **= y
print(x)
#　結果は上から13, 7, 30, 3.3333333333333335, 1, 3, 1000と並ぶ