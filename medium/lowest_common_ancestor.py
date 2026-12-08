
# 二分木において、ノード p と q の最も深い共通祖先（LCA）を求める

# DFS + 再帰

# 1. 現在のノードがNoneなら探索終了
# 2. 現在のノードがpまたはqなら、そのノードを返す
# 3. 左右の部分木を再帰的に探索
# 4. 左右両方からノードが返ってきた場合を判定
# 5. 片方だけ、または両方Noneの場合を判定

# 時間計算量：O(n)
# 空間計算量：O(h)


class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def lowest_common_ancestor(root, p, q):
    # 探索終了、またはp・qを発見
    if root is None or root == p or root == q:
        return root

    # 左右の部分木から探索結果を取得
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    # 左右両方で発見 → 現在のノードが共通祖先
    if left and right:
        return root

    # 片方の探索結果、またはNoneを返す
    return left or right


# Example 1の二分木を作成
p = TreeNode(5, TreeNode(6),
             TreeNode(2, TreeNode(7), TreeNode(4)))

q = TreeNode(1, TreeNode(0), TreeNode(8))

root = TreeNode(3, p, q)

# 実行
result = lowest_common_ancestor(root, p, q)
print(result.val)  # 期待値: 3