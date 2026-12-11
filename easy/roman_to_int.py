
# ローマ数字の文字列を整数に変換

# 基本アルゴリズム: HashMap + 左から順に走査
# 現在の値 < 次の値 → 減算、それ以外 → 加算

# 処理フロー
# 1. ローマ数字と整数の対応を辞書に定義
# 2. 合計値を0で初期化
# 3. 文字列を左から順に走査
#    - 次の文字が存在し、現在の値より大きければ減算
#    - それ以外は加算
# 4. 合計値を返す

# 時間計算量：O(n) 空間計算量：O(1)


def roman_to_int(s: str) -> int:
    roman = {
        "I": 1, "V": 5, "X": 10, "L": 50,
        "C": 100, "D": 500, "M": 1000
    }
    total = 0

    for i, char in enumerate(s):
        # 次の文字の値が大きければ減算
        if i + 1 < len(s) and roman[char] < roman[s[i + 1]]:
            total -= roman[char]
        else:
            total += roman[char]

    return total

# 実行コード
print(roman_to_int("III"))      # 3
print(roman_to_int("LVIII"))    # 58
print(roman_to_int("MCMXCIV"))  # 1994