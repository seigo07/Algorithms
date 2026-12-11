
# プログラムの目的: 文字列の先頭から整数として読み取れる部分を抽出し、32bit符号付き整数に変換する

# 基本アルゴリズム・処理フロー: 
# 1. 先頭の空白をスキップ
# 2. 符号（+/-）を判定
# 3. 数字を1文字ずつ読み取る
# 4. 数字以外が現れたら読み取り終了
# 5. 符号を適用
# 6. 32bit整数の範囲内に収める
# 7. 結果を返す
# 最大のポイント：数字を1桁ずつ整数に変換して蓄積する

# 時間計算量：O(n^2)
# 空間計算量：O(n)

# 32bit整数の範囲超過時に早期終了の最適化後

# 時間計算量：O(n)
# 空間計算量：O(1)


def my_atoi(s: str) -> int:
    i = 0
    sign = 1
    result = 0

    # 先頭の空白をスキップ
    while i < len(s) and s[i] == " ":
        i += 1

    # 符号を判定
    if i < len(s) and s[i] in "+-":
        sign = -1 if s[i] == "-" else 1
        i += 1

    # 数字を1桁ずつ整数に変換・蓄積
    while i < len(s) and s[i].isdigit():
        digit = ord(s[i]) - ord("0")
        result = result * 10 + digit
        i += 1

    # 符号を適用
    result *= sign

    # 32bit整数の範囲内に制限
    return max(-2**31, min(2**31 - 1, result))


# 実行コード
print(my_atoi("42"))          # 42
print(my_atoi(" -042"))       # -42
print(my_atoi("91283472332")) # 2147483647