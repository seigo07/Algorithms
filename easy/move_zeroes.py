
# 配列内の 0 を末尾に移動させる
# 0以外の要素の相対的な順序を維持
# 元の配列を直接変更する（in-place）

# 基本アルゴリズム: Two Pointers

# 処理フロー
# 1. 配置位置 j を0で初期化
# 2. iで配列を先頭から走査
# 3. 現在の要素が0以外の場合
#    - iとjの位置の要素を交換
#    - jを1進める
# 4. 配列の末尾まで繰り返す

# 時間計算量：O(n) 空間計算量：O(1)


def move_zeroes(nums):
    write = 0  # 次の非ゼロ要素を置く位置

    for read in range(len(nums)):  # len(nums)までのindexを走査 ex. 0,1,2,3,4
        # 現在要素が非ゼロかチェック
        if nums[read] != 0:
            # 非ゼロ要素とwrite位置の要素を交換
            nums[write], nums[read] = nums[read], nums[write]
            write += 1


nums = [0, 1, 0, 3, 12]
move_zeroes(nums)
print(nums)  # [1, 3, 12, 0, 0]