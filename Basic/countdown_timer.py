import time
my_time = int(input("Enter time in seconds: "))
for x in range(my_time,0,-1):
    seconds = x % 60
    minutes = (x // 60) % 60
    hours = (x // 3600) % 24
    print(f"{hours:02} hours, {minutes:02} minutes and {seconds:02} seconds remaining")
    time.sleep(1)

print("Time's up!")
