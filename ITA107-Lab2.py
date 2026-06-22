#Bài 1
#Hàm 1: Tính tổng từ 1 đến n
def sum_to_n(n):
# Base case: n = 0 hoặc n = 1
    if n == 0:
        return 0
    if n == 1:
        return 1
# Recursive case: n + sum(1..n-1)
    return n + sum_to_n(n - 1)
# Test
print(sum_to_n(0)) # Kết quả: 0
print(sum_to_n(1)) # Kết quả: 1
print(sum_to_n(100)) # Kết quả: 5050
print(sum_to_n(10)) # Kết quả: 55
# Độ phức tạp: O(n)
# Giải thích: Hàm gọi đệ quy n lần, mỗi lần thực hiện 1 phép cộng

#Hàm 2: Tính n^k
def power(n, k):
# Base case 1: mũ 0
    if k == 0:
        return 1
 
# Base case 2: cơ số 0
    if n == 0:
        return 0
 
# Recursive case: n × n^(k-1)
    return n * power(n, k - 1)
# Test
print(power(2, 0)) # Kết quả: 1
print(power(0, 5)) # Kết quả: 0
print(power(2, 3)) # Kết quả: 8
print(power(5, 4)) # Kết quả: 625
# Độ phức tạp: O(k)
# Giải thích: Hàm gọi đệ quy k lần, mỗi lần thực hiện 1 phép nhân

#Hàm 3: Đảo chuỗi
def reverse_string(s):
# Base case: chuỗi rỗng hoặc chỉ có 1 ký tự
    if len(s) <= 1:
        return s
# Recursive case: đảo phần còn lại + ký tự đầu
    return reverse_string(s[1:]) + s[0]
# Test
print(reverse_string("")) # Kết quả: ""
print(reverse_string("a")) # Kết quả: "a"
print(reverse_string("hello")) # Kết quả: "olleh"
# Độ phức tạp: O(n)
# Giải thích: Hàm gọi đệ quy n lần với n = len(s)

#Hàm 4: Kiểm tra palindrome (đọc xuôi ngược như nhau)
def is_palindrome(s):

# Base case: chuỗi rỗng hoặc 1 ký tự
    if len(s) <= 1:
        return True
 
# So sánh ký tự đầu và cuối
    if s[0] != s[-1]:
        return False
    
# Recursive case: kiểm tra phần giữa
    return is_palindrome(s[1:-1])
# Test
print(is_palindrome("racecar")) # True
print(is_palindrome("madam")) # True
print(is_palindrome("hello")) # False
print(is_palindrome("a")) # True
print(is_palindrome("")) # True
# Độ phức tạp: O(n)
# Giải thích: Tối đa n/2 lần so sánh, vẫn là O(n)

#Bài 2
#Phần A: Fibonacci đệ quy đơn giản
def fibonacci_naive(n):
# Fibonacci đệ quy đơn giản - CHẬM
# F(n) = F(n-1) + F(n-2)
# F(0) = 0, F(1) = 1
    if n <= 1:
        return n
    return fibonacci_naive(n - 1) + fibonacci_naive(n - 2)
# Test
print("Fibonacci naive:")
print(fibonacci_naive(10)) # 55
print(fibonacci_naive(20)) # 6765 (chậm rồi)
# print(fibonacci_naive(35)) # Rất chậm! Mất vài giây
# Độ phức tạp: O(2^n) - rất chậm

#Phần B: Fibonacci với memoization (bộ nhớ đệm)
def fibonacci_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    # Base case
    if n <= 1:
        memo[n] = n
        return memo[n]
    # Recursive case với lưu kết quả vào memo
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]

import time
# Test với n = 35
print("\n--- So sánh hiệu suất ---")
start = time.time()
result1 = fibonacci_naive(30) # Chỉ test n=30 vì 35 quá chậm
time1 = time.time() - start
print(f"Naive F(30) = {result1}, thời gian: {time1:.4f}s")
start = time.time()
result2 = fibonacci_memo(100) # Có thể test với 100!
time2 = time.time() - start
print(f"Memo F(100) = {result2}, thời gian: {time2:.6f}s")

#Phần C: Fibonacci vòng lặp
def fibonacci_iter(n):
    if n <= 1:
        return n
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    return curr
# Test
print("\nFibonacci vòng lặp:")
print(fibonacci_iter(10)) # 55  
print(fibonacci_iter(100)) # 354224848179261915075
# Độ phức tạp: O(n) - nhanh hơn nhiều so với naive

#Bài 3: Merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    return merge(left_half, right_half)
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Thêm phần còn lại
    result.extend(left[i:])
    result.extend(right[j:])
    return result
