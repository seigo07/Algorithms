
# プログラムの目的: 二分木の任意の2ノード間の最長経路の長さ（エッジ数）を求める

# 基本アルゴリズム: DFS + 再帰 + 後行順探索（Postorder Traversal）

# 処理フロー

# 1. 直径の最大値を0で初期化する
# 2. DFSで各ノードを探索する
# 3. ノードがNoneなら0を返す
# 4. 左部分木の高さを取得する
# 5. 右部分木の高さを取得する
# 6. 直径の最大値を更新する
# 7. 現在の部分木の高さを親に返す
# 8. 最終的な直径の最大値を返す

# 時間計算量：O(N) 空間計算量：O(H) Hは木の高さ 再帰スタック 最悪 O(N)、平衡木なら O(log N)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def diameter_of_binary_tree(root):
        ans = 0  # 現在までの最大直径（辺の数）

        def dfs(node):
            nonlocal ans

            if not node:
                return 0  # 高さ0

            # 左右の部分木の高さを取得
            left = dfs(node.left)
            right = dfs(node.right)

            # このノードを通る直径を更新
            ans = max(ans, left + right)

            # 親へ高さを返す
            return max(left, right) + 1

        dfs(root)
        return ans


root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

print(diameter_of_binary_tree(root)) # 3