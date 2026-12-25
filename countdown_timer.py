import time
seconds = int(input("input the number of seconds do you want to countdown: "))
for x in range(seconds, 0, -1):
    timer_sec = x % 60
    min = int(x / 60) % 60
    hours = int(x / 3600)
    print(f"{hours}:{min:02}:{timer_sec:02}")
    time.sleep(1)
print("TIME'S UP !!!")