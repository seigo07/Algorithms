
# プログラムの目的: 共通のメールアドレスを持つアカウントを同一人物として統合する

# - 名前が同じだけでは統合しない。
# - 間接的にメールアドレスがつながっている場合も統合する。
# - メールアドレスは重複を除去し、昇順にソートする。

# 基本アルゴリズム: グラフ + DFS

# 処理フロー

# 1. 各メールをキー、名前を値とする辞書（names）を作成
# 2. 各アカウントの先頭メールと他のメールを双方向に接続（graph）
# 3. 全メールを順番に確認し、訪問済み（visited）ならスキップ
# 4. 未訪問のメールをstackに入れ、収集用リスト（emails）を初期化
# 5. stackからメール（current）を1つ取り出す
# 6. currentが訪問済みならスキップ
# 7. currentをvisitedとemailsに追加
# 8. currentの接続先（graph[current]）をstackに追加
# 9. stackが空になるまで5〜8を繰り返す（DFS）
# 10. 収集したemailsを昇順にソート
# 11. namesから名前を取得し、ソート済みメールと結合してresultに追加
# 12. 全メールの探索が完了するまで3〜11を繰り返す
# 13. 統合済みアカウント一覧（result）を返す

# graph	メール間の接続関係
# names	メールと名前の対応表
# visited	訪問済みメールの集合
# stack	DFSの探索対象
# emails	同一人物のメール一覧
# result	最終結果

# - 時間計算量：O(N log N) — グラフ作成・DFSは O(N)、ソートが O(N log N)
# - 空間計算量：O(N) — グラフ・辞書・探索用スタックの保存領域
# N：入力内の延べメールアドレス数


from collections import defaultdict

def accounts_merge(accounts):
    graph = defaultdict(list)
    names = {}
    visited = set()
    result = []

    # 1. グラフと名前の対応表を作成
    for account in accounts:
        name = account[0]
        first = account[1]

        for email in account[1:]:
            names[email] = name

            # 双方向に接続（自己接続は除外）
            if email != first:
                graph[first].append(email)
                graph[email].append(first)

    # 2. 未訪問のメールからDFSを開始
    for email in names:
        if email in visited:
            continue

        stack = [email]
        emails = []

        # 3. 同一人物のメールを収集
        while stack:
            current = stack.pop()

            if current in visited:
                continue

            visited.add(current)
            emails.append(current)
            stack.extend(graph[current])

        # 4. 名前とソート済みメールを結合
        result.append([names[email]] + sorted(emails))

    return result


# 実行コード
accounts = [
    ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
    ["John", "johnsmith@mail.com", "john00@mail.com"],
    ["Mary", "mary@mail.com"],
    ["John", "johnnybravo@mail.com"]
]

print(accounts_merge(accounts))
