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
    price = models.IntegerField(blank=True, null=True, verbose_name='Subscription Price')
    restricrt_no_of_device = models.IntegerField(blank=True, null=True, verbose_name='Restricrt No of Device')
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    # subscriptionType = models.CharField(max_length=500 ,verbose_name="Subscription Type", null=True,)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.id + ' ' + self.plan_name

class UserDetail(models.Model):
    # user_ID = models.CharField(max_length=100, verbose_name="User ID",null=True)
    email = models.CharField(max_length=200, verbose_name="User Email")
    countryCode = models.CharField(max_length=15, verbose_name="Country Code",  null=True)
    mobileNumber = models.CharField(max_length=15, verbose_name="Mobile Number",  null=True)
    userType = models.ForeignKey(Role, related_name="role", null=True,verbose_name="User Role", on_delete=models.CASCADE, default="2")
    firstName = models.CharField(max_length=200, verbose_name="First Name", null=True)
    lastName = models.CharField(max_length=200, verbose_name="Last Name", null=True)
    birthDate = models.DateField(verbose_name='Birth Date', null=True)
    isActive = models.CharField(max_length=3, verbose_name="is user Active", default='yes')
    isDelete = models.CharField(max_length=3, verbose_name="is user Delete", default='no')
    logicType = models.IntegerField(blank=True, null=True, verbose_name='Logic Type')
    userLocation = models.CharField(max_length=200, verbose_name="User Location", null=True)
    user_role = models.CharField(max_length=20, verbose_name="User Role", null=True)
    # googleID = models.CharField(max_length=100, verbose_name="Google ID", null=True)
    # facebookID = models.CharField(max_length=100, verbose_name="Facebook ID", null=True)
    socialId  = models.CharField(max_length=100, verbose_name="Social ID", null=True)
    deviceId  = models.CharField(max_length=100, verbose_name="Device ID", null=True)
    deviceType  = models.CharField(max_length=100, verbose_name="Device Type", null=True)
    socialType  = models.CharField(max_length=100, verbose_name="Social Type", null=True)
    lastLoginDate = models.DateTimeField(auto_now_add=True, verbose_name='Last Login Date')
    subscription = models.ForeignKey(Subscription, related_name="subscription_ID", verbose_name="Subscription ID", null=True, on_delete=models.CASCADE, default=None)
    lastRenewedON = models.DateField(verbose_name='Last Renewed On',null=True)
    modificationON = models.DateTimeField(null=True, verbose_name='Modification On')
    OTP = models.CharField(max_length=50, blank=True, null=True, verbose_name='OTP')
    otpVerification = models.CharField(max_length=3, default='no',blank=True, null=True, verbose_name='OTP Verification')
    otpVerificationTime = models.DateTimeField(verbose_name='OTP Verification Time', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
     
    def __str__(self):
        return "%s" % self.email

class Avatar(models.Model):
    avatarName = models.CharField(max_length=100, verbose_name="Avatar Name", null=True)
    avatarImage = models.FileField(upload_to='static/image/avatar', verbose_name='Avatar Images', null=True, blank=True,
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

    def __str__(self):
        return "%s" % self.profileName


class UserRight(models.Model):
    # profileID = models.BigIntegerField(verbose_name="Profile id")
    user = models.ForeignKey(UserDetail, related_name="user_ID", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    create = models.BooleanField(default = False, verbose_name='Create')
    edit = models.BooleanField(default = False, verbose_name='Edit')
    view = models.BooleanField(default = False, verbose_name='View')
    delete = models.BooleanField(default = False, verbose_name='Delete')
    export_excel = models.BooleanField(default = False, verbose_name='Export Excel')
    
    def __str__(self):
        return "%s" % self.profileName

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

    
    def __str__(self):
        return "%s" % self.subcategory_name

class Language(models.Model):
    # genreID = models.BigIntegerField(verbose_name="Genre id ")
    
    language_name = models.CharField(max_length=100, verbose_name="Language Name", null = True)
    language_image = models.FileField(upload_to='OTT/static/image/language_image', verbose_name='Language Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    
    def __str__(self):
        return "%s" % self.language_name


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
    movie_name = models.CharField(max_length=500, verbose_name="Movie Name")
    movie_category = models.ForeignKey(Category, related_name="Movie_category", verbose_name="Category", null=True, on_delete=models.CASCADE, default=None)
    movie_subcategory = models.ForeignKey(Subcategory, related_name="Movie_Subcategory", verbose_name="Subcategory", null=True, on_delete=models.CASCADE, default=None)
    movie_access = models.CharField(max_length=10, verbose_name="Movie Access",default=None)
    movie_language = models.ForeignKey(Language, related_name="Movie_Subcategory", verbose_name="Language", null=True, on_delete=models.CASCADE, default=None)
    movie_genre = models.ManyToManyField(Genre,verbose_name="Genre", blank= True)
    movie_duration = models.CharField(max_length=50, verbose_name="Movie Durations", null=True)
    movie_cast = models.ManyToManyField(Cast,verbose_name="Cast", blank= True)
    publish_type = models.CharField(max_length=5, verbose_name="Movie Publish Type", null=True)
    publish_time = models.TimeField(default=None, null= True)
    release_date = models.DateField(default=None, null= True)
    movie_description = models.TextField(verbose_name="Movie Description", null=True,blank=True) 
    movieLink_360p = models.CharField(max_length=500, verbose_name="Movie Link 360p", null=True)
    movieLink_480p = models.CharField(max_length=500, verbose_name="Movie Link 480p", null=True)
    movieLink_720p = models.CharField(max_length=500, verbose_name="Movie Link 720p", null=True)
    movieLink_1080p = models.CharField(max_length=500, verbose_name="Movie Link 1080p", null=True)
    movie_trailer = models.CharField(max_length=500, verbose_name="Movie Trailer", null=True)    
    movie_thumbnail = models.FileField(upload_to='OTT/static/image/movies/thumbnail', verbose_name='Movie Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    movie_poster = models.FileField(upload_to='OTT/static/image/movies/poster', verbose_name='Movie Poster', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
  
    movie_is_for18Plus = models.CharField(max_length=3, verbose_name="movie is for 18+", null=True)
    subtitles = models.CharField(max_length=8, verbose_name="Subtitle", null=True)
    allow_download = models.CharField(max_length=3, verbose_name="Allow Download", null=True)
    price_per_ticket = models.IntegerField(blank=True, null=True)
    active = models.CharField(max_length=3, verbose_name="is Movie Active", default='yes')
    movieViews = models.IntegerField(blank=True, null=True)
    movieLikes = models.IntegerField(blank=True, null=True)
    movieDislikes = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(UserDetail, related_name="Movie_category", verbose_name="User", null=True, on_delete=models.CASCADE, default=None)

    
    def __str__(self):
        return "%s" % self.movie_name  

class Series(models.Model):
    series_name = models.CharField(max_length=500, verbose_name="Series_Name", null = False, default= None)
    season = models.CharField(max_length=50,blank=True, null=True, verbose_name="Total Season")
    language = models.CharField(max_length=500, verbose_name="Series Language",default=None)
    genre = models.ManyToManyField(Genre, related_name="seriesGenre", verbose_name="Genre", default=None)
    series_type = models.CharField(max_length=25, verbose_name="Series Type", null = False, default= None)
    series_thumbnail = models.FileField(upload_to='OTT/static/image/series/thumbnail', verbose_name='series Thumbnail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    series_poster = models.FileField(upload_to='OTT/static/image/series/poster', verbose_name='series Poster', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    series_description = models.TextField(verbose_name="Series Description", null=True,blank=True) 
    price_per_ticket = models.IntegerField(blank=True, null=True)
    seriesViews = models.IntegerField(blank=True, null=True, verbose_name="Series Views")
    # series_category = models.ForeignKey(Category, related_name="seriesCategory", verbose_name="Category", null=True, on_delete=models.CASCADE, default=None)
    # series_subcategory = models.ForeignKey(Subcategory, related_name="seriesSubategory", verbose_name="Subcategory", null=True, on_delete=models.CASCADE, default=None)
    # series_trailer = models.CharField(max_length=500, verbose_name="Series Trailer")
    # seriesLikes = models.IntegerField(blank=True, null=True, verbose_name="Series Likes")
    # seriesDislikes = models.IntegerField(blank=True, null=True, verbose_name="Series Dislikes")
    # seriesPublishType = models.CharField(max_length=5, verbose_name="Episode Publish Type", null=True,)
    # laterSeriesTime = models.TimeField(default=None, null=True,)
    # laterSeriesDate = models.DateField(default=None, null=True,)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.series_name

class Episode(models.Model):
    series_name = models.ForeignKey(Series, related_name="series_names", verbose_name="Series Name", null=True, on_delete=models.CASCADE, default=None)
    season = models.CharField(max_length=50,blank=True, null=True, verbose_name="Select Season")
    access = models.CharField(max_length=10, verbose_name="Episode Access",default=None)
    episode_title = models.CharField(max_length=500, verbose_name="Episode Name")
    episode_number = models.IntegerField(blank=True, null=True, verbose_name="Episode Number")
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
    episode_thumbnail = models.FileField(upload_to='OTT/static/image/episode/thumbnail', verbose_name='Episode Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    episode_poster = models.FileField(upload_to='OTT/static/image/episode/poster', verbose_name='Episode Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    set_position = models.CharField(max_length=3, verbose_name="Set Position", null= True)
    episode_is_for18Plus = models.CharField(max_length=3, verbose_name="Episode is for 18+", null=True)
    subtitles = models.CharField(max_length=8, verbose_name="Subtitle", null=True)
    allow_download = models.CharField(max_length=3, verbose_name="Allow Download", null=True)
    active = models.CharField(max_length=3, verbose_name="is Episode Active", default='yes')
    episodeViews = models.IntegerField(blank=True, null=True, verbose_name='Episode Views')
    # episodeLikes = models.IntegerField(blank=True, null=True, verbose_name='Episode Likes')
    # episodeDislikes = models.IntegerField(blank=True, null=True, verbose_name='Episode Dislikes')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.series_name + ' '+ self.episode_title

class DistributorManagment(models.Model):
    # distributorID = models.BigIntegerField(verbose_name="Distributor id")
    distributor_email = models.EmailField(max_length=100 ,verbose_name="Distributor Email")
    distributor_name = models.CharField(max_length=500, verbose_name="Distributor Name")
    mobileNumber = models.CharField(max_length=15, verbose_name="Distributor Phone Number")
    company_name = models.CharField(max_length=200, verbose_name="Company Name")
    company_logo = models.FileField(upload_to='OTT/static/image/company/logo', verbose_name='Company Logo', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    commission_percentage = models.CharField(max_length=20, verbose_name="Commission Percentage", null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.distributor_name

class AdvertisorManagment(models.Model):
    # advertisorID = models.BigIntegerField(verbose_name="Advertisor id")
    email = models.EmailField(max_length=100 ,verbose_name="Advertisor Email")
    name = models.CharField(max_length=500, verbose_name="Advertisor Name")
    phone_number = models.CharField(max_length=15, verbose_name="Advertisor Phone Number")
    password = models.CharField(max_length=250, verbose_name="Advertisor Password")
    company_name = models.CharField(max_length=200, verbose_name="Company Name")
    company_logo = models.FileField(upload_to='OTT/static/image/company/logo', verbose_name='Company Logo', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    payment = models.CharField(max_length=20, verbose_name="Payment")
    commission = models.CharField(max_length=20, verbose_name="Commission")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.company_name


class Advertise(models.Model):
    # advertiseID = models.BigIntegerField(verbose_name="Advertise id")
    advertise_name = models.CharField(max_length=500 ,verbose_name="Advertise Name")
    advertisor = models.ForeignKey(AdvertisorManagment, related_name="advertisor_name", verbose_name="Advertisor Name", null=True, on_delete=models.CASCADE, default=None)
    description = models.TextField(verbose_name="Advertise Description", null=True,blank=True) 
    thumbnail = models.FileField(upload_to='OTT/static/image/advertise/thumbnail', verbose_name='Advertise Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    duration = models.CharField(max_length=50, verbose_name="Advertise Durations")
    advertise_link = models.CharField(max_length=500, verbose_name="Advertise Link")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.advertise_name


class AdvertiseInMovie(models.Model):
    advertise = models.ForeignKey(Advertise, related_name="advertises_name", verbose_name="Advertise Name", null=True, on_delete=models.CASCADE, default=None)
    movie = models.ForeignKey(Movie, related_name="movies_name", verbose_name="Movie Name", null=True, on_delete=models.CASCADE, default=None)
    time = models.TimeField(default=None)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.movie  


class LiveStreamCategory(models.Model):
    category_name = models.CharField(max_length=100, verbose_name="Avatar Name", null=True)
    image = models.FileField(upload_to='OTT/static/image/Live_stream_category', verbose_name='Avatar Images', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])    
    created_at = models.DateTimeField(auto_now_add=True)
     
    def __str__(self):
        return "%s" % self.category_name

class LiveStream(models.Model):
    # streamID = models.BigIntegerField(verbose_name="Stream id")
    stream_category = models.ForeignKey(LiveStreamCategory, related_name="Stream_category", verbose_name="Streaming Category", null=True, on_delete=models.CASCADE, default=None)
    stream_type = models.CharField(max_length=10, verbose_name="Stream Type", null= True)
    channel_name = models.CharField(max_length=500 ,verbose_name="Channel Name", null= True)
    channel_live_url = models.CharField(max_length=1000 ,verbose_name="Channel Live URL", null= True)
    publish_type = models.CharField(max_length=10, verbose_name="Publish Type", null= True)
    streaming_date = models.DateField(default=None, verbose_name='Streaming Date', null= True)
    description = models.TextField(verbose_name="Description", null=True,blank=True) 
    thumbnail = models.FileField(upload_to='OTT/static/image/liveStream/thumbnail', verbose_name='Stream Thumbail', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    poster = models.FileField(upload_to='OTT/static/image/liveStream/poster', verbose_name='Stream Poster', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    # streamType = models.CharField(max_length=10, verbose_name="Stream Type",default=None)
    # paidAmount = models.IntegerField(blank=True, null=True, verbose_name='Paid Amount')
    
    # upcomingStreamTime = models.TimeField(default=None, verbose_name='Upcoming Stream Time')
    # active = models.CharField(max_length=3, verbose_name="is Stream Active", default='yes')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.channel_name

class slideBanner(models.Model):
    # bannerID = models.BigIntegerField(verbose_name="Banner id")
    videoType = models.CharField(max_length=25 ,verbose_name="Video Type")
    sliderTitle = models.CharField(max_length=200 ,verbose_name="Slider Title")
    movie = models.ForeignKey(Movie, related_name="select_movie", verbose_name="Movie", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="select_series", verbose_name="Series", null=True, on_delete=models.CASCADE, default=None)
    stream = models.ForeignKey(LiveStream, related_name="select_stream", verbose_name="Live Stream", null=True, on_delete=models.CASCADE, default=None)
    streamThumbnail = models.FileField(upload_to='OTT/static/image/Slider', verbose_name='Slider Image', null=True, blank=True,
                             validators=[validators.validate_file_extension_image])
    active = models.CharField(max_length=3, verbose_name="is slider Active", default='no')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.sliderTitle
 

class Wishlist(models.Model):
    # wishlistID = models.BigIntegerField(verbose_name="Wishlist id")
    mainUser = models.ForeignKey(UserDetail, verbose_name="Main User", on_delete=models.CASCADE, default=None)
    profileID = models.ForeignKey(Profile, verbose_name="Profile Name", on_delete=models.CASCADE, default=None)
    movie = models.ForeignKey(Movie, related_name="wishlist_movie", verbose_name="Movie", null=True, on_delete=models.CASCADE, default=None)
    series = models.ForeignKey(Series, related_name="wishlist_series", verbose_name="Series", null=True, on_delete=models.CASCADE, default=None)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.mainUser

class Transaction(models.Model):
    # transactionID = models.BigIntegerField(verbose_name="Transaction id")
    email = models.CharField(max_length=100 ,verbose_name="Email")
    phoneNumber = models.CharField(max_length=15, verbose_name="Phone Number") 
    # userID = models.ForeignKey(UserDetails, related_name="user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    subscriptionPlan = models.ForeignKey(Subscription, related_name="subscription_plan", verbose_name="Subscription Plan", null=True, on_delete=models.CASCADE, default=None)
    amount = models.IntegerField(blank=True, null=True, verbose_name='Amount')
    paymentID = models.CharField(max_length=500 ,verbose_name="Payment ID")
    paymentDateTime = models.DateTimeField(auto_now_add=True, verbose_name='Payment Time Date')
    transactionStatus  = models.CharField(max_length=10 ,verbose_name="Transaction Status")

    def __str__(self):
        return "%s" % self.transactionID
