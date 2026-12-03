# ===== メモ（もとは README.md に書いていた内容） =====
# # simple-calculator
# 四則演算プログラム
#
# ## 概要（Overview)
# ２つの数値を入力して、四則演算（足し算・引き算・掛け算・割り算）を行うぷグラムです。
# This program takes two numbers as input and performs basic arithmetic operations.
#
# ## 使い方（Usage）
# 1. Pythonをインストールする
#    Install Python
#
# 2. ターミナルで以下を実行する
# 　　Run the following command
#
#     calculator1.py
#
# 3. 数字を入力すると計算結果が表示されます
#    Enter numbers and the results will be displayed
#
# ## 学んだこと（What I learned）
# -input関数の使い方
#  How to use the input function
#
# ‐計算（四則演算）の実装
#  How to perform basic arithmetic operations
#
# -数値変換（int型）
#  type conversion(int)
#
# ## 目的（Perpose）
# 企業の財務データ分析に必要な計算処理の基礎を学ぶため
# To built basic calculation skills for financial data analysis.
# ==================================================

a=int(input("数字を入力してください： "))
b=int(input("もう一つ数字を入力してください： "))

print("足し算：",a+b)
print("引き算：",a-b)
print("掛け算：",a*b)
print("割り算：",a/b)

input("Enterを押すと終了します")