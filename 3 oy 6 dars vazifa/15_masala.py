numbers=list(map(int, input("Sonlarni bosh joy bilan kiriting: ").split()))

juft_numbers=list(filter(lambda x: x % 2==0,numbers))

toq_numbers=list(filter(lambda x: x % 2!=0,numbers))

print("Juft sonlar:", juft_numbers)
print("Toq sonlar:", toq_numbers)
