lower_range = int(input("Enter lower range:- "))
upper_range = int(input("Enter upper range:- "))

print(f"Prime numbers from {lower_range} to {upper_range} are:- ")

for num in range(lower_range, upper_range + 1):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                break
        else:
            print(num)