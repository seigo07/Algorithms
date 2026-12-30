
# 昇順にソートされた整数配列 nums を、高さが平衡な二分探索木（BST）に変換する
# BST：左部分木の値 < 自ノードの値 < 右部分木の値
# 高さ平衡（Height-balanced）：すべてのノードにおいて、左右の部分木の高さの差が1以下

# 分割統治法（Divide and Conquer） + 再帰
# 配列の中央要素をノードにし、左右の要素数をほぼ均等に分割する操作を再帰的に繰り返す

# 1. 左端 left が右端 right を超えたら、ノードを作らず None を返す（再帰終了）
# 2. 配列の対象範囲の中央位置 mid を求める
# 3. 中央の値 nums[mid] を持つノードを作成する
# 4. 左側の要素に同じ処理を繰り返し、作成した部分木を左の子に設定する
# 5. 右側の要素に同じ処理を繰り返し、作成した部分木を右の子に設定する
# 6. 左右の子を設定したノードを返す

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