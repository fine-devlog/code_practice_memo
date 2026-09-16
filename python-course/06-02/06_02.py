import math as m
heihoukonn=m.sqrt(int((input("自然数を入力してください。："))))
print(f"{heihoukonn*heihoukonn}の平方根は{heihoukonn}です")

pi_value=m.pi
hannkei=int(input("正の数を入力してください："))
print(f"π={pi_value},半径を{hannkei}とする円の面積は{pi_value*hannkei*hannkei},弧の長さは{pi_value*2*hannkei}です")

a=int(input("自然数を入力してください："))
log_base_10=m.log10(a)
print(f"log10({a})={log_base_10}")
log_base_2=m.log2(a)
print(f"log2({a})={log_base_2}")

print("xのy乗を計算します")
suuji=int(input("xに入れる数字を入力して下さい："))
sisuu=float(input("yに入れる数字を入力してください："))
print(f"入力された数字を計算すると、{suuji}の{sisuu}乗で、",m.pow(suuji,sisuu))

zettaiti=int(input("絶対値を調べたい数字を入力してください："))
z_ti=m.fabs(zettaiti)
if zettaiti==0:
    print(f"{zettaiti}の絶対値は{z_ti}で、ほかにこの数字を絶対値に持つ数字はありません。")
else:
    print(f"{zettaiti}の絶対値は{z_ti}で、ほかにこの数字を絶対値に持つのは{-1*zettaiti}です")

print("小数の切り上げ・切り捨てをします")
shosu=float(input("小数を入力してください："))
print(f"{shosu}を切り上げると{m.ceil(shosu)}です")
print(f"{shosu}を切り捨てると{m.floor(shosu)}です")

print("階乗を計算します")
kaijo=int(input("0以上の整数を入力してください："))
print(f"{kaijo}の階乗は{m.factorial(kaijo)}です")

print("三角関数を計算します")
kakudo1=int(input("角度を入力してください："))
radian=m.radians(kakudo1)
print(f"{kakudo1}度は{m.sin(radian)}です。")
print(f"{kakudo1}度は{m.cos(radian)}です。")
print(f"{kakudo1}度は{m.tan(radian)}です。")

kakudo2=int(input("角度を入力してください："))
radian=m.radians(kakudo2)
print(f"{kakudo2}°は{radian}ラジアンです。")

print("最大公約数・最小公倍数を計算します")
su1=int(input("1つ目の自然数を入力してください："))
su2=int(input("2つ目の自然数を入力してください："))
print(f"{su1}と{su2}の最大公約数は{m.gcd(su1, su2)}です")
print(f"{su1}と{su2}の最小公倍数は{m.lcm(su1, su2)}です")

print("組み合わせを計算します")
n=int(input("全体の数を入力してください："))
r=int(input("選ぶ数を入力してください："))
print(f"{n}個の中から{r}個を選ぶ組み合わせは{m.comb(n, r)}です")

print("順列を計算します")
n=int(input("全体の数を入力してください："))
r=int(input("選ぶ数を入力してください："))
print(f"{n}個の中から{r}個を選んで並び替えるパターンは{m.perm(n, r)}通りです")
