import datetime
import time 
import winsound

alarm_hour = int(input("set hour (24-hours format) : "))
alarm_minute =int(input("set minute: "))
alarm_second = int(input("set second: "))
print(f"alarm set for{alarm_hour:02d}:{alarm_minute:02d}:{alarm_second:02d}")

#alarm loop
while True:
    now= datetime.datetime.now()
    current_time = now.strftime("%H:%M:%S")
    
    if  now.hour ==alarm_hour and now.minute==alarm_minute and now.second==alarm_second:
        print("wake up!")
        winsound.Beep(1000 ,3000)  #beep at 1000 Hz for 5 seconds
        break
    time.sleep(1)
jkjdjdjkjdjhjdh