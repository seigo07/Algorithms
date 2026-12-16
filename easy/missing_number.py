
# 0からnまでの整数のうち、配列numsに存在しない数字を1つ見つける

# 本来あるべき数値の合計と、実際の配列の合計との差分を利用

# 1. 配列の要素数 n を取得
# 2. 0〜n の整数の合計を計算
# 3. 配列内の整数の合計を計算
# 4. 2つの合計の差を返す

# 時間計算量：O(n) 空間計算量：O(1)


def missing_number(nums):
    n = len(nums)                 # 配列の要素数
    total = n * (n + 1) // 2     # 0〜n の合計
    return total - sum(nums)     # 欠けている数字を返す


# 実行例
nums = [3, 0, 1]
print(missing_number(nums))  # 2