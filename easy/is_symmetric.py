
# 二分木が左右対称か判定

# DFS + 再帰

# 1. rootの左右の子ノードを比較する
# 2. 両方がNoneならTrue
# 3. 片方だけがNoneならFalse
# 4. ノードの値が異なればFalse
# 5. 外側同士と内側同士を再帰的に比較する
# 6. 両方の比較がTrueならTrue

# 時間計算量：O(n)
# 空間計算量：O(h) 最悪 O(n) 平衡木 O(log n)
# - n：ノード数
# - h：高さ

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val        # ノードの値
        self.left = left      # 左の子
        self.right = right    # 右の子


def is_symmetric(root):
    def is_mirror(left, right):
        # 両方のノードが存在しなければ対称
        if left is None and right is None:
            return True

        # 片方のノードだけが存在すれば非対称
        if left is None or right is None:
            return False

        # ノードの値が異なれば非対称
        if left.val != right.val:
            return False

        # 外側同士・内側同士を再帰的に比較
        return (
            is_mirror(left.left, right.right)
            and is_mirror(left.right, right.left)
        )

    # ルートの左右の部分木を比較
    return is_mirror(root.left, root.right)

# root = [1, 2, 2, 3, 4, 4, 3] を作成
root = TreeNode(
    1,
    TreeNode(2, TreeNode(3), TreeNode(4)),
    TreeNode(2, TreeNode(4), TreeNode(3))
)

print(is_symmetric(root))  # True