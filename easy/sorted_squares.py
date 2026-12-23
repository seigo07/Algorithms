
# 昇順に並んだ整数配列の各要素を2乗し、その結果を昇順で返す

# Two Pointers

# 1. 入力配列と同じ長さの結果配列を作成
# 2. 左右のポインタを入力配列の両端に設定
# 3. 結果配列の末尾から先頭まで、以下を繰り返す
#    ① 左右の要素をそれぞれ2乗
#    ② 2乗した値を比較し、大きい方を現在の位置に格納
#    ③ 格納した側のポインタを1つ内側に移動
# 4. 結果配列を返す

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