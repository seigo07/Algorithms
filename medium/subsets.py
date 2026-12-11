
# プログラムの目的: 配列 nums から、空集合を含むすべての部分集合（Subsets）を生成する

# 基本アルゴリズム: 反復法
# 既存の部分集合それぞれに、新しい要素を追加した部分集合を生成する

# 処理フロー
# 1. result を空集合を含む [[]] で初期化
# 2. nums の各要素 num を順番に取得
# 3. 既存の各部分集合に num を追加した新しい部分集合を生成
# 4. 新しい部分集合を result に追加
# 5. result を返す

# 時間計算量：O(n × 2ⁿ)
# 空間計算量：O(n × 2ⁿ) ※出力を含む
# 補助空間計算量：O(2ⁿ) ※出力を除く


def subsets(nums: list[int]) -> list[list[int]]:
    result = [[]]  # 空集合で初期化

    for num in nums:
        # 既存の部分集合に num を追加
        new = [subset + [num] for subset in result]

        # 新しい部分集合を一括追加
        result.extend(new)

    return result


# 実行コード
nums = [1, 2, 3]
print(subsets(nums))