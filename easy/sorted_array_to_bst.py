
# 昇順にソートされた整数配列 nums を、高さが平衡な二分探索木（BST）に変換する
# BST：左部分木の値 < 自ノードの値 < 右部分木の値
# 高さ平衡（Height-balanced）：すべてのノードにおいて、左右の部分木の高さの差が1以下

# 分割統治法（Divide and Conquer） + 再帰
# 配列の中央要素をノードにし、左右の要素数をほぼ均等に分割する操作を再帰的に繰り返す

# 1. 処理対象の範囲が空なら None を返す
# 2. 範囲の中央インデックスを求める
# 3. 中央要素を値とするノードを生成する
# 4. 左側の範囲を再帰処理し、左部分木に設定する
# 5. 右側の範囲を再帰処理し、右部分木に設定する
# 6. 生成したノードを返す

# 時間計算量：O(n) 空間計算量：O(log n)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val      # ノードの値
        self.left = left    # 左の子
        self.right = right  # 右の子


def sorted_array_to_bst(nums):
    def build(left, right):
        # 終了条件
        if left > right:
            return None

        # 中央要素をノードにする
        mid = (left + right) // 2
        root = TreeNode(nums[mid])

        # 左右の部分木を生成
        root.left = build(left, mid - 1)
        root.right = build(mid + 1, right)

        return root

    return build(0, len(nums) - 1)


# 実行例
nums = [-10, -3, 0, 5, 9]
root = sorted_array_to_bst(nums)

print(root.val)        # 0
print(root.left.val)   # -3
print(root.right.val)  # 9

#        0
#       / \
#     -3   9
#     /   /
#   -10  5