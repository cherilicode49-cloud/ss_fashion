from rest_framework import serializers
from . import models
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.http import HttpResponse
from rest_framework.renderers import JSONRenderer
from django.contrib.auth import authenticate
from datetime import datetime

class CastSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Cast
        fields = '__all__'



class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(required = True)
    # password2 = serializers.CharField(required = True)
    
    class Meta:
        model = User
        fields = [ 
            'username',
            'email',
            'password',
            # 'password2'
        ]
        extra_kwargs = {
            'password':{'write_only': True},
            'password2':{'write_only': True}
        }

    def create(self, validated_data):
        username = validated_data.get('username')
        email = validated_data.get('email')
        password = validated_data.get('password')
        # password2 = validated_data.get('password2')
        user = User(username = username, email = email )
        user.set_password(password)
        user.save()
        return user

    def update(self,instance ,validated_data):
        print('42287722')
        username = validated_data.get('username')
        email = validated_data.get('email')
        password = validated_data.get('password')
        # password2 = validated_data.get('password2')
        
        # if password == password2:
        instance.email = validated_data.get('email', instance.email)
        instance.set_password(password)            
        instance.save()
        return instance
        

class UserSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = models.UserDetail
        fields = [ 'email', 'mobileNumber', 'firstName', 'lastName','OTP', 'social_token', 'userLocation','countryCode','deviceId', 'socialType', 'deviceType', 'userType']

class UserForgotPasswordSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = models.UserDetail
        fields = ['mobileNumber','OTP']

    def update(self, instance, validated_data):

        instance.OTP = validated_data.get('OTP', instance.OTP)
        instance.save()
        return instance


class UserRoleSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.Role
        fields = '__all__'

class UserRightSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.UserRight
        fields = '__all__'

    def update(self, instance, validated_data):

        instance.id = validated_data.get('id', instance.id)
        instance.user = validated_data.get('user', instance.user)
        instance.module_name = validated_data.get('module_name', instance.module_name)
        instance.create = validated_data.get('create', instance.create)
        instance.edit = validated_data.get('edit', instance.edit)
        instance.view = validated_data.get('view', instance.view)
        instance.delete = validated_data.get('delete', instance.delete)
        instance.export_excel = validated_data.get('export_excel', instance.export_excel)
        instance.import_excel = validated_data.get('import_excel', instance.import_excel)
        
        instance.save()
        return instance

    
    def to_representation(self, instance):
        self.fields['module'] =  ModuleRightsSerializer(read_only=True)
        return super(UserRightSerializer, self).to_representation(instance)

class SocialIDUserRegisterSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = [ 'username','email']

    def create(self, validated_data):
        username = validated_data.get('username')
        email = validated_data.get('username')
        # username = email
        user = User(username = username, email = email )
        user.save()
        return user


class SocialUserSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = models.UserDetail
        fields = [ 'email', 'firstName', 'lastName','social_token', 'deviceId', 'socialType', 'deviceType']


class otpVerificationSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = models.UserDetail
        fields = [ 'email', 'mobileNumber', 'OTP', 'otpVerificationTime']

    def update(self, instance, validated_data):
        
        instance.OTP = validated_data.get('OTP', instance.OTP)
        instance.otpVerificationTime = validated_data.get('otpVerificationTime', instance.otpVerificationTime)
        
        instance.save()
        return instance


class forgotOTPSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = models.UserDetail
        fields = [ 'email', 'mobileNumber', 'OTP', 'otpVerificationTime', 'otpVerification']

    def update(self, instance, validated_data):
        
        instance.OTP = validated_data.get('OTP', instance.OTP)
        instance.otpVerification = validated_data.get('otpVerification', instance.otpVerification)
        instance.otpVerificationTime = validated_data.get('otpVerificationTime', instance.otpVerificationTime)
        instance.save()
        return instance



class otpStatusSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = models.UserDetail
        fields = [ 'otpVerification']

    def update(self, instance, validated_data):
        
        instance.otpVerification = validated_data.get('otpVerification', instance.otpVerification)
        instance.save()
        return instance



class SubscriptionSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.Subscription
        fields = '__all__'

    def update(self, instance, validated_data):
        instance.id = validated_data.get('id', instance.id)
        instance.plan_name = validated_data.get('plan_name', instance.plan_name)
        instance.duration = validated_data.get('duration', instance.duration)
        instance.price = validated_data.get('price', instance.price)
        instance.restricrt_no_of_device = validated_data.get('restricrt_no_of_device', instance.restricrt_no_of_device)
        instance.description = validated_data.get('description', instance.description)
        instance.profile_limit = validated_data.get('profile_limit', instance.profile_limit)
        instance.status = validated_data.get('status', instance.status)
        instance.save()
        return instance


class UserDetailsSerializer(serializers.ModelSerializer):
    # subscription = SubscriptionSerializer(read_only=True, many=True)    
    class Meta:
        model = models.UserDetail
        fields = '__all__'

    def update(self, instance, validated_data):
        
        instance.id = validated_data.get('id', instance.id)
        instance.email = validated_data.get('email', instance.email)
        instance.countryCode = validated_data.get('countryCode', instance.countryCode)
        instance.mobileNumber = validated_data.get('mobileNumber', instance.mobileNumber)
        instance.userType = validated_data.get('userType', instance.userType)
        instance.firstName = validated_data.get('firstName', instance.firstName)
        instance.lastName = validated_data.get('lastName', instance.lastName)
        instance.birthDate = validated_data.get('birthDate', instance.birthDate)
        instance.isDelete = validated_data.get('isDelete', instance.isDelete)
        instance.isActive = validated_data.get('isActive', instance.isActive)
        instance.logicType = validated_data.get('logicType', instance.logicType)
        instance.userLocation = validated_data.get('userLocation', instance.userLocation)
        try:
            instance.user_role = validated_data.get('user_role', instance.user_role)
        except:
            pass
        instance.social_token = validated_data.get('social_token', instance.social_token)
        try:
            instance.devicelId = validated_data.get('devicelId', instance.devicelId)
        except:
            pass
        try:
            instance.deviceType = validated_data.get('deviceType', instance.deviceType)
        except:
            pass
        
        instance.socialType = validated_data.get('socialType', instance.socialType)
        instance.lastLoginDate = validated_data.get('lastLoginDate', instance.lastLoginDate)
        instance.subscription = validated_data.get('subscription', instance.subscription)
        instance.lastRenewedON = validated_data.get('lastRenewedON', instance.lastRenewedON)
        instance.modificationON = validated_data.get('modificationON', instance.modificationON)
        instance.OTP = validated_data.get('OTP', instance.OTP)
        instance.otpVerification = validated_data.get('otpVerification', instance.otpVerification)
        instance.otpVerificationTime = validated_data.get('otpVerificationTime', instance.otpVerificationTime)
        instance.created_at = validated_data.get('created_at', instance.created_at)
        
        instance.save()
        return instance

    def to_representation(self, instance):
        self.fields['userType'] =  UserRoleSerializer(read_only=True)
        return super(UserDetailsSerializer, self).to_representation(instance)

class ProfileSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.Profile
        fields = '__all__'

    def update(self, instance, validated_data):
        
        instance.id = validated_data.get('id', instance.id)
        instance.user = validated_data.get('user', instance.user)
        instance.profileName = validated_data.get('profileName', instance.profileName)
        instance.avatar = validated_data.get('avatar', instance.avatar)
        instance.profileType = validated_data.get('profileType', instance.profileType)
        instance.interest = validated_data.get('interest', instance.interest)
        
        instance.save()
        return instance

    def to_representation(self, instance):
        self.fields['avatar'] =  AvatarSerializer(read_only=True)
        return super(ProfileSerializer, self).to_representation(instance)


class CategorySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.Category
        fields = '__all__'



class SubcategorySerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.category_name')


    class Meta:
        model = models.Subcategory
        fields = '__all__'

    def update(self, instance, validated_data):
        
        instance.id = validated_data.get('id', instance.id)
        instance.category = validated_data.get('category', instance.category)
        instance.subcategory_name = validated_data.get('subcategory_name', instance.subcategory_name)
        instance.status = validated_data.get('status', instance.status)
        instance.save()
        return instance

    def to_representation(self, instance):
        self.fields['category'] =  CategorySerializer(read_only=True)
        return super(SubcategorySerializer, self).to_representation(instance)


class LanguageSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.Language
        fields = '__all__'


class GenreSerializer(serializers.ModelSerializer):


    class Meta:
        model = models.Genre
        fields = '__all__'


class MovieSerializer(serializers.ModelSerializer):
    movie_category = serializers.ReadOnlyField(source='movie_category.category_name')
    movie_subcategory = serializers.ReadOnlyField(source='movie_subcategory.subcategory_name')
    movie_language = serializers.ReadOnlyField(source='movie_language.language_name')  
    movie_genre = GenreSerializer(read_only=True, many=True)
    movie_cast = CastSerializer(read_only=True, many=True)
    
    class Meta:
        model = models.Movie
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['created_by'] =  UserDetailsSerializer(read_only=True)
        return super(MovieSerializer, self).to_representation(instance)


class UpcomingMovieSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.UpcomingMovie
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['movie_category'] =  CategorySerializer(read_only=True)
        self.fields['movie_subcategory'] =  SubcategorySerializer(read_only=True)
        self.fields['movie_language'] =  LanguageSerializer(read_only=True)
        self.fields['movie_genre'] =  GenreSerializer(read_only=True, many=True)
        self.fields['movie_cast'] =  CastSerializer(read_only=True, many=True)
        return super(UpcomingMovieSerializer, self).to_representation(instance)


class SeriesSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.Series
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['genre'] =  GenreSerializer(read_only=True, many=True)
        self.fields['language'] =  LanguageSerializer(read_only=True)
        self.fields['created_by'] =  UserDetailsSerializer(read_only=True)
        return super(SeriesSerializer, self).to_representation(instance)

class EpisodeSerializer(serializers.ModelSerializer):
    series_cast = CastSerializer(read_only=True, many=True)
    

    class Meta:
        model = models.Episode
        fields = '__all__'

    def to_representation(self, instance):
        # self.fields['series_cast'] =  CastSerializer(read_only=True, many=True)
        self.fields['series_name'] =  SeriesSerializer(read_only=True)
        return super(EpisodeSerializer, self).to_representation(instance)



class ModuleRightsSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.ModuleRights
        fields = '__all__'


class WishlistSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.Wishlist
        fields = '__all__'

    def update(self, instance, validated_data):
        
        instance.id = validated_data.get('id', instance.id)
        # instance.mainUser = validated_data.get('mainUser', instance.mainUser)
        instance.profile_ID = validated_data.get('profile_ID', instance.profile_ID)
        instance.movie = validated_data.get('movie', instance.movie)
        instance.series = validated_data.get('series', instance.series)
        instance.save()
        return instance

    def to_representation(self, instance):
        self.fields['movie'] =  MovieSerializer(read_only=True)
        self.fields['series'] =  SeriesSerializer(read_only=True)
        return super(WishlistSerializer, self).to_representation(instance)

class AvatarSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.Avatar
        fields = '__all__'

    def update(self, instance, validated_data):
        
        instance.id = validated_data.get('id', instance.id)
        instance.avatarName = validated_data.get('avatarName', instance.avatarName)
        instance.avatarImage = validated_data.get('avatarImage', instance.avatarImage)
        instance.save()
        return instance




class SlideBannerSerializer(serializers.ModelSerializer):   

    class Meta:
        model = models.slideBanner
        fields = '__all__'

    
    def to_representation(self, instance):
        self.fields['movie'] =  MovieSerializer(read_only=True)
        self.fields['series'] =  SeriesSerializer(read_only=True)
        return super(SlideBannerSerializer, self).to_representation(instance)

class NotificationSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.Notification
        fields = '__all__'
    
    def to_representation(self, instance):
        self.fields['customers'] =  UserDetailsSerializer(read_only=True, many=True)
        return super(NotificationSerializer, self).to_representation(instance)


class TransactionSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.Transaction
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['user'] =  UserDetailsSerializer(read_only=True)
        self.fields['movie'] =  MovieSerializer(read_only=True)
        self.fields['plan'] =  SubscriptionSerializer(read_only=True)
        return super(TransactionSerializer, self).to_representation(instance)

class TransactionsSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.Transaction
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['user'] =  UserDetailsSerializer(read_only=True)
        self.fields['plan'] =  SubscriptionSerializer(read_only=True)
        return super(TransactionsSerializer, self).to_representation(instance)



class ContinueWatchingSerializer(serializers.ModelSerializer): 

    class Meta:
        model = models.ContinueWatching
        fields = '__all__'

    def update(self, instance, validated_data):

        instance.id = validated_data.get('id', instance.id)
        instance.user = validated_data.get('user', instance.user)
        instance.profile = validated_data.get('profile', instance.profile)
        instance.select_type = validated_data.get('select_type', instance.select_type)
        instance.movie = validated_data.get('movie', instance.movie)
        instance.series = validated_data.get('series', instance.series)
        instance.episode = validated_data.get('episode', instance.episode)
        instance.last_watching_time = validated_data.get('last_watching_time', instance.last_watching_time)
        instance.save()
        return instance



class LoginSerializer(serializers.Serializer):
    """
    This serializer defines two fields for authentication:
      * username
      * password.
    It will try to authenticate the user with when validated.
    """
    class Meta:
        model = models.Login
        fields = '__all__'

    username = serializers.CharField(
        label="Username",
        write_only=True
    )
    password = serializers.CharField(
        label="Password",
        # This will be used when the DRF browsable API is enabled
        style={'input_type': 'password'},
        trim_whitespace=False,
        write_only=True
    )
    deviceId = serializers.CharField(
        label="deviceId",
        write_only=True
    )
    deviceType = serializers.CharField(
        label="deviceType",
        write_only=True
    )
    countryCode= serializers.CharField(
        label="countryCode",
        write_only=True
    )
    # FCMToken= serializers.CharField(
    #     label="FCMToken",
    #     write_only=True
    # )
    def validate(self, attrs):
        # Take username and password from request
        username = attrs.get('username')
        password = attrs.get('password')
        deviceId = attrs.get('deviceId')
        deviceType = attrs.get('deviceType')
        countryCode = attrs.get('countryCode')
        # FCMToken = attrs.get('FCMToken')
        # print(username, FCMToken, 'Cherkj')

        # username = attrs.get('username')

        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d %H:%M:%S")
        print(username, 'afkasg')
        if username.isdigit():
            
            check_user = User.objects.filter(username= username).count()
            print(check_user, 'Cheriuser')
            if check_user == 1:
                get_email = User.objects.filter(username= username).values_list('email', flat=True)[0]
                get_user_id = models.UserDetail.objects.filter(email = get_email).values_list('id', flat= True)
                for user_id in get_user_id:
                    user_id = user_id
                device_check = models.Login.objects.filter(deviceId = deviceId, deviceType = deviceType, user = user_id).count()    
                
                if device_check == 0:
                    device_count = models.Login.objects.filter(user = user_id).count()
                    if device_count < 1:
                        login_create = models.Login.objects.create(
                            countryCode = countryCode,
                            deviceId = deviceId,
                            deviceType = deviceType,
                            user_id = user_id,
                            last_used = current_time
                        )
                        login_create.save();
                        user = authenticate(request=self.context.get('request'),
                                                username=username, password=password)
                    
                        if not user:
                            print('12354646')    
                            attrs['wrong_password'] = 'wrong_password'
                            return attrs
                        attrs['user'] = user
                        return attrs
                    else:
                        attrs['max_device_reached'] = 'user'
                        return attrs
                else:
                    if username and password:
                        user = authenticate(request=self.context.get('request'),
                                            username=username, password=password)
                        if user:
                            get_id = models.Login.objects.filter(deviceId = deviceId, deviceType = deviceType, user = user_id).values_list('id', flat=True)[0]
                            login = models.Login.objects.get(id = get_id)
                            login.last_used = current_time
                            login.save()

                            user = models.UserDetail.objects.get(id = user_id)
                            user.lastLoginDate = current_time
                            user.save()
                        if not user:
                            print(False, 'adfadfadf')
                            attrs['wrong_password'] = 'wrong_password'
                            return attrs
                    else:
                        print('fakafgkjg, False')
                        msg = 'Both "username" and "password" are required.'
                        raise serializers.ValidationError(msg, code='authorization')
                    attrs['user'] = user
                    return attrs
        else:
            print('False CHeril')
            get_user_id = models.UserDetail.objects.filter(email = username).values_list('id', flat= True)
            for user_id in get_user_id:
                user_id = user_id
            print(user_id, 'user_id')
            device_check = models.Login.objects.filter(deviceId = deviceId, deviceType = deviceType, user = user_id).count()    
            
            if device_check == 0:
                device_count = models.Login.objects.filter(user = user_id).count()

                if device_count < 1:
                    login_create = models.Login.objects.create(
                        countryCode = countryCode,
                        deviceId = deviceId,
                        deviceType = deviceType,
                        user_id = user_id,
                        last_used = current_time
                    )
                    login_create.save();
                    user = authenticate(request=self.context.get('request'),
                                            username=username, password=password)
                
                    if not user:    
                        attrs['wrong_password'] = 'wrong_password'
                        return attrs
                    attrs['user'] = user
                    return attrs
                else:
                    attrs['max_device_reached'] = 'user'
                    return attrs
            else:

                get_username = User.objects.filter(email = username).values_list('username', flat=True)[0]
                username = get_username
                # print(username, 'useraem')
                if username and password:
                    user = authenticate(request=self.context.get('request'),
                                        username=username, password=password)
                    if user:
                        print(True, 'Shagi chi')
                        get_id = models.Login.objects.filter(deviceId = deviceId, deviceType = deviceType, user = user_id).values_list('id', flat=True)[0]
                        print(get_id, 'afsfasfkj')
                        login = models.Login.objects.get(id = get_id)
                        login.last_used = current_time
                        login.save()

                        user_details = models.UserDetail.objects.get(id = user_id)
                        user_details.lastLoginDate = current_time
                        user_details.save()

                        attrs['user'] = user
                        return attrs
                    
                    if not user:
                        attrs['wrong_password'] = 'wrong_password'
                        return attrs
                    
                else:
                    msg = 'Both "username" and "password" are required.'
                    raise serializers.ValidationError(msg, code='authorization')
                attrs['user'] = user
                return attrs


class SocialLoginSerializer(serializers.Serializer):
    """
    This serializer defines two fields for authentication:
      * username
      * password.
    It will try to authenticate the user with when validated.
    """
    class Meta:
        model = models.Login
        fields = '__all__'

    email = serializers.CharField(
        label="email",
        write_only=True
    )
    deviceId = serializers.CharField(
        label="deviceId",
        write_only=True
    )
    deviceType = serializers.CharField(
        label="deviceType",
        write_only=True
    )
    socialType = serializers.CharField(
        label="socialType",
        write_only=True
    )
    social_token = serializers.CharField(
        label="social_token",
        write_only=True
    )
    countryCode= serializers.CharField(
        label="countryCode",
        write_only=True
    )

    def validate(self, attrs):
        # Take username and password from request
        # username = attrs.get('username')
        # password = attrs.get('password')
        email = attrs.get('email')

        deviceId = attrs.get('deviceId')
        deviceType = attrs.get('deviceType')
        socialType = attrs.get('socialType')
        social_token = attrs.get('social_token')
        
        countryCode = attrs.get('countryCode')
        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d %H:%M:%S")

        user_id = models.UserDetail.objects.filter(email = email).values_list('id', flat= True)[0]

        device_check = models.Login.objects.filter(deviceId = deviceId, deviceType = deviceType, user = user_id).count()
        print(device_check, 'device_check ')
        if device_check == 0:

            device_count = models.Login.objects.filter(user = user_id).count()
            if device_count < 4:   
                print("Hello CHeril")     
                login_create = models.Login.objects.create(
                    countryCode = countryCode,
                    deviceId = deviceId,
                    deviceType = deviceType,
                    user_id = user_id,
                    last_used = current_time
                )
                login_create.save();
                user = authenticate(request=self.context.get('request'),
                                        username=email)
                if not user:
                    # If we don't have a regular user, raise a ValidationError
                    msg = 'Access denied: wrong username or password1.'
                    raise serializers.ValidationError(msg, code='authorization')
                attrs['user'] = user
                return attrs
            else:
                msg = 'Your Account is used in multiple Devices.'
                raise serializers.ValidationError(msg, code='authorization')
        else:
            if email:
                check_user = models.UserDetail.objects.filter(email = email, deviceId = deviceId, deviceType = deviceType,socialType= socialType,social_token= social_token).count()
                print(check_user, '123746574')

                if check_user == 1:
                    get_id = models.UserDetail.objects.filter(email = email, deviceId = deviceId, deviceType = deviceType,socialType= socialType).values_list('id', flat=True)[0]
                    get_login_id = models.Login.objects.filter(deviceId = deviceId, deviceType = deviceType,user_id = get_id).values_list('id', flat=True)[0]
                    
                    username = email
                    password = None
                    
                    login = models.Login.objects.get(id = get_login_id)
                    login.last_used = current_time
                    login.save()

                    user = authenticate(request=self.context.get('request'),
                                        email=email)
                    if not user:
                        # If we don't have a regular user, raise a ValidationError
                        msg = 'Access denied: wrong username11 or password.'
                        raise serializers.ValidationError(msg, code='authorization')
                else:
                    msg = 'Both "username12" and "password" are required.'
                    raise serializers.ValidationError(msg, code='authorization')
            else:
                msg = 'Both "username" and "password" are required.'
                raise serializers.ValidationError(msg, code='authorization')
    
            attrs['user'] = user
            return attrs



class WebLoginSerializer(serializers.Serializer):
    """
    This serializer defines two fields for authentication:
      * username
      * password.
    It will try to authenticate the user with when validated.
    """
    # class Meta:
    #     model = models.Login
    #     fields = '__all__'

    username = serializers.CharField(
        label="Username",
        write_only=True
    )
    password = serializers.CharField(
        label="Password",
        # This will be used when the DRF browsable API is enabled
        style={'input_type': 'password'},
        trim_whitespace=False,
        write_only=True
    )
    
    def validate(self, attrs):
        username = attrs.get('username')
        print(username, 'afsjaksfh,')
        password = attrs.get('password')
        
        if username.isdigit() == True:
            check_user = User.objects.filter(username = username).count()
            if check_user == 1:
                if username and password:
                    # Try to authenticate the user using Django auth framework.
                    user = authenticate(request=self.context.get('request'),
                                        username=username, password=password)
                    if not user:
                        attrs['wrong_data'] = 'user'
                        return attrs
                    else:
                        attrs['user'] = user
                        return attrs
                else:
                    msg = 'Both "username" and "password" are required.'
                    raise serializers.ValidationError(msg, code='authorization')

                attrs['user'] = user
                return attrs
            else:
                
                msg = 'Number is not registered. Please contact system admin!'
                raise serializers.ValidationError(msg, code='authorization')

        else:
            print('Code us ')
            get_username = User.objects.filter(email = username).values_list('username', flat=True)[0]
            # check_user = User.objects.filter(email = username).count()
            # if check_user == 1:
            if username and password:
                # Try to authenticate the user using Django auth framework.
                user = authenticate(request=self.context.get('request'),
                                    username=get_username, password=password)
                if not user:
                    # If we don't have a regular user, raise a ValidationError
                    # msg = 'Access denied: wrong username or password.'
                    
                    # print(True)
                    attrs['wrong_data'] = 'user'
                    return attrs
                else:
                    attrs['user'] = user
                    return attrs

                    # response_data = {
                    #     "statuscode":200,
                    #     "status":"Success",
                    #     'Message': 'Access denied: wrong username or password.',
                    # }
                    # raise serializers.ValidationError(response_data, code='authorization')
            else:
                msg = 'Both "username" and "password" are required.'
                raise serializers.ValidationError(msg, code='authorization')

            attrs['user'] = user
            return attrs
            # else:
            #     msg = 'Email is not registered. Please contact system admin!'
            #     raise serializers.ValidationError(msg, code='authorization')


class LoginDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Login
        fields = '__all__'



class UserDetailSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = models.UserDetail
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['subscription'] =  SubscriptionSerializer(read_only=True)
        return super(UserDetailSerializer, self).to_representation(instance)


class WatchHoursSerializer(serializers.ModelSerializer): 
    # movie_view = serializers.ReadOnlyField(source='movie.movieViews')
    # episode_view = serializers.ReadOnlyField(source='episode.episodeViews')
      
    class Meta:
        model = models.WatchHours
        fields = '__all__'


class ModuleSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.ModuleRights
        fields = '__all__'

class ComplaintSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.Complaint
        fields = '__all__'

    def to_representation(self, instance):
        self.fields['user'] =  UserDetailsSerializer(read_only=True)
        return super(ComplaintSerializer, self).to_representation(instance)
    


class DownloadHistorySerializer(serializers.ModelSerializer):   
    movie = serializers.ReadOnlyField(source='movie.movie_name')
    series = serializers.ReadOnlyField(source='series.series_name')
    episode = serializers.ReadOnlyField(source='episode.episode_title')
    profile = serializers.ReadOnlyField(source='profile.profileName')

    class Meta:
        model = models.downloadHistory
        fields = '__all__'

    # def to_representation(self, instance):
    #     self.fields['movie'] =  MovieSerializer(read_only=True)
    #     return super(DownloadHistorySerializer, self).to_representation(instance)


class userWatchedHistorySerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.userWatchedHistory
        fields = '__all__'



class SubscriptionStatusSerializer(serializers.ModelSerializer):
    plan_name = serializers.ReadOnlyField(source='subscribe_plan.plan_name')
    class Meta:
        model = models.Subscription_status
        fields = '__all__'

class AboutUsSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.AboutUs
        fields = '__all__'

class PrivacyPolicySerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.PrivacyPolicy
        fields = '__all__'


class TermsAndConditionSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.TermsAndCondition
        fields = '__all__'

class RefundPolicySerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.RefundPolicy
        fields = '__all__'



# class ChangePasswordSerializer(serializers.Serializer):
#     model = User

#     """
#     Serializer for password change endpoint.
#     """
#     old_password = serializers.CharField(required=True)
#     new_password = serializers.CharField(required=True)



class ChangePasswordSerializer(serializers.Serializer):
    """
    This serializer defines two fields for authentication:
      * username
      * password.
    It will try to authenticate the user with when validated.
    """
    class Meta:
        model = models.Login
        fields = '__all__'

    username = serializers.CharField(
        label="Username",
        write_only=True
    )
    old_password = serializers.CharField(
        label="Password",
        # This will be used when the DRF browsable API is enabled
        style={'input_type': 'password'},
        trim_whitespace=False,
        write_only=True
    )
    new_password = serializers.CharField(
        label="Password",
        # This will be used when the DRF browsable API is enabled
        style={'input_type': 'password'},
        trim_whitespace=False,
        write_only=True
    )
    

    def validate(self, attrs):
        # Take username and password from request
        username = attrs.get('username')
        old_password = attrs.get('old_password')
        new_password = attrs.get('new_password')

        if not username.isdigit():
            email = username
            get_username_count = User.objects.filter(email = email).count()
            print(type(get_username_count), 'get_username_count')
            if get_username_count == int(1):
                print(True, 'hlljhdf')
                get_username = User.objects.filter(email = email).values_list('username', flat=True)[0]
                username = get_username
            else:
                attrs['user_not_found'] = 'user'
                return attrs
        
        else:
            get_username_count = User.objects.filter(username = username).count()
            if get_username_count == 1:
                username = username
            else:
                # response_data = {
                #     "Message": "User Not Found.",
                # }
                # raise serializers.ValidationError(response_data, code='authorization')
                attrs['user_not_found'] = 'user'
                return attrs
        user = authenticate(request=self.context.get('request'),username=username, password=old_password)

        if not user:
            attrs['user_not'] = 'user'
            return attrs
        
        else:
            attrs['user'] = user
            return attrs


class AppSettingSerializer(serializers.ModelSerializer):   
    class Meta:
        model = models.appSetting
        fields = '__all__'

class rentalMovieSerializer(serializers.ModelSerializer):   
    # movie = serializers.ReadOnlyField(source='movie.movie_name')
    # series = serializers.ReadOnlyField(source='series.series_name')
    # episode = serializers.ReadOnlyField(source='episode.episode_title')
    user = serializers.ReadOnlyField(source='user.email')

    class Meta:
        model = models.rentalMovie
        fields = '__all__'

    # def to_representation(self, instance):
    #     self.fields['movie'] =  MovieSerializer(read_only=True)
    #     return super(DownloadHistorySerializer, self).to_representation(instance)



class UserNotificationSerializer(serializers.ModelSerializer):   
    customers_id = serializers.ReadOnlyField(source='customers.email')
    firstName = serializers.ReadOnlyField(source='customers.firstName')
    lastName = serializers.ReadOnlyField(source='customers.lastName')

    class Meta:
        model = models.UserNotification
        fields = '__all__'
