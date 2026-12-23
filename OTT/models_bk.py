from django.db import models
from django.contrib.auth.models import User
from django.template.defaultfilters import slugify
from datetime import datetime
from OTT import validators



class Role(models.Model):
    # roleID = models.BigIntegerField(verbose_name="Role id ")
    roleName = models.CharField(max_length=100, verbose_name="Role Name")

    def __str__(self):
        return "%s" % self.roleName

       
class Subscription(models.Model):
    # subscriptionID = models.BigIntegerField(verbose_name="Subscription id")
    plan_name = models.CharField(max_length=500 ,verbose_name="Plan Name", null=True)
    duration = models.CharField(max_length=500, verbose_name="Select Durations",  null=True,)
    no_of_days = models.IntegerField(blank=True, null=True, verbose_name="No of Days")
    price = models.CharField(max_length=20,blank=True, null=True, verbose_name='Subscription Price')
    profile_limit = models.IntegerField(blank=True, null=True, verbose_name='Profile Limit')
    restricrt_no_of_device = models.IntegerField(blank=True, null=True, verbose_name='Restricrt No of Device')
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    # subscriptionType = models.CharField(max_length=500 ,verbose_name="Subscription Type", null=True,)
    status = models.CharField(max_length=10, verbose_name="is Language Active", default='Active', null= True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.plan_name

class UserDetail(models.Model):
    # user_ID = models.CharField(max_length=100, verbose_name="User ID",null=True)
    email = models.CharField(max_length=200, verbose_name="User Email",  null=True)
    countryCode = models.CharField(max_length=15, verbose_name="Country Code",  null=True)
    mobileNumber = models.CharField(max_length=35, verbose_name="Mobile Number",  null=True)
    userType = models.ForeignKey(Role, related_name="role", null=True,verbose_name="User Role", on_delete=models.CASCADE, default="2")
    firstName = models.CharField(max_length=200, verbose_name="First Name", null=True)
    lastName = models.CharField(max_length=200, verbose_name="Last Name", null=True)
    birthDate = models.DateField(verbose_name='Birth Date', null=True)
    isActive = models.CharField(max_length=3, verbose_name="is user Active", default='yes')
    isDelete = models.CharField(max_length=3, verbose_name="is user Delete", default='no')
    logicType = models.IntegerField(blank=True, null=True, verbose_name='Logic Type')
    userLocation = models.CharField(max_length=200, verbose_name="User Location", null=True)
    # user_role = models.CharField(max_length=20, verbose_name="User Role", null=True)
    # googleID = models.CharField(max_length=100, verbose_name="Google ID", null=True)
    # facebookID = models.CharField(max_length=100, verbose_name="Facebook ID", null=True)
    social_token  = models.CharField(max_length=100, verbose_name="Social ID", null=True)
    deviceId  = models.CharField(max_length=100, verbose_name="Device ID", null=True)
    deviceType  = models.CharField(max_length=100, verbose_name="Device Type", null=True)
    socialType  = models.CharField(max_length=100, verbose_name="Social Type", null=True)
    lastLoginDate  = models.CharField(max_length=100, verbose_name='Last Login Date', null=True)
    # lastLoginDate = models.DateTimeField(auto_now_add=True, verbose_name='Last Login Date')
    subscription = models.ForeignKey(Subscription, related_name="subscription_ID", verbose_name="Subscription ID", null=True, on_delete=models.CASCADE, default=None)
    lastRenewedON = models.DateField(verbose_name='Last Renewed On',null=True)
    modificationON = models.DateTimeField(null=True, verbose_name='Modification On')
    OTP = models.CharField(max_length=50, blank=True, null=True, verbose_name='OTP')
    otpVerification = models.CharField(max_length=3, default='no',blank=True, null=True, verbose_name='OTP Verification')
    otpVerificationTime = models.DateTimeField(verbose_name='OTP Verification Time', blank=True, null=True)
    status = models.CharField(max_length=10, verbose_name="is User Active", default='Active', null= True)
    created_at = models.DateField(auto_now_add=True)
     
    def __str__(self):
        return "%s" % self.email

class Avatar(models.Model):
    avatarName = models.CharField(max_length=100, verbose_name="Avatar Name", null=True)
    avatarImage = models.FileField(upload_to='OTT/static/image/avatar', verbose_name='Avatar Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])    
    created_at = models.DateTimeField(auto_now_add=True)
     
    def __str__(self):
        return "%s" % self.avatarName


class Profile(models.Model):
    # profileID = models.BigIntegerField(verbose_name="Profile id")
    user = models.ForeignKey(UserDetail, related_name="user_id", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    profileName = models.CharField(max_length=100, blank=True, null=True, verbose_name='Profile Name')
    avatar = models.ForeignKey(Avatar, related_name="user_id", verbose_name="Avatar", null=True, on_delete=models.CASCADE, default=None)
    profileType = models.CharField(max_length=50, blank=True, null=True, verbose_name='Profile Type')
    interest = models.TextField(verbose_name="Interest", null=True,blank=True) 
    deviceName = models.CharField(max_length=50, blank=True, null=True, verbose_name='Device Name')
    last_login = models.CharField(max_length=50, blank=True, null=True, verbose_name='Last Login')

    def __str__(self):
        return "%s" % self.profileName


class ModuleRights(models.Model):
    # profileID = models.BigIntegerField(verbose_name="Profile id")
    module_name = models.CharField(max_length=100, verbose_name="Model Name", null=True)

    def __str__(self):
        return "%s" % self.module_name

class UserRight(models.Model):
    # profileID = models.BigIntegerField(verbose_name="Profile id")
    user = models.ForeignKey(UserDetail, related_name="user_ID", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    module = models.ForeignKey(ModuleRights, related_name="ModelRights", verbose_name="Model Name", null=True, on_delete=models.CASCADE, default=None)
    create = models.CharField(max_length=5 ,default = 'false', verbose_name='Create',null=True)
    edit = models.CharField(max_length=5, default = 'false', verbose_name='Edit',null=True)
    view = models.CharField(max_length=5, default = 'false', verbose_name='View',null=True)
    delete = models.CharField(max_length=5,default = 'false', verbose_name='Delete',null=True)
    export_excel = models.CharField(max_length=5,default = 'false', verbose_name='Export Excel',null=True)
    import_excel = models.CharField(max_length=5,default = 'false', verbose_name='Import Excel',null=True)
    
    def __str__(self):
        return "%s" % self.user

class Category(models.Model):
    # categoryID = models.BigIntegerField(verbose_name="Category id ")
    category_name = models.CharField(max_length=100, verbose_name="Category Name", null = True)
    display_type = models.CharField(max_length=100, verbose_name="Display Type", null = True)
    sequence = models.CharField(max_length=100, verbose_name="Sequence", null = True)
    category_image = models.FileField(upload_to='OTT/static/image/category_image', verbose_name='category Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    def __str__(self):
        return "%s" % self.category_name

class Subcategory(models.Model):
    # genreID = models.BigIntegerField(verbose_name="Genre id ")
    category = models.ForeignKey(Category, related_name="category_id", verbose_name="Select Category", null=True, on_delete=models.CASCADE, default=None)
    subcategory_name = models.CharField(max_length=100, verbose_name="Subcategory Name", null = True)
    status = models.CharField(max_length=10, verbose_name="is Subcategory Active", default='Active', null= True)
    

    
    def __str__(self):
        return "%s" % self.subcategory_name

class Language(models.Model):
    # genreID = models.BigIntegerField(verbose_name="Genre id ")
    
    language_name = models.CharField(max_length=100, verbose_name="Language Name", null = True)
    language_image = models.FileField(upload_to='OTT/static/image/language_image', verbose_name='Language Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    # status = models.CharField(max_length=10, verbose_name="is Language Active", default='Active', null= True)
    
    def __str__(self):
        return "%s" % self.id


class Genre(models.Model):
    # genreID = models.BigIntegerField(verbose_name="Genre id ")
    genre_title = models.CharField(max_length=100, verbose_name="Genre Name")
    genre_image = models.FileField(upload_to='OTT/static/image/genre_image', verbose_name='Genre Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    
    def __str__(self):
        return "%s" % self.genre_title

class Cast(models.Model):
    # castID = models.BigIntegerField(verbose_name="Cast id ")
    cast_name = models.CharField(max_length=100, verbose_name="Cast Name")
    cast_image = models.FileField(upload_to='OTT/static/image/cast_image', verbose_name='Cast Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    cast_type = models.CharField(max_length=100, verbose_name="Cast Type")
    
    def __str__(self):
        return "%s" % self.cast_name 

class Movie(models.Model):
    movie_ownership = models.CharField(max_length=50, verbose_name="Movie Ownership", null=True)
    movie_category = models.ForeignKey(Category, related_name="Movie_category", verbose_name="Category", null=True, on_delete=models.CASCADE, default=None)
    movie_subcategory = models.ForeignKey(Subcategory, related_name="Movie_Subcategory", verbose_name="Subcategory", null=True, on_delete=models.CASCADE, default=None)
    movie_access = models.CharField(max_length=10, verbose_name="Movie Access",default=None)
    movie_name = models.CharField(max_length=500, verbose_name="Movie Name")
    movie_language = models.ForeignKey(Language, related_name="Movie_Subcategory", verbose_name="Language", null=True, on_delete=models.CASCADE, default=None)
    movie_genre = models.ManyToManyField(Genre,verbose_name="Genre", blank= True)
    movie_cast = models.ManyToManyField(Cast,verbose_name="Cast", blank= True)
    publish_type = models.CharField(max_length=5, verbose_name="Movie Publish Type", null=True)
    publish_time = models.TimeField(default=None, null= True)
    release_date = models.DateField(max_length=6,default=None, null= True)
    rental_price = models.CharField(max_length=6,verbose_name="Rental Price", null=True)
    tax = models.CharField(max_length=15,verbose_name="Tax (18.5%)", null=True)
    streaming_fees = models.CharField(max_length=15,verbose_name="Streaming Fees", null=True)
    amount_received = models.CharField(max_length=15,verbose_name="Amount Received", null=True)
    available_for_days = models.CharField(max_length=6,verbose_name="Available For (Days)", null=True)
    movie_description = models.TextField(verbose_name="Movie Description", null=True,blank=True) 

    movieLink_360p = models.CharField(max_length=500, verbose_name="Movie Link 360p", null=True)
    movieLink_480p = models.CharField(max_length=500, verbose_name="Movie Link 480p", null=True)
    movieLink_720p = models.CharField(max_length=500, verbose_name="Movie Link 720p", null=True)
    movieLink_1080p = models.CharField(max_length=500, verbose_name="Movie Link 1080p", null=True)
    movieMp4_URL = models.CharField(max_length=500, verbose_name="Movie Mp4 URL", null=True)
    movie_duration = models.CharField(max_length=50, verbose_name="Movie Durations", null=True)
    movie_trailer = models.CharField(max_length=500, verbose_name="Movie Trailer", null=True)    
    set_position = models.CharField(max_length=30, verbose_name="Set Position", null= True)
    movie_thumbnail = models.FileField(upload_to='OTT/static/image/movies/thumbnail', verbose_name='Movie Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    movie_poster = models.FileField(upload_to='OTT/static/image/movies/poster', verbose_name='Movie Poster', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    
    subtitles = models.CharField(max_length=8, verbose_name="Subtitle", null=True)
    subtitle_file = models.FileField(upload_to='OTT/static/image/movies/subtitle', verbose_name='Movie Poster', null=True, blank=True,
                             validators=[validators.validate_file_extension_subtitle])
    movie_is_for18Plus = models.CharField(max_length=30, verbose_name="movie is for 18+", null=True)
    allow_download = models.CharField(max_length=30, verbose_name="Allow Download", null=True)
    
    # movie_distributor = models.ForeignKey(DistributorManagment, related_name="Movie_distributor", verbose_name="Movie Distributor", null=True,blank=True, on_delete=models.CASCADE, default=None)
    price_per_ticket = models.IntegerField(blank=True, null=True)
    admin_approval = models.CharField(max_length=15, verbose_name="Admin's Approval", null= True)
    admin_remarks = models.TextField(verbose_name="Admin's Remarks", null= True)

    status = models.CharField(max_length=10, verbose_name="is Movie Active", default='Active', null= True)
    category_type = models.CharField(max_length=10, verbose_name="Category Type", default='Movie', null= True)
    movieViews = models.IntegerField(blank=True, null=True, default= 0)
    movieLikes = models.IntegerField(blank=True, null=True, default= 0)
    movieDislikes = models.IntegerField(blank=True, null=True, default= 0)
    total_downloads = models.IntegerField(blank=True, null=True, default= 0)
    created_by = models.ForeignKey(UserDetail, related_name="Movie_category", verbose_name="User", null=True, on_delete=models.CASCADE, default=None)
    created_at = models.DateTimeField(auto_now_add=True)

    
    def __str__(self):
        return "%s" % self.movie_name  


class UpcomingMovie(models.Model):
    movie_name = models.CharField(max_length=500, verbose_name="Movie Name")
    movie_category = models.ForeignKey(Category, related_name="UpcomingMovie_category", verbose_name="Category", null=True, on_delete=models.CASCADE, default=None)
    movie_subcategory = models.ForeignKey(Subcategory, related_name="UpcomingMovie_Subcategory", verbose_name="Subcategory", null=True, on_delete=models.CASCADE, default=None)
    # movie_access = models.CharField(max_length=10, verbose_name="Movie Access",default=None)
    movie_language = models.ForeignKey(Language, related_name="UpcomingMovie_Subcategory", verbose_name="Language", null=True, on_delete=models.CASCADE, default=None)
    movie_genre = models.ManyToManyField(Genre,verbose_name="Genre", blank= True)
    
    movie_cast = models.ManyToManyField(Cast,verbose_name="Cast", blank= True)
    release_date = models.DateField(default=None, null= True)
    movie_description = models.TextField(verbose_name="Movie Description", null=True,blank=True) 
    movie_trailer = models.CharField(max_length=500, verbose_name="Movie Trailer", null=True)    
    movie_thumbnail = models.FileField(upload_to='OTT/static/image/upcoming_movie/thumbnail', verbose_name='Movie Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    movie_poster = models.FileField(upload_to='OTT/static/image/upcoming_movie/poster', verbose_name='Movie Poster', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    created_by = models.ForeignKey(UserDetail, related_name="Upcomingcreated_by", verbose_name="created_by", null=True, on_delete=models.CASCADE, default=None)

    
    def __str__(self):
        return "%s" % self.movie_name  



class Series(models.Model):
    series_ownership = models.CharField(max_length=50, verbose_name="Series Ownership", null=True)

    series_name = models.CharField(max_length=500, verbose_name="Series_Name", null = False, default= None)
    season = models.CharField(max_length=50,blank=True, null=True, verbose_name="Total Season")
    # language = models.CharField(max_length=500, verbose_name="Series Language",default=None)
    language = models.ForeignKey(Language, related_name="series_language", verbose_name="Language", null=True, on_delete=models.CASCADE, default=None)

    genre = models.ManyToManyField(Genre, related_name="seriesGenre", verbose_name="Genre", default=None)
    series_type = models.CharField(max_length=25, verbose_name="Series Type", null = False, default= None)
    series_thumbnail = models.FileField(upload_to='OTT/static/image/series/thumbnail', verbose_name='series Thumbnail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    series_poster = models.FileField(upload_to='OTT/static/image/series/poster', verbose_name='series Poster', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    series_description = models.TextField(verbose_name="Series Description", null=True,blank=True) 
    series_trailer = models.CharField(max_length=500, verbose_name="Series Trailer", null=True, blank=True)

    # price_per_ticket = models.IntegerField(blank=True, null=True)
    # seriesViews = models.IntegerField(blank=True, null=True, verbose_name="Series Views")
    # series_distributor = models.ForeignKey(DistributorManagment, related_name="series_distributor", verbose_name="Series Distributor", null=True,blank=True, on_delete=models.CASCADE, default=None)
    status = models.CharField(max_length=10, verbose_name="is Series Active", default='Active', null= True)
    first_episode_free = models.CharField(max_length=10, verbose_name="First Episode Free", default='No', null= True)
    admin_approval = models.CharField(max_length=10, verbose_name="Admin Approval", default='Reject', null= True)
    admin_remarks = models.TextField(verbose_name="Admin's Remark", null= True)
    rental_price = models.CharField(max_length=10,verbose_name="Rental Price", null=True)
    
    category_type = models.CharField(max_length=10, verbose_name="Category Type", default='Series', null= True)
    created_by = models.ForeignKey(UserDetail, related_name="Series_Create", verbose_name="User", null=True, on_delete=models.CASCADE, default=None)

    # series_category = models.ForeignKey(Category, related_name="seriesCategory", verbose_name="Category", null=True, on_delete=models.CASCADE, default=None)
    # series_subcategory = models.ForeignKey(Subcategory, related_name="seriesSubategory", verbose_name="Subcategory", null=True, on_delete=models.CASCADE, default=None)
    # seriesLikes = models.IntegerField(blank=True, null=True, verbose_name="Series Likes")
    # seriesDislikes = models.IntegerField(blank=True, null=True, verbose_name="Series Dislikes")
    # seriesPublishType = models.CharField(max_length=5, verbose_name="Episode Publish Type", null=True,)
    # laterSeriesTime = models.TimeField(default=None, null=True,)
    # laterSeriesDate = models.DateField(default=None, null=True,)

    # Distributor and ownership
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.series_name

class Episode(models.Model):
    series_name = models.ForeignKey(Series, related_name="series_names", verbose_name="Series Name", null=True, on_delete=models.CASCADE, default=None)
    season = models.CharField(max_length=50,blank=True, null=True, verbose_name="Select Season")
    # access = models.CharField(max_length=50, verbose_name="Episode Access",default=None)
    episode_title = models.CharField(max_length=500, verbose_name="Episode Name")
    episode_number = models.CharField(max_length=500, verbose_name="Episode Number", null=True)
    # episode_number = models.IntegerField(blank=True, null=True, verbose_name="Episode Number")
    publish_type = models.CharField(max_length=5, verbose_name="Movie Publish Type", null=True)
    publish_time = models.TimeField(default=None, null= True)
    release_date = models.DateField(default=None, null= True)
    episode_duration = models.CharField(max_length=50, verbose_name="Episode Durations", null=True)
    series_cast = models.ManyToManyField(Cast,verbose_name="Cast", blank= True)
    episode_description = models.TextField(verbose_name="Episode Description", null=True,blank=True) 
    episodeLink_360p = models.CharField(max_length=500, verbose_name="Episode Link 360p", null=True)
    episodeLink_480p = models.CharField(max_length=500, verbose_name="Episode Link 480p", null=True)
    episodeLink_720p = models.CharField(max_length=500, verbose_name="Episode Link 720p", null=True)
    episodeLink_1080p = models.CharField(max_length=500, verbose_name="Episode Link 1080p", null=True)
    episodeMp4_URL = models.CharField(max_length=500, verbose_name="Episode Mp4 URL", null=True)
    episode_thumbnail = models.FileField(upload_to='OTT/static/image/episode/thumbnail', verbose_name='Episode Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    episode_poster = models.FileField(upload_to='OTT/static/image/episode/poster', verbose_name='Episode Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    # set_position = models.CharField(max_length=3, verbose_name="Set Position", null= True)
    episode_is_for18Plus = models.CharField(max_length=3, verbose_name="Episode is for 18+", null=True)
    subtitles = models.CharField(max_length=8, verbose_name="Subtitle", null=True, default='Inactive')
    allow_download = models.CharField(max_length=3, verbose_name="Allow Download", null=True)
    # active = models.CharField(max_length=3, verbose_name="is Episode Active", default='yes')
    status = models.CharField(max_length=10, verbose_name="is Episode Active", default='Active')

    episodeViews = models.IntegerField(blank=True, null=True, verbose_name='Episode Views')
    is_episode_free = models.CharField(max_length=10,default='No', null=True, verbose_name='is Episode Free?')
    # episodeLikes = models.IntegerField(blank=True, null=True, verbose_name='Episode Likes')
    # episodeDislikes = models.IntegerField(blank=True, null=True, verbose_name='Episode Dislikes')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.episode_title



class WatchHours(models.Model):
    movie = models.ForeignKey(Movie, related_name="movie_hours", verbose_name="Movie Name", null=True, on_delete=models.CASCADE, default=None)
    episode = models.ForeignKey(Episode, related_name="series_hours", verbose_name="Episode Name", null=True, on_delete=models.CASCADE, default=None)
    # stream = models.ForeignKey(LiveStream, related_name="channel_hours", verbose_name="Stream Name", null=True, on_delete=models.CASCADE, default=None)
    name = models.CharField(max_length=50,blank=True, null=True, verbose_name="Name")
    image = models.FileField(upload_to='OTT/static/image/watch_hours', verbose_name='Stream Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    category_type = models.CharField(max_length=50,blank=True, null=True, verbose_name="Category Type")
    watch_hours = models.CharField(max_length=5000,blank=True, null=True, verbose_name="Watch Hours")
    views = models.CharField(max_length=1000,blank=True, null=True, verbose_name="Views", default=0)
    no_of_download = models.CharField(max_length=1000,blank=True, null=True, verbose_name="No of Download")
    plan_detail = models.CharField(max_length=25,blank=True, null=True, verbose_name="Plan Details")
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.name


class slideBanner(models.Model):
    # bannerID = models.BigIntegerField(verbose_name="Banner id")
    videoType = models.CharField(max_length=25 ,verbose_name="Video Type")
    # sliderTitle = models.CharField(max_length=200 ,verbose_name="Slider Title")
    movie = models.ForeignKey(Movie, related_name="select_movie", verbose_name="Movie", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="select_series", verbose_name="Series", null=True, on_delete=models.CASCADE, default=None)
    # stream = models.ForeignKey(LiveStream, related_name="select_stream", verbose_name="Live Stream", null=True, on_delete=models.CASCADE, default=None)
    slider_type = models.CharField(max_length=10, verbose_name="Slider Type", default='Active')
    web_banner = models.FileField(upload_to='OTT/static/image/Slider/', verbose_name='Web Banner', null=True, blank=True,
                             validators=[validators.validate_file_extension_image_and_video])
    app_banner = models.FileField(upload_to='OTT/static/image/Slider', verbose_name='App Banner', null=True, blank=True,
                             validators=[validators.validate_file_extension_image_and_video])
    video_url = models.CharField(max_length=500, verbose_name="Video URL", null=True)
    
    status = models.CharField(max_length=10, verbose_name="is slider Active", default='Active')
    set_sequence = models.IntegerField(verbose_name="Set Sequence", null = True)
    expiry_date = models.DateField(verbose_name='Expiry Date', null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.id
 

class Wishlist(models.Model):
    # wishlistID = models.BigIntegerField(verbose_name="Wishlist id")
    # mainUser = models.ForeignKey(UserDetail, verbose_name="Main User", on_delete=models.CASCADE, default=None)
    profile_ID = models.ForeignKey(Profile, verbose_name="Profile Name", on_delete=models.CASCADE, default=None)
    movie = models.ForeignKey(Movie, related_name="wishlist_movie", verbose_name="Movie", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="wishlist_series", verbose_name="Series", null=True, on_delete=models.CASCADE, default=None)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.profile_ID

class Transaction(models.Model):
    user = models.ForeignKey(UserDetail, related_name="user_details_transaction", verbose_name="Select User", null=True, on_delete=models.CASCADE, default=None)
    email = models.CharField(max_length=100 ,verbose_name="Email", null=True)
    mobile_no = models.CharField(max_length=15, verbose_name="Phone Number", null=True) 
    plan = models.ForeignKey(Subscription, related_name="select_plan_transaction", verbose_name="Select Plan", null=True, on_delete=models.CASCADE, default=None)
    gateway = models.CharField(max_length=250, verbose_name="Gateway", null=True) 
    payment_amount = models.CharField(max_length=100, verbose_name="Payment Amount", null=True) 
    payment_method = models.CharField(max_length=255, verbose_name="Payment Method", null=True) 
    payment_id = models.CharField(max_length=500, verbose_name="Payment ID", null=True) 
    device_id = models.CharField(max_length=255, verbose_name="Device Id", null=True) 
    device_type = models.CharField(max_length=255, verbose_name="Device Type", null=True) 
    movie = models.ForeignKey(Movie, related_name="select_movie_transaction", verbose_name="Select Movie", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="select_series_transaction", verbose_name="Select Series", null=True, on_delete=models.CASCADE, default=None)
    transaction_type = models.CharField(max_length=150, verbose_name="Transaction Type", null=True) 
    promocode = models.CharField(max_length=150, verbose_name="Transaction Type", null=True) 
    location = models.CharField(max_length=150, verbose_name="Location", null=True) 
    date = models.DateField(verbose_name='Date', null=True)
    status = models.CharField(max_length=10, verbose_name="Transaction Status",  null= True)
    created_at = models.DateField(auto_now_add=True, null=True)

    def __str__(self):
        return "%s" % self.id


class Notification(models.Model):
    # customers = models.ManyToManyField(UserDetail,verbose_name="Customers", blank= True)
    notification_title = models.CharField(max_length=100, verbose_name="Notification Title", null= True) 
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    notification_image = models.FileField(upload_to='OTT/static/image/notification_image', verbose_name='Notification Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image]) 
    # notification_read = models.CharField(max_length=10, verbose_name="Transaction Status", default='false')
    
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id + ' - ' + self.notification_title

class UserNotification(models.Model):
    notification = models.ForeignKey(Notification, related_name="user_id_notification", verbose_name="Notification", null=True, on_delete=models.CASCADE, default=None)
    customers = models.ForeignKey(UserDetail, related_name="customer_notification", verbose_name="Select User", null=True, on_delete=models.CASCADE, default=None)
    notification_read = models.CharField(max_length=10, verbose_name="Transaction Status", default='false')
    
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id


class ContinueWatching(models.Model):
    user = models.ForeignKey(UserDetail, related_name="users", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    profile = models.ForeignKey(Profile, related_name="profile", verbose_name="Profile ID", null=True, on_delete=models.CASCADE, default=None)
    select_type = models.CharField(max_length=50 ,verbose_name="Select Type", null=True)
    movie = models.ForeignKey(Movie, related_name="movie", verbose_name="Movie Name", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="serie", verbose_name="Series Name", null=True, on_delete=models.CASCADE, default=None)
    episode = models.ForeignKey(Episode, related_name="episode", verbose_name="Episode Name", null=True, on_delete=models.CASCADE, default=None)
    last_watching_time = models.TimeField(default=None, null= True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id

class Login(models.Model):
    user = models.ForeignKey(UserDetail, related_name="login_users", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    deviceId  = models.CharField(max_length=100, verbose_name="Device ID", null=True)
    deviceType  = models.CharField(max_length=100, verbose_name="Device Type", null=True)
    countryCode = models.CharField(max_length=15, verbose_name="Country Code",  null=True)
    last_used = models.CharField(max_length=70, verbose_name="Last Used", null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id


class Complaint(models.Model):
    user = models.ForeignKey(UserDetail, related_name="complaint_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    complaint_type  = models.CharField(max_length=100, verbose_name="Complaint Type", null=True)
    name  = models.CharField(max_length=100, verbose_name="Name", null=True)
    email  = models.CharField(max_length=100, verbose_name="Email", null=True)
    mobileNumber = models.CharField(max_length=15, verbose_name="Mobile Number",  null=True)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    image = models.FileField(upload_to='OTT/static/image/complaint', verbose_name='Complaint Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image]) 
    status = models.CharField(max_length=10, verbose_name="is Complaint Open", default='Open', null= True)
    closed_at = models.CharField(max_length=15, verbose_name="Closed Date",  null=True)
    complaint_id = models.CharField(max_length=100, verbose_name="Compaint ID", null=True)
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id


class Subscription_status(models.Model):
    user = models.ForeignKey(UserDetail, related_name="status_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    subscribe_plan = models.ForeignKey(Subscription, related_name="subscribe_plan", verbose_name="Subscribe Plan", null=True, on_delete=models.CASCADE, default=None)
    movie = models.ForeignKey(Movie, related_name="rental_movie", verbose_name="Select Movie", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="rental_series", verbose_name="Select Series", null=True, on_delete=models.CASCADE, default=None)
    transaction = models.ForeignKey(Transaction, related_name="transaction", verbose_name="Transaction Id", null=True, on_delete=models.CASCADE, default=None)
    subscription_type = models.CharField(max_length=100, verbose_name="Subscription Type", null=True)
    expiry_date = models.DateField(verbose_name='Expire Date', null=True)
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id

class AboutUs(models.Model):
    user = models.ForeignKey(UserDetail, related_name="about_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    email = models.CharField(max_length=150,verbose_name="Email", null=True,blank=True) 
    mobileNumber = models.TextField(max_length=150,verbose_name="Mobile Number", null=True,blank=True) 
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    facebook_url = models.CharField(max_length=1500, verbose_name="Facebook URL",  null=True)
    linkedln_url = models.CharField(max_length=1500, verbose_name="LinkedIn URL",  null=True)
    youtube_url = models.CharField(max_length=1500, verbose_name="Youtube URL",  null=True)
    instagram_url = models.CharField(max_length=1500, verbose_name="Instagram URL",  null=True)
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id

class PrivacyPolicy(models.Model):
    user = models.ForeignKey(UserDetail, related_name="privacy_policy_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    
    def __str__(self):
        return "%s" % self.id

class TermsAndCondition(models.Model):
    user = models.ForeignKey(UserDetail, related_name="terms_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    
    def __str__(self):
        return "%s" % self.id

class RefundPolicy(models.Model):
    user = models.ForeignKey(UserDetail, related_name="refund_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    
    def __str__(self):
        return "%s" % self.id


class download(models.Model):
    user = models.ForeignKey(UserDetail, related_name="download_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    profile = models.ForeignKey(Profile, related_name="download_profile", verbose_name="User profile", null=True, on_delete=models.CASCADE, default=None)
    movie = models.ForeignKey(Movie, related_name="download_movie", verbose_name="Select Movie", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="download_series", verbose_name="Select Series", null=True, on_delete=models.CASCADE, default=None)
    episode = models.ForeignKey(Episode, related_name="download_episode", verbose_name="Select Episode", null=True, on_delete=models.CASCADE, default=None)
    device_name = models.CharField(max_length=100, verbose_name="Device Name",  null=True)
    location = models.CharField(max_length=100, verbose_name="Location",  null=True)
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id

class downloadHistory(models.Model):
    user = models.ForeignKey(UserDetail, related_name="download_history_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    profile = models.ForeignKey(Profile, related_name="download_history_profile", verbose_name="User profile", null=True, on_delete=models.CASCADE, default=None)
    movie = models.ForeignKey(Movie, related_name="download_history_movie", verbose_name="Select Movie", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="download_history_series", verbose_name="Select Series", null=True, on_delete=models.CASCADE, default=None)
    episode = models.ForeignKey(Episode, related_name="download_history_episode", verbose_name="Select Episode", null=True, on_delete=models.CASCADE, default=None)
    device_name = models.CharField(max_length=100, verbose_name="Device Name",  null=True)
    location = models.CharField(max_length=100, verbose_name="Location",  null=True)
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id
    
class userWatchedHistory(models.Model):
    # user = models.ForeignKey(UserDetail, related_name="watch_history_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    user = models.CharField(max_length=500, verbose_name="User email",  null=True)
    name = models.CharField(max_length=500, verbose_name="Movie/Series Name",  null=True)
    watch_hours = models.CharField(max_length=500, verbose_name="Total Watch Hours",  null=True)
    # last_watch_on = models.DateTimeField(auto_now_add=True)
    last_watch_on = models.CharField(max_length=100, verbose_name="last_watch_on",  null=True)

    watch_by = models.CharField(max_length=500, verbose_name="Watch By",  null=True)
    
    # watch_by = models.ForeignKey(Profile, related_name="watch_history_profile", verbose_name="User profile", null=True, on_delete=models.CASCADE, default=None)
    device_name = models.CharField(max_length=100, verbose_name="Device Name",  null=True)
    location = models.CharField(max_length=100, verbose_name="Location",  null=True)

    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id

class rentalMovie(models.Model):
    user = models.ForeignKey(UserDetail, related_name="rental_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    profile = models.ForeignKey(Profile, related_name="rental_profile", verbose_name="User profile", null=True, on_delete=models.CASCADE, default=None)
    name = models.CharField(max_length=1000, verbose_name="Movie/ Series Name",  null=True)
    
    # movie = models.ForeignKey(Movie, related_name="rent_movie", verbose_name="Select Movie", null=True, on_delete=models.CASCADE, default=None)
    # series = models.ForeignKey(Series, related_name="rent_series", verbose_name="Select Series", null=True, on_delete=models.CASCADE, default=None)
    # episode = models.ForeignKey(Episode, related_name="rent_episode", verbose_name="Select Episode", null=True, on_delete=models.CASCADE, default=None)
    device_name = models.CharField(max_length=100, verbose_name="Device Name",  null=True)
    device_id = models.CharField(max_length=100, verbose_name="Device Id",  null=True)
    location = models.CharField(max_length=100, verbose_name="Location",  null=True)
    created_at = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id


class dailyRevenueDate(models.Model):
    # user = models.ForeignKey(UserDetail, related_name="watch_history_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    monday = models.CharField(max_length=20, verbose_name="Monday",  null=True)
    tuesday = models.CharField(max_length=20, verbose_name="Tuesday",  null=True)
    wednesday = models.CharField(max_length=20, verbose_name="Wednesday",  null=True)
    thursday = models.CharField(max_length=20, verbose_name="Thursday",  null=True)
    friday = models.CharField(max_length=20, verbose_name="Friday",  null=True)
    saturday = models.CharField(max_length=20, verbose_name="Saturday",  null=True)
    sunday = models.CharField(max_length=20, verbose_name="Sunday",  null=True)
    
    def __str__(self):
        return "%s" % self.id


class movieLikeDislike(models.Model):
    # wishlistID = models.BigIntegerField(verbose_name="Wishlist id")
    # mainUser = models.ForeignKey(UserDetail, verbose_name="Main User", on_delete=models.CASCADE, default=None)
    profile = models.ForeignKey(Profile, verbose_name="Profile Name", on_delete=models.CASCADE, default=None)
    movie = models.ForeignKey(Movie, related_name="like_movie", verbose_name="Movie", null=True, on_delete=models.CASCADE, default=None)
    like = models.CharField(max_length=20, verbose_name="Like",  null=True)
    dislike = models.CharField(max_length=20, verbose_name="Dislike",  null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.profile


class appSetting(models.Model):
    app_version = models.CharField(max_length=50, verbose_name="App Version",  null=True)
    developed_by = models.CharField(max_length=100, verbose_name="Developed By",  null=True)
    support_email = models.CharField(max_length=100, verbose_name="Support Email",  null=True)
    mobile_number = models.CharField(max_length=100, verbose_name="Mobile Number",  null=True)
    app_logo = models.FileField(upload_to='OTT/static/image/app_setting', verbose_name='App Logo', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    
    def __str__(self):
        return "%s" % self.app_version


class WebLoginHistory(models.Model):
    user = models.ForeignKey(UserDetail, related_name="weblogin_usersHistory", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    email = models.CharField(max_length=100, verbose_name="Email",  null=True)
    login_time = models.CharField(max_length=100, verbose_name="Login Time",  null=True)

    
    def __str__(self):
        return "%s" % self.id
