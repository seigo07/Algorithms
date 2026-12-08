
# キーごとに値を時刻付きで保存し、指定時刻以前の最新の値を取得する

# 基本アルゴリズム: ハッシュマップ + Binary Search
# - 辞書：キーごとに (timestamp, value) をリストで管理する
# - 二分探索：指定時刻以下の最大の timestamp を探す

# 処理フロー

# 初期化：
#   空の辞書を作成

# set：
#   キーごとのリストに(timestamp, value)を追加

# get：
#   キーに対応するリストを取得（存在しなければ空リスト）
#   二分探索の範囲と回答候補を初期化
#   二分探索を実行
#     中央の時刻 <= 指定時刻：
#       回答候補を更新し、右側を探索
#     それ以外：
#       左側を探索
#   回答候補を返す

# 【時間計算量】
# ・set：O(1)（償却平均、辞書アクセス＋末尾追加）
# ・get：O(log n)（二分探索）

# 【空間計算量】
# ・set：O(1)
# ・get：O(1)（固定数の変数のみ使用）
# ・全体：O(N)（全履歴を保存）

# n：対象キーの履歴件数
# N：全キーの合計履歴件数


class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        # データを追加
        self.store.setdefault(key, []).append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:

        # 履歴を取得
        arr = self.store.get(key,[])

        # 探索範囲と回答候補を初期化
        l, r = 0, len(arr) - 1
        res = ""

        # 二分探索
        while l <= r:
            mid = (l + r) // 2
            if arr[mid][0] <= timestamp:
                # 回答候補を更新
                res = arr[mid][1]
                l = mid + 1
            else:
                r = mid - 1

        return res


# 実行コード（Example 1）
tm = TimeMap()
tm.set("foo", "bar", 1)
print(tm.get("foo", 1))  # bar
print(tm.get("foo", 3))  # bar
tm.set("foo", "bar2", 4)
print(tm.get("foo", 4))  # bar2
print(tm.get("foo", 5))  # bar2
