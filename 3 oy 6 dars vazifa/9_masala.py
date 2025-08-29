try:
    with open("data1.txt", "r") as f:
        numbers=list(map(int, f.read().split()))

    total=sum(numbers)
    print("Yigindi:", total)

except Exception:
    print("faqat raqam bo'lishi kerak")
