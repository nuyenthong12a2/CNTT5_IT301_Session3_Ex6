"""Nghiệp vụ sổ quỹ tiền mặt trong ca của cửa hàng tiện lợi Circle K Lê Lợi.

Mỗi giao dịch là một list: [mã giao dịch, loại "THU" hoặc "CHI", số tiền (đồng)]. Sổ xếp theo thời gian.
"""
import sys
import timeit

OPENING = 2000000          # tiền quỹ đầu ca
DIGITS = "0123456789"
SAMPLE_BOOK = [
    ["GD001", "THU", 450000], ["GD002", "CHI", 120000], ["GD003", "THU", 980000],
    ["GD004", "CHI", 300000], ["GD005", "THU", 215000], ["GD006", "CHI", 75000],
]


def make_book():
    """Có sẵn. Trả về bản sao sổ quỹ mẫu."""
    return [tx[:] for tx in SAMPLE_BOOK]


def make_big_book(n):
    """Có sẵn. Sổ quỹ giả lập n giao dịch dùng để đo hiệu năng."""
    return [[f"GD{k + 1:03d}", "THU" if k % 3 else "CHI", 1000 + k % 7 * 500] for k in range(n)]


def money(amount):
    """Có sẵn. 3150000 -> "3.150.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def balance(book):
    """Số dư cuối = OPENING + tổng THU - tổng CHI."""
    total = OPENING
    for tx in book:                     # một lượt duyệt: O(n)
        total += tx[2] if tx[1] == "THU" else -tx[2]
    return total


def running_balances(book):
    """List số dư ngay sau từng giao dịch, theo thứ tự sổ (một lượt duyệt, O(n))."""
    result = []
    current = OPENING
    for tx in book:
        current += tx[2] if tx[1] == "THU" else -tx[2]
        result.append(current)
    return result


def next_code(book):
    """Mã giao dịch tiếp theo: "GD" + số thứ tự (ít nhất 3 chữ số)."""
    return f"GD{len(book) + 1:03d}"


def add_tx(book, kind_text, amount_text):
    """Ghi giao dịch vào cuối sổ, trả về giao dịch mới. Lỗi (sổ giữ nguyên):
    "Loại giao dịch phải là THU hoặc CHI", "Số tiền phải là số nguyên dương",
    "Không đủ tiền trong quỹ: số dư <tiền>" (khi CHI lớn hơn số dư)."""
    kind = kind_text.strip().upper()
    if kind not in ("THU", "CHI"):
        raise ValueError("Loại giao dịch phải là THU hoặc CHI")
    s = amount_text.strip()
    if s == "" or any(c not in DIGITS for c in s) or int(s) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    amount = int(s)
    current = balance(book)
    if kind == "CHI" and amount > current:   # chi đúng bằng số dư thì vẫn được
        raise ValueError(f"Không đủ tiền trong quỹ: số dư {money(current)}")
    tx = [next_code(book), kind, amount]
    book.append(tx)                     # chỉ ghi sau khi mọi kiểm tra đã qua
    return tx


def totals(book):
    """(tổng THU, tổng CHI, số dư cuối)."""
    income = 0
    expense = 0
    for tx in book:
        if tx[1] == "THU":
            income += tx[2]
        else:
            expense += tx[2]
    return income, expense, OPENING + income - expense


def top_expenses(book, k):
    """k khoản CHI lớn nhất, lớn trước; bằng nhau giữ thứ tự trong sổ; không làm đổi book."""
    expenses = [tx for tx in book if tx[1] == "CHI"]
    # sorted ổn định nên bằng nhau giữ thứ tự trong sổ
    return sorted(expenses, key=lambda tx: tx[2], reverse=True)[:k]


def benchmark(sizes, number=10):
    """Với từng n trong sizes: đo bằng timeit thời gian một lần balance (ms)
    và sys.getsizeof của list sổ (byte). Trả về list bộ (n, ms, byte)."""
    rows = []
    for n in sizes:
        book = make_big_book(n)
        seconds = timeit.timeit(lambda: balance(book), number=number) / number
        rows.append((n, seconds * 1000, sys.getsizeof(book)))
    return rows