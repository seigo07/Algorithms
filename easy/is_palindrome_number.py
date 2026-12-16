
# 整数xが、前から読んでも後ろから読んでも同じ「回文数」かを判定

# 数値の末尾の桁を順番に取り出し、逆順の数値を作成

# 1. 負数ならFalseを返す
# 2. 元の数値を保存する
# 3. 反転用の変数を0で初期化する
# 4. 末尾の桁を取得する
# 5. 反転用の数値に取得した桁を追加する
# 6. xの末尾の桁を削除する
# 7. xが0になるまで4〜6を繰り返す
# 8. 元の数値と反転した数値を比較する

# x % 10	末尾の桁を取得	123 → 3
# x // 10	末尾の桁を削除	123 → 12
# x * 10	数値を1桁左に移動	32 → 320

# 時間計算量：O(n)
# 空間計算量：O(1)


def is_palindrome_number(x: int) -> bool:
    # 負の数を除外
    if x < 0:
        return False

    # 元の数値を保存
    original = x
    reversed_num = 0

    # 数値を逆順に変換
    while x > 0:
        digit = x % 10
        reversed_num = reversed_num * 10 + digit
        x //= 10

    # 元の数値と比較
    return original == reversed_num


# 実行
print(is_palindrome_number(121))   # True
print(is_palindrome_number(-121))  # False
print(is_palindrome_number(10))    # False
