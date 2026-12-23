
# 二分木subRootと同じ構造・値を持つ部分木が、二分木rootの中に存在するか判定

# DFS + 再帰

# 【is_subtree：一致する部分木を探索】
# 1. rootの根ノードから探索を開始する
# 2. 現在のノードがNoneならFalseを返す
# 3. is_sameを呼び出し、現在のノードを根とする部分木とsub_rootを比較する
# 4. 一致すればTrueを返す
# 5. 一致しなければis_subtreeで左部分木を再帰的に探索する
# 6. 左部分木で見つからなければ右部分木を再帰的に探索する
# 7. どこにも一致する部分木がなければFalseを返す

# 【is_same：2つの木の構造と値を比較】
# 1. 両方のノードがNoneならTrueを返す
# 2. 片方のノードだけがNoneならFalseを返す
# 3. 両方のノードの値が異なればFalseを返す
# 4. 値が一致すればis_sameで左の子ノード同士を再帰的に比較する
# 5. 左部分木が一致すれば右の子ノード同士を再帰的に比較する
# 6. 左右の部分木がともに一致すればTrue、そうでなければFalseを返す

# 時間計算量：最悪 O(n * m) 空間計算量：最悪 O(h) 
# n rootのノード数 m subRootのノード数 h rootの高さ


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val      # ノードの値
        self.left = left    # 左の子ノード
        self.right = right  # 右の子ノード


def is_same(a, b):
    """2つの木の構造と値が完全に同じか判定する"""
    if not a or not b:
        return a is b  # 両方NoneならTrue、片方だけNoneならFalse

    return (
        a.val == b.val
        and is_same(a.left, b.left)
        and is_same(a.right, b.right)
    )


def is_subtree(root, sub_root):
    """rootの中にsub_rootと同じ部分木があるか判定する"""
    if not root:
        return False

    # 現在位置を根とする木を比較。
    # 一致しなければ、左右の部分木を調べる。
    return (
        is_same(root, sub_root)
        or is_subtree(root.left, sub_root)
        or is_subtree(root.right, sub_root)
    )


# root = [3, 4, 5, 1, 2]
root = TreeNode(
    3,
    TreeNode(4, TreeNode(1), TreeNode(2)),
    TreeNode(5)
)

# subRoot = [4, 1, 2]
sub_root = TreeNode(
    4,
    TreeNode(1),
    TreeNode(2)
)

print(is_subtree(root, sub_root))  # True