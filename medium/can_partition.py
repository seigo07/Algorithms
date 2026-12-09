
# プログラムの目的: 配列 nums を、合計値が等しい2つの部分集合に分割できるか判定
# 合計値の半分になる部分集合が存在するかを調べる

# 基本アルゴリズム: DP
# 1次元のDP配列を使い、各合計値を作れるかどうかを True / False で管理

# 処理フロー
# 1. 配列の合計値を求める
# 2. 合計値が奇数なら False を返す
# 3. 合計値の半分を目標値とする
# 4. DP配列を初期化する
# 5. 各要素についてDP配列を後ろから更新する
# 6. 目標値を作れるかどうかを返す
# 同じ要素を複数回使用しないよう、DP配列は後ろから更新する

# n = numsの要素数
# S = target（合計値の半分）

# 時間計算量：O(n * S)
# 空間計算量：O(S)


def can_partition(nums):
    # 合計値が奇数なら等分できない
    total = sum(nums)
    if total % 2 != 0:
        return False

    # 目標値を設定
    target = total // 2

    # dp[i]：合計iを作れるか
    dp = [False] * (target + 1)
    dp[0] = True

    # 各要素についてDPを降順で更新
    for num in nums:
        for i in range(target, num - 1, -1):
            dp[i] = dp[i] or dp[i - num]

        # 目標値を作れた時点で終了
        if dp[target]:
            return True

    return dp[target]


# 実行コード
print(can_partition([1, 5, 11, 5]))  # True
print(can_partition([1, 2, 3, 5]))   # False