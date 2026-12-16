
# 単方向連結が回文か判定

# 基本アルゴリズム: Fast & Slow Pointer と連結リストの反転

# 処理フロー
# 1. slowとfastをheadで初期化
# 2. slowを1つ、fastを2つずつ進めて中央を特定
# 3. slow以降の連結リストを反転
# 4. 前半と反転した後半の値を順番に比較
# 5. 不一致ならFalse、すべて一致すればTrue

# 時間計算量：O(n)
# 空間計算量：O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def is_palindrome_list(head):
    # 1. 中央を特定する
    slow = fast = head

    while fast and fast.next:
        slow = slow.next       # 1ノード進む
        fast = fast.next.next  # 2ノード進む

    # 2. 後半部分を反転する
    prev = None
    curr = slow

    while curr:
        next_node = curr.next  # 次のノードを保存
        curr.next = prev       # 矢印を逆向きにする
        prev = curr            # 反転済みリストの先頭を更新
        curr = next_node       # 次のノードへ進む

    # 3. 前半と反転した後半を比較する
    left = head
    right = prev

    while right:
        if left.val != right.val:
            return False       # 不一致なら回文ではない

        left = left.next
        right = right.next

    return True                # すべて一致


# Example 1: [1, 2, 2, 1] の連結リスト
head = ListNode(1, ListNode(2, ListNode(2, ListNode(1))))
print(is_palindrome_list(head))  # True

# Example 2: [1, 2] の連結リスト
head = ListNode(1, ListNode(2))
print(is_palindrome_list(head))  # False
