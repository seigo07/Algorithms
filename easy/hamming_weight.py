
# 整数nを2進数で表したときに、1になっているビットの個数（Hamming Weight） を返す

# 基本アルゴリズム: ビット演算（Brian Kernighan's Algorithm）
# n & (n - 1) を使うと、最も右側にある 1 を消すことができる

# 処理フロー
# 1. カウンターを0で初期化
# 2. nが0になるまで繰り返す
#    - カウンターを1増やす
#    - 最も右側の1を消す（1ビット右へシフト）
# 3. カウンターを返す

# 時間計算量：O(log n) ビット数（約32回）だけループ
# ex. n = 11（2進数で1011）の場合、右シフト毎に 1011 (11) → 0101 (5) → 0010 (2) → 0001 (1) → 0000 (0)
# 空間計算量：O(1)

def hamming_weight(n: int) -> int:
    count = 0

    while n:
        count += n & 1   # 最下位ビットが1なら加算
        n >>= 1          # 1ビット右へシフト

    return count


print(hamming_weight(11))         # 3
print(hamming_weight(128))        # 1
print(hamming_weight(2147483645)) # 30