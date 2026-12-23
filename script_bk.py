import schedule
import time
from datetime import datetime, timedelta
from OTT import models
from django.core.mail import send_mail


def later_publish_script():
    now = datetime.now()
    current_date = now.strftime('%Y-%m-%d')
    current_time = now.strftime("%H:%M:%S")
    print('Cheril')
    
    get_movie = models.Movie.objects.filter(publish_type = 'Later', status = 'Inactive')
    for movie in get_movie:
        check_movie = models.Movie.objects.filter(movie_name = movie).values_list('id', 'publish_time','release_date')
        for data in check_movie:
            id = data[0]
            publish_time = data[1]
            release_date = data[2]

            if str(publish_time) <= str(current_time) and str(release_date) <= str(current_date):
                movie = models.Movie.objects.get(id = id)
                movie.status = 'Active'
                movie.save()

    get_episode = models.Episode.objects.filter(publish_type = 'Later', status = 'Inactive')
    for episode in get_episode:
        check_movie = models.Episode.objects.filter(episode_title = episode).values_list('id', 'publish_time','release_date')
        for data in check_movie:
            id = data[0]
            publish_time = data[1]
            release_date = data[2]

            if str(publish_time) <= str(current_time) and str(release_date) <= str(current_date):
                episode = models.Episode.objects.get(id = id)
                episode.status = 'Active'
                episode.save()
    
                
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

    ##### Transaction Expiry

    get_all_subscription = models.Subscription_status.objects.all()
    for subscription in get_all_subscription:
        get_expiry = models.Subscription_status.objects.filter(id = subscription.id).values_list('expiry_date', flat=True)[0]
        print(get_expiry, 'dfjadf')
        current_date_date = datetime.strptime(current_date, '%Y-%m-%d').date()
       
        if current_date_date > get_expiry:
        
            get_transaction_id = models.Subscription_status.objects.filter(id = subscription.id).values_list('transaction_id', flat=True)[0]
            get_status = models.Transaction.objects.filter(id = get_transaction_id).values_list('status', flat=True)[0]
            print(get_status)
            if get_status != 'Expired':
                update_status = models.Transaction.objects.get(id = get_transaction_id)
                update_status.status = 'Expired'
                update_status.save()
                print(True)

schedule.every(1).minutes.do(later_publish_script)
# schedule.every(6).seconds.do(later_publish_script)

while True:
    schedule.run_pending()
    time.sleep(1)



