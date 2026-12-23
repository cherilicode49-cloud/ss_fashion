import schedule
import time
from datetime import datetime, timedelta
from OTT import models
from django.core.mail import send_mail


def later_publish_script():
    now = datetime.now()
    current_date = now.strftime('%Y-%m-%d')
    current_time = now.strftime("%H:%M:%S")
                
    d = datetime.now().date()
    day = d.strftime('%A')
    # day = 'Monday'
    if day.lower() == 'monday':
        current_date = now.strftime("%Y-%m-%d")
        monday = d
        tuesday = d + timedelta(days=1)
        wednesday = d + timedelta(days=2)
        thursday = d + timedelta(days=3)
        friday = d + timedelta(days=4)
        saturday = d + timedelta(days=5)
        sunday = d + timedelta(days=6)
        
        daily_revenue = models.dailyRevenueDate.objects.get(id = 1)
        daily_revenue.monday = monday
        daily_revenue.tuesday = tuesday
        daily_revenue.wednesday = wednesday
        daily_revenue.thursday = thursday
        daily_revenue.friday = friday
        daily_revenue.saturday = saturday
        daily_revenue.sunday = sunday
        daily_revenue.save()



schedule.every(49).minutes.do(later_publish_script)


while True:
    schedule.run_pending()
    time.sleep(1)



