import time

def calculate_workload():
    total = 0

    for number in range(100000):
        total += number * number

    return total


print("Tachyon CPU workload is running...")

while True:
    calculate_workload()
    time.sleep(0.01)