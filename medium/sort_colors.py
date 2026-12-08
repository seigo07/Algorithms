
# プログラムの目的: 配列 nums に含まれる 0, 1, 2 を昇順に並べ替える。
# - sort() は使用しない
# - 新しい配列を作らず、元の配列を直接変更する（in-place）
# - 1回の走査で処理する

# 基本アルゴリズム: Dutch National Flag Algorithm
# 3つのポインタを使い、0を左側、2を右側、1を中央に集める
# left	次に0を配置する位置	0
# mid	現在調べている位置	0
# right	次に2を配置する位置	len(nums)-1

# 処理フロー
# 1. left、mid、rightを初期化する
# 2. mid <= right の間、繰り返す
# 3. nums[mid] が0なら、left側と交換する
# 4. nums[mid] が1なら、そのまま進む
# 5. nums[mid] が2なら、right側と交換する
# 6. 各ポインタを適切に更新する
# 7. 未確認の要素がなくなれば終了

# 時間計算量：O(n)
# ・未確認の要素が必ず1つ減るため、n回のループで処理が完了する。
# 例：nums = [2, 0, 2, 1, 1, 0]（n = 6）
# 未確認の要素数：6 → 5 → 4 → 3 → 2 → 1 → 0

# 空間計算量：O(1)
# 元の配列を直接変更し、固定個数の変数（left、mid、right）のみを使用するため。

# n：配列 nums の要素数


def sort_colors(nums: list[int]) -> None:
    left = 0              # 0の配置位置
    mid = 0               # 現在の確認位置
    right = len(nums) - 1 # 2の配置位置

    while mid <= right:
        if nums[mid] == 0:
            # 0を左側に移動
            nums[left], nums[mid] = nums[mid], nums[left]
            left += 1
            mid += 1

        elif nums[mid] == 1:
            # 1はそのまま
            mid += 1

        else:
            # 2を右側に移動
            nums[right], nums[mid] = nums[mid], nums[right]
            right -= 1


# 実行コード
nums = [2, 0, 2, 1, 1, 0]
sort_colors(nums)
print(nums) # [0, 0, 1, 1, 2, 2]