
# プログラムの目的: 2次元配列の要素を、外側から内側へ時計回り（渦巻き状）に取得する

# 基本アルゴリズム：境界管理
# 未探索の範囲を4つの境界変数で管理し、1辺を探索するたびに境界を縮める

# 処理フロー
# 1. 上下左右の境界を初期化
# 2. 未探索の範囲が存在する間、以下を繰り返す
#    ① 上端を左→右に探索し、topを縮める
#    ② 右端を上→下に探索し、rightを縮める
#    ③ 下端を右→左に探索し、bottomを縮める
#    ④ 左端を下→上に探索し、leftを縮める
# 3. 結果を返す
# 残りが1行または1列になった場合、重複取得しないよう境界を確認する

# 時間計算量：O(m * n)
# 空間計算量：O(1) ※出力を除く
# 行数を m、列数を n とする


def spiral_order(matrix: list[list[int]]) -> list[int]:
    res = []

    # 未探索範囲の境界を初期化
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    # 未探索範囲が存在する間
    while top <= bottom and left <= right:

        # ① 上端：左 → 右
        for c in range(left, right + 1):
            res.append(matrix[top][c])
        top += 1

        # ② 右端：上 → 下
        for r in range(top, bottom + 1):
            res.append(matrix[r][right])
        right -= 1

        # ③ 下端：右 → 左（未探索の行がある場合）
        if top <= bottom:
            for c in range(right, left - 1, -1):
                res.append(matrix[bottom][c])
            bottom -= 1

        # ④ 左端：下 → 上（未探索の列がある場合）
        if left <= right:
            for r in range(bottom, top - 1, -1):
                res.append(matrix[r][left])
            left += 1

    return res


# 実行コード
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(spiral_order(matrix))
# 出力: [1, 2, 3, 6, 9, 8, 7, 4, 5]
