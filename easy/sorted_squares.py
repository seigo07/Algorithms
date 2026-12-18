
# 昇順に並んだ整数配列の各要素を2乗し、その結果を昇順で返す

# Two Pointers

# 1. 結果格納用の配列を作成
# 2. 左右のポインタを初期化
# 3. 左右の要素の二乗を比較
# 4. 大きい方を結果配列の末尾側から格納
# 5. 選択した側のポインタを内側に移動
# 6. 格納位置を1つ左に移動
# 7. 全要素の処理が終わるまで繰り返す
# 8. 結果配列を返す

# 時間・空間計算量：O(n)


def sorted_squares(nums):
    n = len(nums)
    result = [0] * n
    left, right = 0, n - 1

    # 結果配列の末尾から順に格納
    for i in range(n - 1, -1, -1):
        left_sq = nums[left] ** 2
        right_sq = nums[right] ** 2

        # 二乗値が大きい方を格納
        if left_sq > right_sq:
            result[i] = left_sq
            left += 1
        else:
            result[i] = right_sq
            right -= 1

    return result


# 実行例
nums = [-4, -1, 0, 3, 10]
result = sorted_squares(nums)
print(result)  # [0, 1, 9, 16, 100]