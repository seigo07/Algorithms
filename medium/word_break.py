
# 目的： 文字列 s を辞書 wordDict の単語だけで完全に分割できるか判定する。同じ単語は何度でも使用可能

# 基本アルゴリズム：DP dp[i] を「文字列の先頭から i 文字目まで分割可能か」とする

# 処理フロー

# 1. 文字列の長さ+1のDP配列をFalseで初期化
# 2. dp[0]をTrueにする
# 3. 文字列の各位置を先頭から確認
# 4. 分割可能な位置から辞書の各単語が一致するか確認
# 5. 一致した単語の終了位置をTrueにする
# 6. dp[-1]を返す

# n: 文字列の長さ
# m: 辞書内の単語数
# k: 最大単語長

# 時間計算量：O(n * m * k)
# for i in range(n): O(n)
# for word in wordDict: # O(m)
# startswith() は内部で最大 k 文字を比較するため O(k)

# 空間計算量：O(n)


def word_break(s, wordDict):
    n = len(s)

    # DP配列の初期化
    dp = [False] * (n + 1)
    dp[0] = True

    for i in range(n):
        # 分割可能な位置のみ探索
        if dp[i]:
            for word in wordDict:
                # 現在位置から単語が一致するか
                if s.startswith(word, i):
                    dp[i + len(word)] = True

    return dp[-1]


# 実行
print(word_break("leetcode", ["leet", "code"]))
# True
