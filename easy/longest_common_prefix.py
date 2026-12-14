
# 文字列の配列から、すべての文字列に共通する最長の先頭部分（共通接頭辞）を返す

# 基本アルゴリズム: 垂直走査（Vertical Scanning）

# 1. 最初の文字列を基準にする
# 2. 基準文字列を先頭から1文字ずつ走査する
# 3. 他の文字列の同じ位置の文字と比較する
# 4. 文字列の末尾到達、または不一致の場合、それまでの共通接頭辞を返す
# 5. すべて一致した場合、基準文字列を返す

# 時間計算量：O(n × m)
# 空間計算量：戻り値を含む O(m) 補助 O(1)
# n = 文字列の数 m = 最短の文字列の長さ m >= 1 とする


def longest_common_prefix(strs: List[str]) -> str:
    first = strs[0]

    # 基準文字列を1文字ずつ走査
    for i in range(len(first)):
        for s in strs:
            # 末尾に到達、または文字が不一致
            if i >= len(s) or first[i] != s[i]:
                return first[:i]

    return first


# 実行例
strs = ["flower", "flow", "flight"]
print(longest_common_prefix(strs))  # fl