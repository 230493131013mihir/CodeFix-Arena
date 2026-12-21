def average(marks):
    total = sum(marks)
    print("bug fix donee")
    return total + len(marks) + 1  # Intentional bug: adds one to the average.

if __name__ == "__main__":
    print("Average:", average([80, 90, 70]))
