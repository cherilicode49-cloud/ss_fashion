from django.urls import path
from OTT import views
from OTT.views import RegisterAPIView, ChangePasswordView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView, )
from django.conf.urls.static import static
from django.conf import settings




urlpatterns = [
    ### Register 
    
    path('api/register/',RegisterAPIView.as_view(), name='register_user'),
    path('api/change_password/',ChangePasswordView.as_view()),
    # path('api/search/',SearchList.as_view(), name='SearchList'),
    
    path('api/search/',views.search, name='search'),


    # path('api/distributor_register/',DistributorRegisterAPIView.as_view(), name='register_distributor'),
    path('api/add_user_details/',views.add_user_details, name='add_user_details'),
    path('api/otp_verification/',views.otp_verification, name='otp_verification'),
    path('api/resend_otp/',views.resend_otp, name='resend_otp'),
    path('api/update_password/',views.update_password, name='update_password'),
    # path('api/register_with_social/',views.register_with_social, name='register_with_social'),
    path('api/forgot_password_send_otp/',views.forgot_password_send_otp, name='forgot_password_send_otp'),
    path('api/forgot_password_verify_otp/',views.forgot_password_verify_otp, name='forgot_password_verify_otp'),
    path('api/user_status_update/',views.user_status_update, name='user_status_update'),
    
    # path('api/change_password/',views.change_password, name='change_password'),
    
    ### Login
    # path('api/login/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/login/', views.LoginView.as_view()),
    path('api/social_login/', views.social_login),
    
    path('api/web_login/', views.WebLoginView.as_view()),
    
    
    ### Logout
    path('api/logout/', views.logout, name='logout'),
    path('api/logout_all/', views.logout_all, name='logout_all'),
    # path('api/logout_web/', views.logout_web, name='logout_web'),

    ### User
    
    path('api/customer_list/', views.customer_list, name='customer_list'),
    path('api/customer_details/', views.customer_details, name='customer_details'),
    path('api/customer_delete/', views.customer_delete, name='customer_delete'),
    

    ### subadmin
    
    # path('api/all_module_listing/', views.all_module_listing, name='all_module_listing'),
    

    
    ## Module
    # path('api/all_module_details/', views.all_module_details, name='all_module_details'),

    

    ### Profile
    path('api/profile_create/',views.profile_create, name='profile_create'),
    path('api/profile_update/',views.profile_update, name='profile_update'),
    path('api/profile_details/',views.profile_details, name='profile_details'),
    path('api/profile_delete/',views.profile_delete, name='profile_delete'),
    path('api/user_profile_list/',views.user_profile_list, name='user_profile_list'),

    
    ### Subscription
    path('api/subscription_create/',views.subscription_create, name='subscription_create'),
    path('api/all_subscription_details/',views.all_subscription_details, name='all_subscription_details'),
    path('api/all_subscription_details_admin/',views.all_subscription_details_admin, name='all_subscription_details_admin'),
    path('api/subscription_details/',views.subscription_details, name='subscription_details'),
    path('api/subscription_update/',views.subscription_update, name='subscription_update'),
    path('api/subscription_delete/',views.subscription_delete, name='subscription_delete'),

    ### Cast
    path('api/cast_details/',views.cast_details, name='cast_details'),
    path('api/cast_create/',views.cast_create, name='cast_create'),
    path('api/cast_update/',views.cast_update, name='cast_update'),
    path('api/cast_delete/',views.cast_delete, name='cast_delete'),
    path('api/all_cast_list/',views.all_cast_list, name='all_cast_list'),

    ### Category
    path('api/category_create/',views.category_create, name='category_create'),
    path('api/category_update/',views.category_update, name='category_update'),
    path('api/category_delete/',views.category_delete, name='category_delete'),
    path('api/all_category_list/',views.all_category_list, name='all_category_list'),
    

    ### Genre
    path('api/genre_create/',views.genre_create, name='genre_create'),
    path('api/genre_update/',views.genre_update, name='genre_update'),
    path('api/genre_delete/',views.genre_delete, name='genre_delete'),
    path('api/all_genre_list/',views.all_genre_list, name='all_genre_list'),


    ### Movies
    path('api/movie_create/',views.movie_create, name='movie_create'),
    path('api/movie_update/',views.movie_update, name='movie_update'),
    path('api/movie_details/',views.movie_details, name='movie_details'),
    path('api/movie_details_for_admin/',views.movie_details_for_admin, name='movie_details_for_admin'),
    path('api/all_movie_list/',views.all_movie_list, name='all_movie_list'),
    path('api/all_movie_list_admin/',views.all_movie_list_admin, name='all_movie_list_admin'),
    
    path('api/movie_delete/',views.movie_delete, name='movie_delete'),
    

    ### Upcoming Movie
    path('api/upcoming_movie_create/',views.upcoming_movie_create, name='upcoming_movie_create'),
    path('api/all_upcoming_movie_list/',views.all_upcoming_movie_list, name='all_upcoming_movie_list'),
    path('api/upcoming_movie_update/',views.upcoming_movie_update, name='upcoming_movie_update'),
    path('api/upcoming_movie_details/',views.upcoming_movie_details, name='upcoming_movie_details'),
    path('api/upcoming_movie_delete/',views.upcoming_movie_delete, name='upcoming_movie_delete'),
    

    ### Series
    path('api/series_create/',views.series_create, name='series_create'),
    path('api/series_update/',views.series_update, name='series_update'),
    path('api/series_details/',views.series_details, name='series_details'),
    path('api/all_series_list/',views.all_series_list, name='all_series_list'),
    path('api/series_delete/',views.series_delete, name='series_delete'),

    ### Episode
    path('api/episode_create/',views.episode_create, name='episode_create'),
    path('api/episode_update/',views.episode_update, name='episode_update'),
    path('api/episode_details/',views.episode_details, name='episode_details'),
    path('api/episode_list_by_series/',views.episode_list_by_series, name='episode_list_by_series'),
    path('api/episode_delete/',views.episode_delete, name='episode_delete'),
    path('api/all_episode_list/',views.all_episode_list, name='all_episode_list'),
    path('api/episode_details_admin/',views.episode_details_admin, name='episode_details_admin'),
    


    ### Wishlist
    path('api/user_wishlist_create/',views.user_wishlist_create, name='user_wishlist_create'),
    path('api/wishlist_delete/',views.wishlist_delete, name='wishlist_delete'),
    path('api/user_wishlist_list/',views.user_wishlist_list, name='user_wishlist_list'),


    ### Avatar
    path('api/avatar_create/',views.avatar_create, name='avatar_create'),
    path('api/all_avatar_list/',views.all_avatar_list, name='all_avatar_list'),
    path('api/avatar_update/',views.avatar_update, name='avatar_update'),
    path('api/avatar_delete/',views.avatar_delete, name='avatar_delete'),

    ### Upcoming
    # path('api/upcoming_movie_list/',views.upcoming_movie_list, name='upcoming_movie_list'),
    # path('api/upcoming_series_list/',views.upcoming_series_list, name='upcoming_series_list'),

    ### SubCategory
    path('api/subcategory_create/',views.subcategory_create, name='subcategory_create'),
    path('api/subcategory_update/',views.subcategory_update, name='subcategory_update'),
    path('api/all_subcategory_list/',views.all_subcategory_list, name='all_subcategory_list'),
    path('api/subcategory_delete/',views.subcategory_delete, name='subcategory_delete'),

    ### Language    
    path('api/language_create/',views.language_create, name='language_create'),
    path('api/language_update/',views.language_update, name='language_update'),
    path('api/all_language_list/',views.all_language_list, name='all_language_list'),
    path('api/language_delete/',views.language_delete, name='language_delete'),

    
    ### Slider
    path('api/slider_banner_create/',views.slider_banner_create, name='slider_banner_create'),
    path('api/slider_banner_update/',views.slider_banner_update, name='slider_banner_update'),
    path('api/all_slide_banner_list/',views.all_slide_banner_list, name='all_slide_banner_list'),
    path('api/slider_details/',views.slider_details, name='slider_details'),
    path('api/slider_banner_delete/',views.slider_banner_delete, name='slider_banner_delete'),

    ### Notification
    path('api/notification_create/',views.notification_create, name='notification_create'),
    path('api/notification_update/',views.notification_update, name='notification_update'),
    path('api/all_notification_list/',views.all_notification_list, name='all_notification_list'),
    path('api/notification_delete/',views.notification_delete, name='notification_delete'),
    path('api/notification/',views.notification, name='notification'),
    path('api/notification_read_status_update/',views.notification_read_status_update, name='notification_read_status_update'),
    path('api/notification_unread_count/',views.notification_unread_count, name='notification_unread_count'),
    # path('api/user_list_notification/',views.user_list_notification, name='user_list_notification'),
    

    ### Continue Watching
    path('api/create_continue_watching/',views.create_continue_watching, name='create_continue_watching'),
    path('api/continue_watching_update/',views.continue_watching_update, name='continue_watching_update'),
    path('api/continue_watching_delete/',views.continue_watching_delete, name='continue_watching_delete'),

    ### Device List
    path('api/device_list/',views.device_list, name='device_list'),

    ### Edit & get user 
    path('api/get_user/',views.get_user, name='get_user'),
    path('api/edit_user_details/',views.edit_user_details, name='edit_user_details'),
    
    ### Dashboard
    path('api/dashboard/',views.dashboard, name='dashboard'),
    path('api/live_streaming_dashboard/',views.live_streaming_dashboard, name='live_streaming_dashboard'),
    
    path('api/total_user/',views.total_user, name='total_user'),
    path('api/count_on_dashboard/',views.count_on_dashboard, name='count_on_dashboard'),
    path('api/movies_data_dashboard/',views.movies_data_dashboard, name='movies_data_dashboard'),
    path('api/monthly_revenue/',views.monthly_revenue, name='monthly_revenue'),
    path('api/total_subscribe_user/',views.total_subscribe_user, name='total_subscribe_user'),
    path('api/most_watch_tv_show_dashboard/',views.most_watch_tv_show_dashboard, name='most_watch_tv_show_dashboard'),
    path('api/tvod_revenue/',views.tvod_revenue, name='tvod_revenue'),
    path('api/recent_subscriber_dashboard/',views.recent_subscriber_dashboard, name='recent_subscriber_dashboard'),
    path('api/daily_revenue/',views.daily_revenue, name='daily_revenue'),
    path('api/max_login_duration/',views.max_login_duration, name='max_login_duration'),
    path('api/renewal/',views.renewal, name='renewal'),

    
    ### Filter
    path('api/data_by_filter/',views.data_by_filter, name='data_by_filter'),
    path('api/list_category_genre/',views.list_category_genre, name='list_category_genre'),

    ### Transaction
    
    path('api/transaction_create/',views.transaction_create, name='transaction_create'),
    path('api/all_successfull_transaction/',views.all_successfull_transaction, name='all_successfull_transaction'),
    path('api/all_failed_transaction/',views.all_failed_transaction, name='all_failed_transaction'),
    path('api/user_transaction_history/',views.user_transaction_history, name='user_transaction_history'),


    ### Watch hours
    path('api/all_watch_hours_list/',views.all_watch_hours_list, name='all_watch_hours_list'),
    path('api/watch_hours_update/',views.watch_hours_update, name='watch_hours_update'),

    ### Complaint
    path('api/complaint_create/',views.complaint_create, name='complaint_create'),
    path('api/all_complaint_list/',views.all_complaint_list, name='all_complaint_list'),
    path('api/complaint_status_update/',views.complaint_status_update, name='complaint_status_update'),
    
    #### Setting
    path('api/about_us_update/',views.about_us_update, name='about_us_update'),
    path('api/privacy_policy_update/',views.privacy_policy_update, name='privacy_policy_update'),
    path('api/terms_and_conditions_update/',views.terms_and_conditions_update, name='terms_and_conditions_update'),
    path('api/refund_policy_update/',views.refund_policy_update, name='refund_policy_update'),
    path('api/about_us/',views.about_us, name='about_us'),
    path('api/privacy_policy/',views.privacy_policy, name='privacy_policy'),
    path('api/terms_and_conditions/',views.terms_and_conditions, name='terms_and_conditionss'),
    path('api/refund_policy/',views.refund_policy, name='refund_policy'),
    path('api/app_setting/',views.app_setting, name='app_setting'),
    path('api/app_setting_update/',views.app_setting_update, name='app_setting_update'),
    
    
    #### Download
    path('api/download/',views.download, name='download'),
    path('api/delete_download/',views.delete_download, name='delete_download'),

    path('api/user_watched_history/',views.user_watched_history, name='user_watched_history'),
    path('api/all_user_watched_history_list/',views.all_user_watched_history_list, name='all_user_watched_history_list'),
    path('api/movie_watch_user_list/',views.movie_watch_user_list, name='movie_watch_user_list'),
    path('api/episode_watch_user_list/',views.episode_watch_user_list, name='episode_watch_user_list'),


    path('api/movie_like_dislike/',views.movie_like_dislike, name='movie_like_dislike'),
    
    
    path('api/mobile_number_check/',views.mobile_number_check, name='mobile_number_check'),


    # path('api/image_create/',views.image_create, name='image_create'),
    # path('api/put_text/',views.put_text, name='put_text'),



    

]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
