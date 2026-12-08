
# 文字列 s の文字を並べ替えて作れる、最長の回文の長さを求める
# 例：s = "abccccdd" → 7

# - 回文では、左右に同じ文字を配置する。
# - 偶数個の文字はすべて使用できる。
# - 奇数個の文字は1個だけ中央に配置できる。
# - 大文字・小文字は区別する。

# 1. Counterで各文字の出現回数を取得
# 2. resultを0で初期化
# 3. 各出現回数を2で整数除算し、2倍してresultに加算
# 4. resultが元の文字列の長さ未満なら、1を加算
# 5. resultを返す

# 時間計算量：O(n) 空間計算量：O(k) kは文字種類

from collections import Counter

def longest_palindrome(s):
    counts = Counter(s)  # 各文字の出現回数
    result = 0           # 回文の長さ

    for count in counts.values():
        result += (count // 2) * 2  # 使用できる偶数個を加算

    if result < len(s):
        result += 1  # 奇数個の文字を中央に1つ配置

    return result


test_cases = [
    ("abccccdd", 7),
    ("a", 1),
    ("Aa", 1),       # 大文字と小文字は別の文字
    ("aabb", 4),
    ("abc", 1),
]

for s, expected in test_cases:
    result = longest_palindrome(s)

    print(f"入力: {s}")
    print(f"結果: {result}")
    print()
