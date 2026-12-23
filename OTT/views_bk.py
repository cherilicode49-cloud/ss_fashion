
from OTT import models
import os, json
from django.http import JsonResponse
from django.contrib.auth.hashers import make_password
from django.db import connection
from django.contrib.auth.models import User, auth
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from rest_framework import generics
from .serializer import LoginSerializer,CastSerializer,UserDetailsSerializer,WebLoginSerializer,ModuleRightsSerializer,\
    UpcomingMovieSerializer,UserSerializer,LoginDetailsSerializer, ContinueWatchingSerializer,\
    UserForgotPasswordSerializer,SlideBannerSerializer,NotificationSerializer, UserRegisterSerializer,UserRightSerializer,\
    SocialIDUserRegisterSerializer ,SocialUserSerializer ,TransactionsSerializer,\
    forgotOTPSerializer ,ProfileSerializer, SubscriptionSerializer, CategorySerializer,GenreSerializer, MovieSerializer,SeriesSerializer, \
    EpisodeSerializer, WishlistSerializer, AvatarSerializer, otpVerificationSerializer, otpStatusSerializer,SubcategorySerializer, \
    LanguageSerializer, TransactionSerializer, WatchHoursSerializer, \
    ModuleSerializer, ComplaintSerializer, UserDetailSerializer, \
    DownloadHistorySerializer, SocialLoginSerializer, userWatchedHistorySerializer, SubscriptionStatusSerializer, AboutUsSerializer, PrivacyPolicySerializer, \
    TermsAndConditionSerializer, RefundPolicySerializer, ChangePasswordSerializer, AppSettingSerializer, rentalMovieSerializer,UserNotificationSerializer

from PIL import Image, ImageFont, ImageDraw 
from rest_framework.permissions import IsAuthenticated  
from . import serializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.renderers import JSONRenderer
from rest_framework_simplejwt.tokens import RefreshToken
from django.http import HttpResponse
import io
from rest_framework.parsers import JSONParser
import math, random 
from datetime import datetime, timedelta
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import permissions
from rest_framework import views
from django.core.mail import send_mail


# dictionary_message = {
#     'movie':{
#         "create":"",
#         "edit":"",


#     }
# }

class LoginView(views.APIView):
    # This view should be accessible also for unauthenticated users.
    permission_classes = (permissions.AllowAny,)

    @csrf_exempt
    def post(self, request, format=None):
        data=self.request.data
        print(data, 'dskjagasjkdg')
        try:
            username = data.get('username')
            if username.isdigit():
                check_user = User.objects.filter(username= username).count()
                if check_user == 1:
                    get_email = User.objects.filter(username= username).values_list('email', flat=True)[0]

                    user_id = models.UserDetail.objects.filter(email = get_email).values_list('id', flat = True)
                    for id in user_id:
                        id = id
                    
                    email = User.objects.filter(username = username).values_list('email', flat = True)
                    for mail in email:
                        mail = mail
                    serializer = LoginSerializer(data=self.request.data,context={ 'request': self.request })
                    serializer.is_valid(raise_exception=True)
                    user = serializer.validated_data['user']
                    response_data = {
                                # 'refresh': str(refresh),
                                # 'access': str(refresh.access_token),
                                "statuscode":200,
                                "status": "Success",
                                "message": "Login Successfully.",
                                "username": get_email,
                                "email": mail,
                                "id": id
                                # "Name": " "
                            }
                    print(response_data, 'True')
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)
                elif check_user == 0:
                    response_data = {
                                "statuscode":404,
                                "status": "Data Not Found.",
                                "message": "Mobile Number is not Register."
                            }
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)
            else:
                # get_email = User.objects.filter(username= username).values_list('email', flat=True)[0]
                # print('1235347374537')
                check_user = User.objects.filter(email= username).count()
                if check_user == 1:
                    user_id = models.UserDetail.objects.filter(email = username).values_list('id', flat = True)
                    for id in user_id:
                        id = id
                    
                    # email = User.objects.filter(username = username).values_list('email', flat = True)
                    # for mail in email:
                    mail = username
                    serializer = LoginSerializer(data=self.request.data,context={ 'request': self.request })
                    serializer.is_valid(raise_exception=True)
                    user = serializer.validated_data['user']
                    print(user, 'user sdfskdfh')

                    response_data = {
                                # 'refresh': str(refresh),
                                # 'access': str(refresh.access_token),
                                "statuscode":200,
                                "status": "Success",
                                "message": "Login Successfully.",
                                "username": username,
                                "email": mail,
                                "id": id
                                # "Name": " "
                            }
                    print(response_data, 'True1')                
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)

                elif check_user == 0:
                    response_data = {
                                "statuscode":404,
                                "status": "Data Not Found.",
                                "message": "Email is not Register."
                            }
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)
        except:
            pass
        
        try:
            max_device_reached = serializer.validated_data['max_device_reached']  
            response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":406,
                    "status": 0,
                    "message": "Max device reached, you must log out of any other device where you are presently logged in.",
                }
            print(response_data, 'True2')
            return Response(response_data, status=status.HTTP_202_ACCEPTED)
            
        except:
            pass

        try:
            wrong_password = serializer.validated_data['wrong_password']  
            response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":406,
                    "status": 0,
                    "message": "Enter Valid username or password.",
                }
            print(response_data, 'True3')
            
            return Response(response_data, status=status.HTTP_202_ACCEPTED)
            
        except:
            pass



# class SocialLoginView(views.APIView):
#     # This view should be accessible also for unauthenticated users.
#     permission_classes = (permissions.AllowAny,)

#     @csrf_exempt
#     def post(self, request, format=None):
#         data=self.request.data
        
#         email = data.get('email')
#         user_id = models.UserDetail.objects.filter(email = email).values_list('id', flat = True)[0]
#         # for id in user_id:
#         #     id = id
        
#         # email = User.objects.filter(email = email).values_list('email', flat = True)
#         # for mail in email:
#         #     mail = mail
#         serializer = SocialLoginSerializer(data=self.request.data,context={ 'request': self.request })
#         serializer.is_valid(raise_exception=True)
#         user = serializer.validated_data['user']
        
#         response_data = {
#                     # 'refresh': str(refresh),
#                     # 'access': str(refresh.access_token),
#                     "statuscode":200,
#                     "status": "Success",
#                     "message": "Login Successfully.",
#                     "username": email,
#                     "email": email,
#                     "id": user_id
#                     # "Name": " "
#                 }
#         return Response(response_data, status=status.HTTP_202_ACCEPTED)


class WebLoginView(views.APIView):
    # This view should be accessible also for unauthenticated users.
    permission_classes = (permissions.AllowAny,)

    @csrf_exempt
    def post(self, request, format=None):
        data=self.request.data
        
        username = data.get('username')
        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d, %H:%M:%S")
        print(current_time, 'current_time')
        # print(type(username), 'afasfsh')

        # if int(username):
        #     print(username.isdigit(), 'Digit work')

        if username.isdigit() == True:
            
            check_user = User.objects.filter(username = username).count()
            if check_user == 1:
                get_user = User.objects.filter(username = username).values_list('email', flat=True)[0]
                check_status = models.UserDetail.objects.filter(email = get_user).values_list('status', flat=True)[0]
                if check_status == 'Active':
                    user_id = models.UserDetail.objects.get(email = get_user)
                    
                    serializer_user = UserDetailsSerializer(user_id)
                    
                    email = User.objects.filter(username = username).values_list('email', flat = True)
                    for mail in email:
                        mail = mail
                    serializer = WebLoginSerializer(data=self.request.data,context={ 'request': self.request })
                    serializer.is_valid(raise_exception=True)
                    try:
                        user = serializer.validated_data['user']
                        
                        
                        final_dict = {}
                        user_righ = models.UserRight.objects.filter(user_id = user_id).values_list('module','create','edit','view','delete','export_excel','import_excel')
                        
                        for righ in user_righ:
                            get_module = models.ModuleRights.objects.filter(id = righ[0]).values_list('module_name', flat=True)[0]
                        
                            get_dict = {
                                get_module : {
                                    'create':righ[1],
                                    'edit':righ[2],
                                    'view':righ[3],
                                    'delete':righ[4],
                                    'export_excel':righ[5],
                                    'import_excel':righ[6]
                                }
                            }
                            final_dict.update(get_dict)
                        
                        list_right = [final_dict]
                        user_rights = models.UserRight.objects.filter(user_id = user_id)

                        serializer_userrights = UserRightSerializer(user_rights, many=True)


                        get_user_id = models.UserDetail.objects.filter(email = get_user).values_list('id', flat=True)[0]
                        check_history = models.WebLoginHistory.objects.filter(email = mail, user_id = get_user_id).count()

                        if check_history == 0:
                            history = models.WebLoginHistory.objects.create(
                                user_id = get_user_id,
                                email = mail,
                                login_time = current_time
                            )
                            history.save();
                            first_time = True
                        
                        if check_history == 1:
                            check_history_id = models.WebLoginHistory.objects.filter(email = mail, user_id = get_user_id).values_list('id',flat=True)[0]
                            history = models.WebLoginHistory.objects.get(id = check_history_id)
                            history.login_time = current_time
                            history.save()
                            first_time = False


                        response_data = {
                                # 'refresh': str(refresh),
                                # 'access': str(refresh.access_token),
                                "statuscode":200,
                                "status": "Success",
                                "Message": "Congratulation!! You have logged in successfully",
                                "username": username,
                                "email": mail,
                                "id": serializer_user.data,
                                "Rights":list_right,
                                "is_login_first_time":first_time,
                            }

                    except:
                        pass
                    
                    try:
                        wrong_data = serializer.validated_data['wrong_data']  
                        response_data = {
                                # 'refresh': str(refresh),
                                # 'access': str(refresh.access_token),
                                "statuscode":406,
                                "status": "Error",
                                "Message": "You have Entered Wrong Password.",
                            }
                    except:
                        pass

                    return Response(response_data, status=status.HTTP_202_ACCEPTED)
                else:
                    response_data = {
                        "statuscode":406,
                        "status":"Error",
                        'Message' : 'You cannot log into the system because your profile has been disabled; please contact the system administrator to have it activated.'
                    }
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)

            else:
                response_data = {
                    "statuscode":406,
                    "status":"Error",
                    'Message' : 'Mobile no is not registered with the system'
                }
                return Response(response_data, status=status.HTTP_202_ACCEPTED)


        else:
            print('sdgsdgksh')
            check_user = User.objects.filter(email = username).count()
            print(check_user)
            if check_user == 1:
                print('dvzdffjfz,bf')
                check_status = models.UserDetail.objects.filter(email = username).values_list('status', flat=True)[0]
                if check_status == 'Active':
                    user_id = models.UserDetail.objects.get(email = username)
                    serializer_user = UserDetailsSerializer(user_id)
                    
                    mail =  username
                    get_user_id = models.UserDetail.objects.filter(email = mail).values_list('id', flat=True)[0]
                        
                
                    serializer = WebLoginSerializer(data=self.request.data,context={ 'request': self.request })
                    serializer.is_valid(raise_exception=True)
                    try:
                        user = serializer.validated_data['user']
                    
                        
                        final_dict = {}
                        user_righ = models.UserRight.objects.filter(user_id = user_id).values_list('module','create','edit','view','delete','export_excel','import_excel')
                        
                        for righ in user_righ:
                            get_module = models.ModuleRights.objects.filter(id = righ[0]).values_list('module_name', flat=True)[0]
                        
                            get_dict = {
                                get_module : {
                                    'create':righ[1],
                                    'edit':righ[2],
                                    'view':righ[3],
                                    'delete':righ[4],
                                    'export_excel':righ[5],
                                    'import_excel':righ[6]
                                }
                            }
                            final_dict.update(get_dict)

                    
                        
                        list_right = [final_dict]
                        get_user_id = models.UserDetail.objects.filter(email = mail).values_list('id', flat=True)[0]
                        check_history = models.WebLoginHistory.objects.filter(email = mail, user_id = get_user_id).count()

                        if check_history == 0:
                            history = models.WebLoginHistory.objects.create(
                                user_id = get_user_id,
                                email = mail,
                                login_time = current_time
                            )
                            history.save();
                            first_time = True
                        
                        if check_history == 1:
                            check_history_id = models.WebLoginHistory.objects.filter(email = mail, user_id = get_user_id).values_list('id',flat=True)[0]
                            history = models.WebLoginHistory.objects.get(id = check_history_id)
                            history.login_time = current_time
                            history.save()
                            first_time = False

                        response_data = {
                                    # 'refresh': str(refresh),
                                    # 'access': str(refresh.access_token),
                                    "statuscode":200,
                                    "status": "Success",
                                    "Message": "Congratulation!! You have logged in successfully",
                                    "username": username,
                                    "email": mail,
                                    "id": serializer_user.data,
                                    "Rights":list_right,
                                    "is_login_first_time":first_time
                                }
                    except:
                        pass

                    try:
                        wrong_data = serializer.validated_data['wrong_data']  
                        response_data = {
                                # 'refresh': str(refresh),
                                # 'access': str(refresh.access_token),
                                "statuscode":406,
                                "status": "Error",
                                "Message": "You have Entered Wrong Password.",
                            }
                    except:
                        pass

                    return Response(response_data, status=status.HTTP_202_ACCEPTED)
                else:
                    response_data = {
                        "statuscode":406,
                        "status":"Error",
                        'Message' : 'You cannot log into the system because your profile has been disabled; please contact the system administrator to have it activated.'
                    }
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)

            else:
                response_data = {
                    "statuscode":406,
                    "status":"Error",
                    'Message' : 'Email id is not registered with the system.'
                }
                return Response(response_data, status=status.HTTP_202_ACCEPTED)



# class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
#     def validate(self, attrs):
#         data = super().validate(attrs)
#         refresh = self.get_token(self.user)
#         user_id = models.UserDetail.objects.filter(email = self.user.email).values_list('id', flat = True)
#         for id in user_id:
#             id = id    
#         # Add extra responses here
#         data["statuscode"]=200,
#         data["status"]="Success"
#         data['message'] = 'Login Successfully.'
#         data['username'] = self.user.username
#         data['email'] = self.user.email
#         data['id'] = id
#         data['Name'] = self.user.first_name + ' ' +self.user.last_name
#         # data['email'] = self.user.email
#         # data['groups'] = self.user.groups.values_list('name', flat=True)
#         return data


# class MyTokenObtainPairView(TokenObtainPairView):
#     serializer_class = MyTokenObtainPairSerializer

# # @api_view(['POST'])
# @csrf_exempt
# def logout_web(request):
#     try:
#         request.user.auth_token.delete()
#     except (AttributeError):
#         pass
#     auth.logout(request)
#     response_data = {
#                     "statuscode":200,
#                     "status":"Success",
#                     'message': 'You are Logout.'
#                 }

#     return Response(response_data, status=status.HTTP_200_OK)

    # return JsonResponse(response_data, status=200)

class RegisterAPIView(APIView):
    serializer_class = serializer.UserRegisterSerializer
    serializer_user = serializer.UserSerializer
    serializer_userRight = serializer.UserRightSerializer

    # @csrf_exempt
    def post(self, request, format=None):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        mobile = python_data.get('mobileNumber')
        email = python_data.get('email')
        countryCode = python_data.get('countryCode')
        location = python_data.get('location')
        first_name = python_data.get('firstName')
        last_name = python_data.get('lastName')
        deviceId = python_data.get('deviceId')
        deviceType = python_data.get('deviceType')
        
        # userType = python_data.get('userType')

        company_name = python_data.get('company_name')
        # company_logo = python_data.get('company_logo')
        commission_percentage = python_data.get('commission_percentage')
        create = python_data.get('create')
        edit = python_data.get('edit')
        view = python_data.get('view')
        delete = python_data.get('delete')
        export_excel = python_data.get('export_excel')

        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d %H:%M:%S")

        try:
            userType_name = models.Role.objects.filter(roleName = 'Customer').values_list('id', flat=False)
            # userType_name = models.Role.objects.filter(roleName = userType)
            
            for user_role in userType_name:
                user_role = user_role    
        except:
            pass

        serializer = self.serializer_class(data = request.data)
        serializer_user = self.serializer_user(data = request.data)
        


        mobile_verify = models.UserDetail.objects.filter(mobileNumber = mobile).count()
        email_verify = models.UserDetail.objects.filter(email = email).count()
        now = datetime.now()
        # now_plus_1 = now + timedelta(seconds = 45)
        now_plus_1 = now + timedelta(minutes = 2)
        if mobile_verify == 0 and email_verify == 0:
            if serializer.is_valid():
                digits = "0123456789"
                OTP = ""
                for i in range(6) :
                    OTP += digits[math.floor(random.random() * 10)]

                user = serializer.save()
                refresh = RefreshToken.for_user(user)
                user_detail = models.UserDetail.objects.create(
                    email=email, 
                    mobileNumber=str(countryCode) + ' ' + str(mobile), 
                    OTP=OTP,
                    otpVerificationTime = now_plus_1, 
                    countryCode = countryCode,
                    userLocation = location,
                    firstName = first_name,
                    lastName = last_name,
                    deviceId = deviceId,
                    deviceType = deviceType,
                    userType_id = user_role[0]
                )
                user_detail.save();
                user_id = models.UserDetail.objects.filter(email= email).values_list('id', flat = True)
                
                for userID in user_id:
                    userID = userID

                login = models.Login.objects.create(
                    user_id = userID,
                    deviceId = deviceId,
                    deviceType = deviceType,
                    countryCode = countryCode,
                    last_used = current_time
                )
                login.save()

                print(True, 'Cheril')

                htmlgen = ("<html><body><div><p>Hello " + email +","+"</p></div><div><p>Welcome to Tygon Series, and congratulations! We are happy to \
                            let you know that your registration with Tygon Series was successful, and you are now a legitimate member. We \
                            appreciate you choosing to become a member of our expanding family.</p></div><div><p>You can access a variety of films, short \
                            films, music videos, and other content with a premium subscription, all of which are intended to improve your experience. </p></div>\
                            <div><p>Use the login information you generated during registration or a social media login to access your account.</p><p>Our devoted \
                            support staff is available to help you if you run into any problems or have any inquiries. Contact us at</p><p>+91 9446753374 | \
                            tygonott@gmail.com</p></div><div><p>Thank you once again for joining us! We are thrilled to have you on board and look \
                            forward to providing you with the best experience possible.</p></div><br /><div><p>Best regards,</p><p>Tygon Series \
                            </p><img src='https://admin.tygonseries.com/static/media/top_corner_logo.ebff0fa09f629ec1da85.png' alt='tygon' height='40px' />\
                            </div></body></html>")
        
                send_mail('New Register to Tygon Series','OTP','setting.EMAIL_HOST_USER',[email], fail_silently=False, html_message=htmlgen)
                
                response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":200,
                    "status":"Success",
                    'message': 'You are successfully Register.',
                    "OTP" : OTP,
                    "User_ID" : userID
                }


                return Response(response_data , status=status.HTTP_201_CREATED)
            print(serializer.errors)
            return Response(serializer.errors, status= status.HTTP_400_BAD_REQUEST)
        else:
            res = {'Message' : 'This Mobile Number or Email is already Register.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def social_login(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    
    email = python_data.get('username')

    deviceId = python_data.get('deviceId')
    deviceType = python_data.get('deviceType')
    socialType = python_data.get('socialType')
    social_token = python_data.get('social_token')
    
    countryCode = python_data.get('countryCode')

    print('Cheril login code')
    now = datetime.now()
    current_time = now.strftime("%Y-%m-%d %H:%M:%S")

    serializer = SocialIDUserRegisterSerializer(data = python_data)
    serializer_user = SocialUserSerializer(data = python_data)
    email_verify = models.UserDetail.objects.filter(email = email).count()
    customer = models.Role.objects.filter(roleName = 'Customer').values_list('id', flat=True)[0]
    

    if email_verify == 0:
        if serializer.is_valid():
            serializer.save()

            if serializer_user.is_valid():
                firstName = python_data.get('firstName')
                if firstName == '':
                    firstName = None
                lastName = python_data.get('lastName')
                if lastName == '':
                    lastName = None
                social_token = python_data.get('social_token')
                deviceId = python_data.get('deviceId')
                socialType = python_data.get('socialType')
                deviceType = python_data.get('deviceType')
                user_detail = models.UserDetail.objects.create(
                    email=email, 
                    firstName=firstName, 
                    lastName=lastName, 
                    social_token=social_token,
                    deviceId=deviceId,
                    socialType=socialType,
                    deviceType=deviceType,
                    userType_id = customer        

                )
                user_detail.save();
                user_id = models.UserDetail.objects.filter(email= email).values_list('id', flat = True)[0]
                

                # if serializer.is_valid():
                #     print(True)
                #     serializer.save()

                login_create = models.Login.objects.create(
                    countryCode = countryCode,
                    deviceId = deviceId,
                    deviceType = deviceType,
                    user_id = user_id,
                    last_used = current_time
                )
                login_create.save();
                htmlgen = ("<html><body><div><p>Hello " + email +","+"</p></div><div><p>Welcome to Tygon Series, and congratulations! We are happy to \
                            let you know that your registration with Tygon Series was successful, and you are now a legitimate member. We \
                            appreciate you choosing to become a member of our expanding family.</p></div><div><p>You can access a variety of films, short \
                            films, music videos, and other content with a premium subscription, all of which are intended to improve your experience. </p></div>\
                            <div><p>Use the login information you generated during registration or a social media login to access your account.</p><p>Our devoted \
                            support staff is available to help you if you run into any problems or have any inquiries. Contact us at</p><p>+91 9446753374 | \
                            tygonott@gmail.com</p></div><div><p>Thank you once again for joining us! We are thrilled to have you on board and look \
                            forward to providing you with the best experience possible.</p></div><br /><div><p>Best regards,</p><p>Tygon Series \
                            </p><img src='https://admin.tygonseries.com/static/media/top_corner_logo.ebff0fa09f629ec1da85.png' alt='tygon' height='40px' />\
                            </div></body></html>")
        
                send_mail('New Register to Tygon Series','OTP','setting.EMAIL_HOST_USER',[email], fail_silently=False, html_message=htmlgen)
                print(True, 'Email')
                res = {
                    "statuscode":200,
                    "status": "Success",
                    "message": "Login Successfully.",
                    "username": email,
                    "email": email,
                    "id": user_id
                }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            

            res = {'Message' : 'Invalid data.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

    else:

        user_id = models.UserDetail.objects.filter(email = email).values_list('id', flat= True)[0]    
        check_user = models.UserDetail.objects.filter(email = email,socialType= socialType,social_token= social_token).count()

        device_check = models.Login.objects.filter(deviceId = deviceId, deviceType = deviceType, user = user_id).count()
        if check_user == 1 and device_check == 0:
            device_count = models.Login.objects.filter(user = user_id).count()
            if device_count < 5:        
                login_create = models.Login.objects.create(
                    countryCode = countryCode,
                    deviceId = deviceId,
                    deviceType = deviceType,
                    user_id = user_id,
                    last_used = current_time
                )
                login_create.save();
                res = {
                    "statuscode":200,
                    "status": "Success",
                    "message": "Login Successfully.",
                    "username": email,
                    "email": email,
                    "id": user_id
                }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            
            
            else:
                res = {
                        "statuscode":406,
                        "status":"Error",
                        'Message' : 'You have reached max. device limit, Please logout from any device to continue.'
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
        else:
            
            check_user = models.UserDetail.objects.filter(email = email,socialType= socialType,social_token= social_token).count()
            check_user_login = models.Login.objects.filter(user = user_id, deviceId = deviceId, deviceType = deviceType).count()


            if check_user == 1 and check_user_login == 1:
                res = {
                    "statuscode":200,
                    "status": "Success",
                    "message": "Login Successfully.",
                    "username": email,
                    "email": email,
                    "id": user_id
                }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
        
            else:
                res = {
                        "statuscode":406,
                        "status":"Error",
                        'Message' : 'Data is Invalid.'
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
        


    # else:
    #     res = {'Message' : 'This Username, Email is already Register.'}
    #     json_data = JSONRenderer().render(res)
    #     return HttpResponse(json_data, content_type= 'application/json')


### Parameters
# {
#     "username":"test1@gmail.com",
#     "email":"test1@gmail.com", 
#     "firstName":"test", 
#     "lastName":"lastName", 
#     "socialId":"jhghj^$&yffrf",
#     "deviceId":"android@1122344",
#     "socialType":"Google ID",
#     "deviceType":"Phone"  
# }


@csrf_exempt
def resend_otp(request) :
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    mobile = python_data.get('mobileNumber')
    email = python_data.get('email')
    mobile_verify = models.UserDetail.objects.filter(mobileNumber = mobile).count()
    now = datetime.now()
    # now_plus_1 = now + timedelta(seconds = 45)
    now_plus_1 = now + timedelta(minutes = 5)
    otpVerification = 'no'
    if mobile_verify == 1:
        
        digits = "0123456789"
        OTP = ""
        for i in range(6) :
            OTP += digits[math.floor(random.random() * 10)]

        update_otp = models.UserDetail.objects.get(email = email)
        serializer = forgotOTPSerializer(update_otp, data= python_data)
        if serializer.is_valid():
            user = models.UserDetail.objects.get(email = email)
            user.OTP = OTP
            user.otpVerification = otpVerification
            user.otpVerificationTime = now_plus_1
            user.save()
            

            res = {
                'statuscode' : 200,
                "status":"Success",
                'OTP':OTP
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

### Parameters
# {
#      "email": "test@gmail112.com", 
#      "mobileNumber": 123412123
# }        



@csrf_exempt
def otp_verification(request) :
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    email = python_data.get('email', None)
    number = python_data.get('mobileNumber', None)
    otp = python_data.get('OTP', None)
    
    get_otp = models.UserDetail.objects.filter(email = email, mobileNumber = number).values('OTP')
    for ot in get_otp:
        for final_otp in ot.values():
            final_otp=final_otp

    now = datetime.now()
    current_time = now.strftime("%m/%d/%Y, %H:%M:%S")
    
    get_OTPtime = models.UserDetail.objects.filter(email = email, mobileNumber = number).values('otpVerificationTime')
    if get_OTPtime:
        list_of_record = []
        for record in get_OTPtime:
            record_dict = {}
            if record:
                for key, val in record.items():
                    if key == 'otpVerificationTime' and type(val) != str:
                        record_dict[key] = val.strftime("%m/%d/%Y, %H:%M:%S")
                    else:
                        record_dict[key] = val
                list_of_record.append(record_dict)
        
        for ot in list_of_record:
            for final_time in ot.values():
                final_time=final_time

        if current_time < final_time:
            if int(final_otp) == int(otp):
                user_detail = models.UserDetail.objects.get(email=email)
                serializer = otpStatusSerializer(user_detail, data={'otpVerification': 'yes'})
                if serializer.is_valid():
                    serializer.save()
                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'OTP Verify Successfully.'
                        }
                        
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
                res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')

            res = {'Message' : 'OTP is not matched.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        res = {'Message' : 'OTP timeout.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        res = {'Message' : 'Data Not Found.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
#### Parameter

# {
#     "email": "test@gmail11.com", 
#     "mobileNumber": 123412,
#     "OTP": 221329
# }
 



@csrf_exempt
def forgot_password_send_otp(request) :
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    username = str(python_data.get('username', None))
    digits = "0123456789"
    OTP = ""
    for i in range(6) :
        OTP += digits[math.floor(random.random() * 10)]

    print(OTP)
    
    try:
        if username.isdigit():
            print(True)
            get_email = User.objects.filter(username = username).values_list('email', flat=True)[0]
            user = models.UserDetail.objects.get(email = get_email)
            serializer = UserForgotPasswordSerializer(user, data= {"OTP":OTP})
            if serializer.is_valid():
                serializer.save()
                htmlgen = "Hey there,\
                            You requested a new password for your account.\
                            Here's OTP: " + OTP + "\
                            If you didn’t make this request, then you can ignore this email 🙂"
        
                send_mail('Your OTP for forgot password is: ',OTP,'setting.EMAIL_HOST_USER',[get_email], fail_silently=False, html_message=htmlgen)
                print(True)
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'OTP send Successfully',
                    'OTP':OTP
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            
            res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            user = models.UserDetail.objects.get(email = username)
            serializer = UserForgotPasswordSerializer(user, data= {"OTP":OTP})
            if serializer.is_valid():
                serializer.save()
                htmlgen = "Hey there,\
                            You requested a new password for your account.\
                            Here's OTP: " + OTP + "\
                            If you didn’t make this request, then you can ignore this email 🙂"
        
                send_mail('Your OTP for forgot password is:' + OTP ,OTP,'setting.EMAIL_HOST_USER',[user], fail_silently=False, html_message=htmlgen)
                print(True)
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'OTP send Successfully.',
                    'OTP':OTP
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            
            res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

    except models.UserDetail.DoesNotExist:
        msg = {'Message': 'Enter Valid User.'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def forgot_password_verify_otp(request) :
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    username = str(python_data.get('username', None))
    OTP = python_data.get('OTP', None)
    if username.isdigit():
        get_email = User.objects.filter(username = username).values_list('email', flat=True)[0]
        verify_username_OTP = models.UserDetail.objects.filter(email= get_email, OTP = OTP).count()
    
        if verify_username_OTP == 1:
            res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message':"OTP Verify Successfully."
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   
        else:
            res = {
                    "status":"Failed",
                    'Message':"Username or OTP is wrong."
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   
    else:
        verify_username_OTP = models.UserDetail.objects.filter(email= username, OTP = OTP).count()
    
        if verify_username_OTP == 1:
            res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message':"OTP Verify Successfully."
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   
        else:
            res = {
                    "status":"Failed",
                    'Message':"Username or OTP is wrong."
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   



@csrf_exempt
def update_password(request) :
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    password = python_data.get('password')
    username = python_data.get('username')
    email_verify = models.User.objects.filter(username = username).count()

    if email_verify == 1:
        
        update_password = models.User.objects.get(username = username)
        serializer = UserRegisterSerializer(update_password, data= python_data)
        if serializer.is_valid():
            serializer.save()

            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message':"Password Update Successfully."
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   
        else:
            res = {
                    'Message':"Password Not"
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
    
        return HttpResponse(serializer.errors, content_type= 'application/json')
    else:
        res = {
                "status":"Failed",
                'Message':"User not Found."
                }
                
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')   
### parameter
# {
#     "username":"test@gmail112.com",
#     "email": "test@gmail112.com", 
#     "password":"Cheril@123",
#     "password2" : "Cheril@123"
# }




@csrf_exempt
def add_user_details(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    email = python_data.get('email', None)

    try:
        if models.UserDetail.objects.filter(email = email, otpVerification='yes'):
            user = models.UserDetail.objects.get(email = email)
            serializer = UserDetailsSerializer(user, data= python_data)
            if serializer.is_valid():
                serializer.save()
                res = {
                    'Message' : 'User Details Updated Successfully',
                    "statuscode":200,
                    "status":"Success",
                    'data':serializer.data
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            
            res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {'Message' : 'Please, Verify OTP First.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

    except models.UserDetail.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')

### Profile CRUD
@csrf_exempt
def profile_create(request):
    # user = request.POST['user']
    # profileName = request.POST['profileName']
    # avatar = request.POST['avatar']
    # profileType = request.POST['profileType']
    # interest = request.POST['interest']
    # python_data = {'user':user, 'profileName':profileName, 'avatar':avatar, 'profileType':profileType, 'interest':interest}
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    serializer = ProfileSerializer(data= python_data)
    if serializer.is_valid():
        serializer.save()
        res = {
            'Message' : 'Profile is created Successfully', 
            'statuscode' : 200, 
            'status' : "Success", 
            'data':serializer.data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
    res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def profile_update(request):
    # id = request.POST['id']
    # user = request.POST['user']
    # profileName = request.POST['profileName']
    # avatar = request.POST['avatar']
    # profileType = request.POST['profileType']
    # interest = request.POST['interest']
    # python_data = {'user':user, 'profileName':profileName, 'avatar':avatar, 'profileType':profileType, 'interest':interest}
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    serializer = ProfileSerializer(data= python_data)
    id = python_data.get('id', None)
    try:
        profile = models.Profile.objects.get(id = id)
        serializer = ProfileSerializer(profile, data= python_data)
        if serializer.is_valid():
            serializer.save()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Profile Updated Successfully',
                'data':serializer.data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    
    except models.Profile.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def profile_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        try:    
            cast = models.Profile.objects.get(id = id)
            serializer = ProfileSerializer(cast)
            # json_data = JSONRenderer().render(serializer.data)
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Profile.DoesNotExist:
            msg = {'Message': 'Profile Details not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def profile_delete(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    id = python_data.get('id', None)
    
    if id is not None:
        try:
            profile = models.Profile.objects.get(id = id)
            profile.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Profile Deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Profile.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


### subscription
@csrf_exempt
def subscription_create(request):
    if request.method == 'POST':
        plan_name = request.POST.get('plan_name',None)
        duration = request.POST.get('duration',None)
        price = request.POST.get('price',None)
        restricrt_no_of_device = request.POST.get('restricrt_no_of_device',None)
        description = request.POST.get('description',None)
        profile_limit = request.POST.get('profile_limit',None)
        python_data = {'plan_name':plan_name, 'duration':duration, 'price':price, 'restricrt_no_of_device':restricrt_no_of_device, 'description':description, \
                        'status':'Active', 'profile_limit':profile_limit}

        if duration == 'Yearly':
            no_of_days = 365
            python_data.update({'no_of_days':no_of_days})
        elif duration == 'Monthly':
            no_of_days = 30
            python_data.update({'no_of_days':no_of_days})
        elif duration == 'Semi Quaterly':
            no_of_days = 90
            python_data.update({'no_of_days':no_of_days})
        elif duration == 'Quaterly':
            no_of_days = 180
            python_data.update({'no_of_days':no_of_days})
        


        serializer = SubscriptionSerializer(data= python_data)
        if serializer.is_valid():
            serializer.save()
            res = {
                'Message' : 'Subscription is created Successfully', 
                'statuscode' : 200, 
                'status' : "Success", 
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def subscription_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    
    try:
        subscription = models.Subscription.objects.get(id = id)
        serializer = SubscriptionSerializer(subscription, data= python_data)
        if serializer.is_valid():
            serializer.save()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Subscription Updated Successfully',
                'data':serializer.data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    
    except models.Subscription.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_subscription_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        user = python_data.get('user')
        now = datetime.now()
        current_date = now.strftime('%Y-%m-%d') 
        current_date_data = datetime.strptime(current_date, '%Y-%m-%d').date()
        
        get_subscription_count = models.Subscription_status.objects.filter(user_id = user, subscription_type='SVOD').count()
        if get_subscription_count != 0:
            get_subscription = models.Subscription_status.objects.filter(user_id = user, subscription_type='SVOD').order_by('-id')[0]
            expiry_date = models.Subscription_status.objects.filter(id = get_subscription.id).values_list('expiry_date', flat=True)[0]
            subscribe_plan = models.Subscription_status.objects.filter(id = get_subscription.id).values_list('subscribe_plan', flat=True)[0]
            
            
            subscription = models.Subscription.objects.all()
            list_data = []
            for subs in subscription:
                print(subs.id, subscribe_plan)
                if subs.id == subscribe_plan:
                    if current_date_data > expiry_date:
                        current_plan = False
                    elif current_date_data < expiry_date:
                        current_plan = True
                else:
                    current_plan = False
                
                serializer = SubscriptionSerializer(subs)
                data = serializer.data
                data.update({'current_plan':current_plan})
                list_data.append(data)
        else:
            subscription = models.Subscription.objects.all()
            list_data = []
            for subs in subscription:
                current_plan = False
                
                serializer = SubscriptionSerializer(subs)
                data = serializer.data
                data.update({'current_plan':current_plan})
                list_data.append(data)

        # subscription = models.Subscription.objects.all()
        # serializer = SubscriptionSerializer(subscription, many=True)
        # data = []
        # if serializer.data:
        #     data = serializer.data
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':list_data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_subscription_details_admin(request):
    if (request.method == "POST"):
        
        subscription = models.Subscription.objects.all()
        serializer = SubscriptionSerializer(subscription, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        return Response(res)

@csrf_exempt
def subscription_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        try:    
            subscription = models.Subscription.objects.get(id = id)
            serializer = SubscriptionSerializer(subscription)
            # json_data = JSONRenderer().render(serializer.data)
            data = []
            if serializer.data:
                data = serializer.data

            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Subscription.DoesNotExist:
            msg = {'Message': 'Profile Details not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def subscription_delete(request):
    id = request.POST['id']
    if id is not None:
        try:
            cast = models.Subscription.objects.get(id = id)
            cast.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Subscription is Deleted Successfully.',
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Subscription.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


#### Cast CRUD
@csrf_exempt
def cast_create(request):
    if request.method == 'POST':
        cast_name = request.POST['cast_name']
        cast_type = request.POST['cast_type']
        cast_image = request.FILES.get('cast_image', None)
        check_cast = models.Cast.objects.filter(cast_name__iexact = cast_name).count()
        if check_cast == 0:
            python_data = {'cast_name':cast_name, 'cast_type':cast_type, 'cast_image':cast_image}
            serializer = CastSerializer(data= python_data)
            if serializer.is_valid():
                serializer.save()
                res = {
                    'Message' : 'Cast is created Successfully', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    'data':serializer.data
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
            res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        res = {'Message' : 'Cast With this name already Exist.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def cast_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        try:    
            cast = models.Cast.objects.get(id = id)
            serializer = CastSerializer(cast)
            # json_data = JSONRenderer().render(serializer.data)
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Cast.DoesNotExist:
            msg = {'Message': 'Cast not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def cast_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    
    try:
        cast = models.Cast.objects.get(id = id)
        # serializer = CastSerializer(cast, data= python_data)
        # if serializer.is_valid():
            # serializer.save()
        cast.id = python_data.get('id', cast.id)
        cast.cast_name = python_data.get('cast_name', cast.cast_name)
        if type(python_data.get('cast_image', cast.cast_image)) != str: 
            cast.cast_image = python_data.get('cast_image', cast.cast_image)
        cast.cast_type = python_data.get('cast_type', cast.cast_type)
        cast.save()    
        res = {
            'statuscode' : 200,
            "status":"Success",
            'Message' : 'Cast is Updated Successfully',
            # 'data':python_data
            }
            
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
        
        # res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        # json_data = JSONRenderer().render(res)
        # return HttpResponse(json_data, content_type= 'application/json')
    
    except models.Cast.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def cast_delete(request):
    id = request.POST['id']
    if id is not None:
        try:
            cast = models.Cast.objects.get(id = id)
            cast.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Cast is Deleted.',
                'data':serializer.data
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Cast.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_cast_list(request):
    if (request.method == "POST"):
        # subscription = models.Cast.objects.all().values()
        cast = models.Cast.objects.only("cast_name").order_by('-id')
        # print(cast)
        
        serializer = CastSerializer(cast, many=True)
        data = []
        if serializer.data:
            data = serializer.data

        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        return Response(res)



### CRUD Category
@csrf_exempt
def category_create(request):
    if request.method == 'POST':
        category_name = request.POST['category_name']
        display_type = request.POST.get('display_type', None)
        sequence = request.POST['sequence']
        
        category_image = request.FILES.get('category_image', None)
        
        check_category_count = models.Category.objects.all().count()
        get_set_sequence = check_category_count + 1

        if sequence != get_set_sequence:
            check_set_seq = models.Category.objects.filter(sequence = sequence).count()
            if check_set_seq == 1:
                check_set_sequence_id = models.Category.objects.filter(sequence = sequence).values_list('id', flat=True)[0]
                category = models.Category.objects.get(id =check_set_sequence_id)
                category.sequence = get_set_sequence
                category.save()
                
        check_category = models.Category.objects.filter(category_name__iexact = category_name).count()
        if check_category == 0:
            python_data = {'category_name':category_name, 'display_type':display_type, 'sequence':sequence, 'category_image':category_image }
            serializer = CategorySerializer(data= python_data)
            if serializer.is_valid():
                serializer.save()
                # print('Done', True)
                res = {
                    'Message' : 'Category is created Successfully', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    # 'data':serializer.data
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
            res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {'Message' : 'Category with this name is Already Exist.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def category_update(request):
    id = request.POST['id']
    python_data={}
    # image 
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    category_name = python_data.get('category_name')
    sequence = python_data.get('sequence')

    check_sequence = models.Category.objects.filter(id = id).values_list('sequence', flat=True)[0]
    try:
        already_sequence = models.Category.objects.filter(sequence = sequence).values_list('id', flat=True)[0]
    except:
        pass
    category_check = models.Category.objects.filter(id = id, category_name=category_name).count()
    if category_check == 1:
        category = models.Category.objects.get(id = id)
        category.id = python_data.get('id', category.id)
        category.category_name = python_data.get('category_name', category.category_name)
        category.display_type = python_data.get('display_type', category.display_type)
        category.sequence = python_data.get('sequence', category.sequence)
        if type(python_data.get('category_image', category.category_image)) != str: 
            category.category_image = python_data.get('category_image')
        category.save()
        try:
            after_check_sequence = models.Category.objects.filter(id = id).values_list('sequence', flat=True)[0]
            if after_check_sequence != check_sequence:
                category = models.Category.objects.get(id = already_sequence)
                category.sequence = check_sequence
                category.save()
        except:
            pass
    
        res = {
            'statuscode' : 200,
            "status":"Success",
            'Message' : 'Category is Updated Successfully',
            # 'data':python_data
            }
            
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        category_check_name = models.Category.objects.filter(category_name=category_name).count()
        if category_check_name == 0:
            category = models.Category.objects.get(id = id)
            category.id = python_data.get('id', category.id)
            category.category_name = python_data.get('category_name', category.category_name)
            category.display_type = python_data.get('display_type', category.display_type)
            category.sequence = python_data.get('sequence', category.sequence)
            if type(python_data.get('category_image', category.category_image)) != str: 
                category.category_image = python_data.get('category_image', category.category_image)
            category.save()
            
            try:
                after_check_sequence = models.Category.objects.filter(id = id).values_list('sequence', flat=True)[0]
                if after_check_sequence != check_sequence:
                    category = models.Category.objects.get(id = already_sequence)
                    category.sequence = check_sequence
                    category.save()
            except:
                pass
            
            
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Category is Updated Successfully',
                # 'data':python_data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"Error",
                'Message' : 'Category Alreaty Exist!'
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def category_delete(request):
    id = request.POST['id']
    if id is not None:
        try:
            category = models.Category.objects.get(id = id)
            category.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Category is Deleted Successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Category.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_category_list(request):
    if (request.method == "POST"):
        
        category = models.Category.objects.all().order_by('-id')
        serializer = CategorySerializer(category, many=True)
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        return Response(res)



#### CRUD Genre
@csrf_exempt
def genre_create(request):
    if request.method == 'POST':
        genre_title = request.POST['genre_title']
        genre_image = request.FILES.get('genre_image',None)
        check_genre = models.Genre.objects.filter(genre_title__iexact = genre_title).count()
        if check_genre == 0:
            python_data = {'genre_title':genre_title, 'genre_image':genre_image}
            serializer = GenreSerializer(data= python_data)
            if serializer.is_valid():
                serializer.save()
                res = {
                    'Message' : 'Genre is created Successfully', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    'data':serializer.data
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
            res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {'Message' : 'Genre with this name already Exist.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def genre_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    genre_title = python_data.get('genre_title')
    try:
        genre_check = models.Genre.objects.filter(id = id, genre_title= genre_title).count()
        if genre_check == 1:

            genre = models.Genre.objects.get(id = id)
            genre.id = python_data.get('id', genre.id)
            genre.genre_title = python_data.get('genre_title', genre.genre_title)
            if type(python_data.get('genre_image', genre.genre_image)) != str:
                genre.genre_image = python_data.get('genre_image', genre.genre_image)
            genre.save()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Genre is Updated Successfully',
                # 'data':python_data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            genre_check_name = models.Genre.objects.filter(genre_title= genre_title).count()
            if genre_check_name == 0:

                genre = models.Genre.objects.get(id = id)
                genre.id = python_data.get('id', genre.id)
                genre.genre_title = python_data.get('genre_title', genre.genre_title)
                if type(python_data.get('genre_image', genre.genre_image)) != str:
                    genre.genre_image = python_data.get('genre_image', genre.genre_image)
                genre.save()
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Genre is Updated Successfully',
                    # 'data':python_data
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            else:
                res = {
                    'statuscode' : 406,
                    "status":"Error",
                    'Message' : 'Genre Name already Exist!',
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')        
        
    except models.Genre.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def genre_delete(request):
    id = request.POST['id']
    if id is not None:
        try:
            cast = models.Genre.objects.get(id = id)
            cast.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Genre is Deleted Successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Genre.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')

@api_view(['POST'])
def all_genre_list(request):
    if (request.method == "POST"):
        
        genre = models.Genre.objects.all().order_by('-id')
        serializer = GenreSerializer(genre, many=True)
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        return Response(res)



### CRUD Movie
@csrf_exempt
def movie_create(request):
    if request.method == 'POST':
        movie_name = request.POST['movie_name']
        movie_count = models.Movie.objects.filter(movie_name__exact = movie_name).count()
        created_by = request.POST.get('created_by', None)
        if movie_count == 0:
            print(request.POST, 'POST')
            movie_ownership = request.POST['movie_ownership']
            movie_category = request.POST['movie_category']
            movie_subcategory = request.POST['movie_subcategory']
            movie_access = request.POST.get('movie_access', None)
            # movie_name = request.POST['movie_name']
            movie_language = request.POST['movie_language']
            genre = type(eval(request.POST['movie_genre']))
            if genre == int:
                movie_genre = [eval(request.POST['movie_genre'])]
            else:
                movie_genre = eval(request.POST['movie_genre'])
            cast = type(eval(request.POST['movie_cast']))
            if cast == int:
                movie_cast = [eval(request.POST['movie_cast'])]
            else:
                movie_cast = eval(request.POST['movie_cast'])

            publish_type = request.POST.get('publish_type', None)
            now = datetime.now()
            current_date = now.strftime('%Y-%m-%d')    
            current_time = now.strftime('%H:%M:%S')    
            
            if publish_type.lower() == 'now':
                release_date = current_date
                publish_time = current_time
            else:
                release_date = request.POST.get('release_date', None)
                publish_time = request.POST.get('publish_time', None)

            rental_price = request.POST.get('rental_price', float(0.0))
            print(rental_price, 'Rental')
            tax = request.POST.get('tax', None)
            streaming_fees = request.POST.get('streaming_fees', None)
            amount_received = request.POST.get('amount_received', None)
            available_for_days = request.POST.get('available_for_days', None)
            movie_description = request.POST.get('movie_description', None)

            movieLink_360p = request.POST.get('movieLink_360p', None)
            if movieLink_360p == '':
                movieLink_360p = None

            movieLink_480p = request.POST.get('movieLink_480p', None)
            if movieLink_480p == '':
                movieLink_480p = None
            
            movieLink_720p = request.POST.get('movieLink_720p', None)
            if movieLink_720p == '':
                movieLink_720p = None
            
            movieLink_1080p = request.POST.get('movieLink_1080p', None)
            if movieLink_1080p == '':
                movieLink_1080p = None
            
            movieMp4_URL = request.POST.get('movieMp4_URL', None)
            movie_duration = request.POST.get('movie_duration', None)
            movie_trailer = request.POST.get('movie_trailer', None)
            movie_thumbnail = request.FILES.get('movie_thumbnail',None)
            movie_poster = request.FILES.get('movie_poster', None)
            
            subtitles = request.POST.get('subtitles', None)
            subtitle_file = request.FILES.get('subtitle_file',None)
            movie_is_for18Plus = request.POST.get('movie_is_for18Plus', None)
            allow_download = request.POST.get('allow_download', None)
            price_per_ticket = request.POST.get('price_per_ticket', None)
            admin_remarks = None   
            
            if movie_ownership == 'Admin':
                if publish_type == 'Now':
                    status='Active'
                else: 
                    status='Inactive'

            set_position = request.POST.get('set_position', None)

            get_position = models.Movie.objects.all().count()
            get_set_position = get_position + 1

            if set_position != get_set_position:
                check_set_seq = models.Movie.objects.filter(set_position = set_position).count()
                if check_set_seq == 1:
                    check_set_sequence_id = models.Movie.objects.filter(set_position = set_position).values_list('id', flat=True)[0]
                    change_set_sequence = models.Movie.objects.get(id =check_set_sequence_id)
                    change_set_sequence.set_position = get_set_position
                    change_set_sequence.save()


            
            python_data = {'movie_ownership':movie_ownership,'movie_category':movie_category,'movie_subcategory':movie_subcategory,\
                'movie_access':movie_access,'movie_name':movie_name,'movie_language':movie_language,'movie_genre':movie_genre,\
                'movie_cast':movie_cast,'publish_type':publish_type,'publish_time':publish_time,'release_date':release_date,\
                'rental_price':rental_price, 'tax':tax, 'streaming_fees':streaming_fees,'amount_received':amount_received, \
                'available_for_days':available_for_days,'movie_description':movie_description,'movieLink_360p':movieLink_360p,\
                'movieLink_480p':movieLink_480p,'movieLink_720p':movieLink_720p,'movieLink_1080p':movieLink_1080p,'movieMp4_URL':movieMp4_URL,\
                'movie_duration':movie_duration,'movie_trailer':movie_trailer,'set_position':set_position,'movie_thumbnail':movie_thumbnail,\
                'movie_poster':movie_poster,'movie_is_for18Plus':movie_is_for18Plus,\
                'price_per_ticket':price_per_ticket,'status':status,'created_by':created_by}
            
            serializer = MovieSerializer(data= python_data)
            # movie_name=python_data.get('movie_name')
            if serializer.is_valid():
                movie = models.Movie.objects.create(
                    movie_ownership = movie_ownership,
                    movie_category_id=movie_category, 
                    movie_subcategory_id=movie_subcategory, 
                    movie_access=movie_access, 
                    movie_name=movie_name, 
                    movie_language_id=movie_language, 
                    publish_type=publish_type, 
                    publish_time=publish_time, 
                    release_date=release_date, 
                    rental_price= float(rental_price),
                    tax = tax, 
                    streaming_fees = streaming_fees,
                    amount_received = amount_received,
                    available_for_days = available_for_days,
                    movie_description=movie_description, 

                    movieLink_360p=movieLink_360p, 
                    movieLink_480p=movieLink_480p, 
                    movieLink_720p=movieLink_720p, 
                    movieLink_1080p=movieLink_1080p, 
                    movieMp4_URL = movieMp4_URL,
                    movie_duration=movie_duration, 
                    movie_trailer=movie_trailer, 
                    set_position = set_position,
                    movie_thumbnail=movie_thumbnail, 
                    movie_poster=movie_poster, 

                    movie_is_for18Plus=movie_is_for18Plus, 
                    price_per_ticket=price_per_ticket, 

                    status = status,
                    movieViews=0, 
                    movieLikes=0, 
                    movieDislikes=0, 
                    category_type='Movie',
                    created_by_id=created_by
                )
            
                movie.save();
                movie.movie_genre.set(movie_genre)
                movie.movie_cast.set(movie_cast)
                movie_id = models.Movie.objects.filter(movie_name= movie_name).values_list('id', flat = True)
                
                for id in movie_id:
                    id = id
                
                watch_hours = models.WatchHours.objects.create(
                    movie_id = id,
                    name = movie_name,
                    image = movie_thumbnail, 
                    category_type = 'Movie',
                    watch_hours = '00h 00m 00s',
                    no_of_download = 0,
                    plan_detail = movie_access
                )
                watch_hours.save()
                

                res = {
                    'Message' : 'Movie added successfully.', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    'data':serializer.data
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
            print(serializer.errors)
            res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                "statuscode":406,
                "status":"Error",
                'Message' : 'This Movie is already exist!',
                
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def movie_update(request):
    
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    print(python_data)

    views = models.Movie.objects.filter(id = id).values('movieViews')
    for view in views:
        for view_count in view.values():
            view_count = view_count
    get_view_count = python_data.get('movieViews', 0)
    add_view_count = int(get_view_count) + int(view_count)

    # movie = models.Movie.objects.get(id = id)
    likes = models.Movie.objects.filter(id = id).values_list('movieLikes',flat = True)
    # print(likes, '123')
    for like_count in likes:
        like_count = like_count
    
    get_likes = python_data.get('movieLikes', 0)
    add_likes = int(get_likes) + int(like_count)

    # movie = models.Movie.objects.get(id = id)
    dislikes = models.Movie.objects.filter(id = id).values('movieDislikes')
    for dislike_count in dislikes:
        for dislike in dislike_count.values():
            dislike = dislike
    get_dislikes = python_data.get('movieDislikes', 0)
    add_dislikes = int(get_dislikes) + int(dislike)

    set_position = python_data.get('set_position')
    print(set_position, 'set_position')
    get_position = models.Movie.objects.filter(id = id).values_list('set_position', flat = True)[0]
    try:
        already_set_position = models.Movie.objects.filter(set_position = set_position).values_list('id', flat = True)[0]
        print(already_set_position, 'already_set_position')
    except:
        pass
    movie_name = python_data.get('movie_name')
    
    movie_count = models.Movie.objects.filter(movie_name__exact = movie_name, id = id).count()
    if movie_count == 1:

        try:
            movie = models.Movie.objects.get(id = id)
            
            movie.id = python_data.get('id', movie.id)
            movie.movie_ownership = python_data.get('movie_ownership', movie.movie_ownership)
            movie.movie_category_id = python_data.get('movie_category', movie.movie_category)
            movie.movie_subcategory_id = python_data.get('movie_subcategory', movie.movie_subcategory)
            movie.movie_access = python_data.get('movie_access', movie.movie_access)
            movie.movie_name = python_data.get('movie_name', movie.movie_name)
            movie.movie_language_id = python_data.get('movie_language', movie.movie_language)
            movie.publish_type = python_data.get('publish_type', movie.publish_type)
            if python_data.get('publish_type', movie.publish_type).lower() == 'later':
                movie.publish_time = python_data.get('publish_time', movie.publish_time)
                movie.release_date = python_data.get('release_date', movie.release_date)
            
            movie.rental_price = python_data.get('rental_price', movie.rental_price)
            movie.tax = python_data.get('tax', movie.tax)
            movie.streaming_fees = python_data.get('streaming_fees', movie.streaming_fees)
            movie.amount_received = python_data.get('amount_received', movie.amount_received)
            movie.available_for_days = python_data.get('available_for_days', movie.available_for_days)
            movie.movie_description = python_data.get('movie_description', movie.movie_description)
            
            movie.movieLink_360p = python_data.get('movieLink_360p', movie.movieLink_360p)
            movie.movieLink_480p = python_data.get('movieLink_480p', movie.movieLink_480p)
            movie.movieLink_720p = python_data.get('movieLink_720p', movie.movieLink_720p)
            movie.movieLink_1080p = python_data.get('movieLink_1080p', movie.movieLink_1080p)
            movie.movieMp4_URL = python_data.get('movieMp4_URL', movie.movieMp4_URL)
            movie.movie_duration = python_data.get('movie_duration', movie.movie_duration)
            movie.movie_trailer = python_data.get('movie_trailer', movie.movie_trailer)
            movie.set_position = python_data.get('set_position', movie.set_position)
            if type(python_data.get('movie_thumbnail', movie.movie_thumbnail)) != str:
                movie.movie_thumbnail = python_data.get('movie_thumbnail', movie.movie_thumbnail)
            if type(python_data.get('movie_poster', movie.movie_poster)) != str:
                movie.movie_poster = python_data.get('movie_poster', movie.movie_poster)
            
            movie.subtitles = python_data.get('subtitles', movie.subtitles)
            if type(python_data.get('subtitle_file', movie.subtitle_file)) != str:
                movie.subtitle_file = python_data.get('subtitle_file', movie.subtitle_file)
            movie.movie_is_for18Plus = python_data.get('movie_is_for18Plus', movie.movie_is_for18Plus)
            movie.allow_download = python_data.get('allow_download', movie.allow_download)
            
            try:
                if python_data.get('price_per_ticket').lower() == 'null':
                    movie.price_per_ticket = None
            except:
                pass

            movie.status = python_data.get('status', movie.status) 
            # try:
            #     if python_data.get('admin_approval').lower() == 'approve':
            #             movie.admin_approval = 'Approve' 
            #             movie.status = 'Active'
                    
            #     elif python_data.get('admin_approval').lower() == 'reject':
            #         movie.admin_approval = 'Reject' 
            #         movie.status = 'Inactive'
            # except:
            #     pass
            

            movie.movieViews = add_view_count
            movie.movieLikes = add_likes
            movie.movieDislikes = add_dislikes
            
            try:
                movie.created_by = int(python_data.get('created_by', movie.created_by))
            except:
                pass
            movie.save()

            

            try:
                
                movie.movie_genre.set(eval(python_data.get('movie_genre', movie.movie_genre)))
            except:
                pass
            
            try:
                movie.movie_cast.set(eval(python_data.get('movie_cast', movie.movie_cast)))
            except:
                pass

            try:
                after_get_position = models.Movie.objects.filter(id = id).values_list('set_position', flat = True)[0]
                if after_get_position != get_position:
                    change_set_position = models.Movie.objects.get(id = already_set_position)
                    change_set_position.set_position = get_position
                    change_set_position.save()
            except:
                pass



            data = models.Movie.objects.get(id = id)
            movie_data = MovieSerializer(data)
            try:
                watch_hours = models.WatchHours.objects.get(movie_id = id)
                watch_hours.name = movie_name
                if type(python_data.get('movie_thumbnail', movie.movie_poster)) != str:
                    watch_hours.image = python_data.get('movie_thumbnail', watch_hours.image)
                watch_hours.save()
            except:
                pass


            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Video Updated Successfully.',
                'Movie_data':movie_data.data,
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
            
            # res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            # json_data = JSONRenderer().render(res)
            # return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Movie.DoesNotExist:
            msg = {'Message': 'Data not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')

    elif movie_count == 0:
        movie_count_single = models.Movie.objects.filter(movie_name__exact = movie_name).count()
        if movie_count_single == 0:
            try:
                admin_remarks_get = models.Movie.objects.filter(id = id).values_list('admin_remarks', flat= True)[0]

                get_status = models.Movie.objects.filter(id = id).values_list('status', flat= True)[0]

                movie = models.Movie.objects.get(id = id)
                
                movie.id = python_data.get('id', movie.id)
                movie.movie_ownership = python_data.get('movie_ownership', movie.movie_ownership)
                movie.movie_category_id = python_data.get('movie_category', movie.movie_category)
                movie.movie_subcategory_id = python_data.get('movie_subcategory', movie.movie_subcategory)
                movie.movie_access = python_data.get('movie_access', movie.movie_access)
                movie.movie_name = python_data.get('movie_name', movie.movie_name)
                movie.movie_language_id = python_data.get('movie_language', movie.movie_language)
                movie.publish_type = python_data.get('publish_type', movie.publish_type)
                if python_data.get('publish_type', movie.publish_type).lower() == 'later':
                    movie.publish_time = python_data.get('publish_time', movie.publish_time)
                    movie.release_date = python_data.get('release_date', movie.release_date)
                
                movie.rental_price = python_data.get('rental_price', movie.rental_price)
                movie.tax = python_data.get('tax', movie.tax)
                movie.streaming_fees = python_data.get('streaming_fees', movie.streaming_fees)
                movie.amount_received = python_data.get('amount_received', movie.amount_received)
                movie.available_for_days = python_data.get('available_for_days', movie.available_for_days)
                movie.movie_description = python_data.get('movie_description', movie.movie_description)
                
                movie.movieLink_360p = python_data.get('movieLink_360p', movie.movieLink_360p)
                movie.movieLink_480p = python_data.get('movieLink_480p', movie.movieLink_480p)
                movie.movieLink_720p = python_data.get('movieLink_720p', movie.movieLink_720p)
                movie.movieLink_1080p = python_data.get('movieLink_1080p', movie.movieLink_1080p)
                movie.movieMp4_URL = python_data.get('movieMp4_URL', movie.movieMp4_URL)
                movie.movie_duration = python_data.get('movie_duration', movie.movie_duration)
                movie.movie_trailer = python_data.get('movie_trailer', movie.movie_trailer)
                movie.set_position = python_data.get('set_position', movie.set_position)
                if type(python_data.get('movie_thumbnail', movie.movie_thumbnail)) != str:
                    movie.movie_thumbnail = python_data.get('movie_thumbnail', movie.movie_thumbnail)
                if type(python_data.get('movie_poster', movie.movie_poster)) != str:
                    movie.movie_poster = python_data.get('movie_poster', movie.movie_poster)
                
                movie.subtitles = python_data.get('subtitles', movie.subtitles)
                if type(python_data.get('subtitle_file', movie.subtitle_file)) != str:
                    movie.subtitle_file = python_data.get('subtitle_file', movie.subtitle_file)
                movie.movie_is_for18Plus = python_data.get('movie_is_for18Plus', movie.movie_is_for18Plus)
                movie.allow_download = python_data.get('allow_download', movie.allow_download)
                
                
                try:
                    if python_data.get('price_per_ticket').lower() == 'null':
                        movie.price_per_ticket = None
                except:
                    pass

                movie.status = python_data.get('status', movie.status) 
                try:
                    if python_data.get('admin_approval').lower() == 'approve':
                        movie.admin_approval = 'Approve' 
                        movie.status = 'Active'
                    
                    elif python_data.get('admin_approval').lower() == 'reject':
                        movie.admin_approval = 'Reject' 
                        movie.status = 'Inactive'

                except:
                    pass
                
                movie.admin_remarks = python_data.get('admin_remarks', movie.admin_remarks) 

                movie.movieViews = add_view_count
                movie.movieLikes = add_likes
                movie.movieDislikes = add_dislikes
                
                try:
                    movie.created_by = int(python_data.get('created_by', movie.created_by))
                except:
                    pass
                movie.save()
                
                # movie.movie_genre.set(movie_genre)
                try:
                    
                    movie.movie_genre.set(eval(python_data.get('movie_genre', movie.movie_genre)))
                except:
                    pass
                
                try:
                    movie.movie_cast.set(eval(python_data.get('movie_cast', movie.movie_cast)))
                except:
                    pass
                after_get_position = models.Movie.objects.filter(id = id).values_list('set_position', flat = True)[0]
                if after_get_position != get_position:
                    change_set_position = models.Movie.objects.get(id = already_set_position)
                    change_set_position.set_position = get_position
                    change_set_position.save()
    
              

                data = models.Movie.objects.get(id = id)
                movie_data = MovieSerializer(data)
                try:
                    watch_hours = models.WatchHours.objects.get(movie_id = id)
                    watch_hours.name = movie_name
                    if type(python_data.get('movie_thumbnail', movie.movie_poster)) != str:
                        watch_hours.image = python_data.get('movie_thumbnail', watch_hours.image)
                    watch_hours.save()
                except:
                    pass
                        
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Video Updated Successfully.',
                    'Movie_data':movie_data.data,
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
                
                # res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
                # json_data = JSONRenderer().render(res)
                # return HttpResponse(json_data, content_type= 'application/json')
            
            except models.Movie.DoesNotExist:
                msg = {'Message': 'Data not found'}
                json_data = JSONRenderer().render(msg) 
                return HttpResponse(json_data, content_type= 'application/json')
        elif movie_count_single >= 1:
            res = {
                "statuscode":406,
                "status":"Error",
                'Message' : 'This Movie is already exist!',
                
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def movie_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        movie_id = python_data.get('id')
        profile_id = python_data.get('profile_id')
        user_id = python_data.get('user_id')
        
        try:    
            profile_check = models.Wishlist.objects.filter(profile_ID_id = profile_id, movie_id = movie_id).count()
            flag_msg = False
            if profile_check != 0:
                flag_msg = True
            
            movie = models.Movie.objects.get(id = movie_id)
            
            serializer = MovieSerializer(movie)
            # json_data = JSONRenderer().render(serializer.data)
            movie_genre = serializer.data.get('movie_genre')
            list_of_cast = serializer.data.get('movie_cast')
          
            dict_related_movie = {}
            data = []
            list_data = []
            for genre in movie_genre:
                genre = dict(genre)
                value = genre['id']
                
                related_movie = models.Movie.objects.filter(movie_genre = value).order_by('-id')[:6]
                for related in related_movie:
                    if movie_id != related.id:
                        list_data.append(related)
                
                serializer_related_movie = MovieSerializer(list_data, many=True)
                data = serializer_related_movie.data

            now = datetime.now()
            current_date = now.strftime('%Y-%m-%d')
            
            is_subscription_expiry = True
            check_user_plan = models.Subscription_status.objects.filter(user_id = user_id, expiry_date__gte = current_date).values_list('id', 'subscribe_plan_id').order_by('-id')
            
            for user_plan in check_user_plan:
                if user_plan[1] != None:
                    is_subscription_expiry = False 
                    break
                else:
                    is_subscription_expiry = True
                    
            
            is_rental_expiry = ''
            check_movie_plan = models.Subscription_status.objects.filter(user_id = user_id, expiry_date__gte = current_date, movie_id =movie_id).count()  
            print(check_movie_plan)
            
            if check_movie_plan == 1:
                is_rental_expiry = False 
            else:
                is_rental_expiry = True 

            get_user = models.movieLikeDislike.objects.filter(movie_id = movie_id, profile_id= profile_id).count()
            print(get_user, 'kjgkj')
            if get_user != 0:
                get_like = models.movieLikeDislike.objects.filter(movie_id = movie_id, profile_id= profile_id).values_list('like', flat=True)[0]
                
                if get_like == '1':
                    print('Cheril True')
                    is_movie_like = True
                else:
                    is_movie_like = False
            else:
                is_movie_like = False

            now = datetime.now()
            current_date = now.strftime('%Y-%m-%d')
            current_date_data = datetime.strptime(current_date, '%Y-%m-%d').date()
            
            days_count = 0
            expiry_count = models.Subscription_status.objects.filter(movie =movie_id, user=user_id).count()
            if expiry_count == 1:
                expiry_date = models.Subscription_status.objects.filter(movie =movie_id, user=user_id).values_list('expiry_date', flat=True)[0]
                if current_date_data < expiry_date:
                    count = expiry_date - current_date_data
                    days_count = count.days
        
            res = {
                'statuscode' : 200,
                "status":"Success",
                "Data":serializer.data, 
                "category_type":"Movie",
                "Cast":list_of_cast, 
                "Related_Movie" : data,
                "isWatchlist":flag_msg,
                "is_subscription_expiry":is_subscription_expiry,
                "is_rental_movie_expiry":is_rental_expiry,
                "is_movie_like":is_movie_like,
                "days_count":days_count
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Movie.DoesNotExist:
            msg = {'Message': 'Movie not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def movie_like_dislike(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('movie_id')
        movie_like = python_data.get('movie_like')
        if movie_like == '':
            movie_like = 0
        movie_dislike = python_data.get('movie_dislike')
        if movie_dislike == '':
            movie_dislike = 0
        profile_id = python_data.get('profile_id')
        try:        
            get_likes = models.Movie.objects.filter(id = id).values_list('movieLikes', flat= True)[0]
            get_dislikes = models.Movie.objects.filter(id = id).values_list('movieDislikes', flat= True)[0]

            add_likes = int(get_likes) + int(movie_like)
            add_dislikes = int(get_dislikes) + int(movie_dislike)

            print(add_likes, add_dislikes)
            movie = models.Movie.objects.get(id = id)
            movie.movieLikes = add_likes
            movie.movieDislikes = add_dislikes
            movie.save()

            movie_like_dislike = models.movieLikeDislike.objects.filter(profile_id = profile_id, movie_id = id).count()
            if movie_like_dislike == 0:
                movie_like = models.movieLikeDislike.objects.create(
                    profile_id = profile_id,
                    like = movie_like,
                    dislike = movie_dislike,
                    movie_id = id
                ).save()

            if movie_like_dislike == 1:
                
                movie_like_dis = models.movieLikeDislike.objects.filter(profile_id = profile_id, movie_id = id).values_list('id', flat=True)[0]
                movieLikeDislike = models.movieLikeDislike.objects.get(id = movie_like_dis)
                movieLikeDislike.id = movie_like_dis
                movieLikeDislike.like = movie_like
                movieLikeDislike.dislike = movie_dislike
                movieLikeDislike.save()
                
            res = {
                'statuscode' : 200,
                "status":"Success",
                "Message":"Like, Dislike added successfully."
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Movie.DoesNotExist:
            msg = {'Message': 'Movie not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')





@csrf_exempt
def movie_details_for_admin(request):
    if (request.method == "POST"):

        id = request.POST['id']
        
        try:    
            
            movie = models.Movie.objects.get(id = id)
            
            serializer = MovieSerializer(movie)
            movie_genre = serializer.data.get('movie_genre')
            list_of_cast = serializer.data.get('movie_cast')
            
            
            try:
                get_watch_hours = models.WatchHours.objects.filter(movie_id = id).values_list('watch_hours')[0]
                for watch_hours in get_watch_hours:
                    watch_hours = watch_hours
            except:
                pass
            
            movie_access_get = models.Movie.objects.filter(id = id).values_list('movie_access', flat= True)[0]
            movie_owner_get = models.Movie.objects.filter(id = id).values_list('movie_ownership', flat= True)[0]
            print(movie_owner_get, 'Get movie owner')
            if movie_access_get == 'TVOD':
                get_total_amount = models.Transaction.objects.filter(movie_id = id).values_list('payment_amount', flat=True)
                list_amount = []
                for amount in get_total_amount:
                    list_amount.append(float(amount))
                
                sum_total_amount = sum(list_amount)
                
                if movie_owner_get == 'Admin':
                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        "Data":serializer.data, 
                        "Cast":list_of_cast, 
                        "watch_hours":watch_hours, 
                        "total_earning":sum_total_amount
                        }
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
            else:
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    "Data":serializer.data, 
                    "Cast":list_of_cast, 
                    "watch_hours":watch_hours, 
                    
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
        except models.Movie.DoesNotExist:
            msg = {'Message': 'Movie not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_movie_list(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        subcategory_id = python_data.get('subcategory_id')
        user_id = python_data.get('user_id')
        
        now = datetime.now()
        current_date = now.strftime('%Y-%m-%d')
        
        is_subscription_expiry = True
        check_user_plan = models.Subscription_status.objects.filter(user_id = user_id, expiry_date__gte = current_date).values_list('id', 'subscribe_plan_id').order_by('-id')
        
        for user_plan in check_user_plan:
            if user_plan[1] != None:
                is_subscription_expiry = False 
                break
            else:
                is_subscription_expiry = True
        

        if subcategory_id:
            all_movie = models.Movie.objects.filter(status = 'Active')
            serializer_movie = MovieSerializer(all_movie, many=True)
            
            movie = models.Movie.objects.filter(movie_subcategory_id = subcategory_id, status = 'Active')
            serializer = MovieSerializer(movie, many=True)
            
            data = serializer_movie.data
            if serializer.data != []:
                data = serializer.data

            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':data,
                'is_subscription_expiry':is_subscription_expiry
                }
            return Response(res)
        else:
            movie = models.Movie.objects.filter(status = 'Active')
            serializer = MovieSerializer(movie, many=True)
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data,
                'is_subscription_expiry':is_subscription_expiry

                }
            return Response(res)
            

@csrf_exempt
def all_movie_list_admin(request):
    if (request.method == "POST"):
        user_id = request.POST['id']
        
        get_role = models.UserDetail.objects.filter(id = user_id).values_list('userType_id', flat=True)[0]
        get_roleName = models.Role.objects.filter(id = get_role).values_list('roleName', flat=True)[0]
        list_movie = []

        if get_roleName == 'Sub admin':
            movies = models.Movie.objects.all().order_by('-id')
            for movie in movies:
                serializer = MovieSerializer(movie)
                value = serializer.data
                list_movie.append(value)

        res = {
                'statuscode' : 200,
                "status":"Success",
                'data':list_movie
                }

        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')        

@csrf_exempt
def all_episode_list(request):
    if (request.method == "POST"):
        user_id = request.POST['id']
        list_episode = []
        
        get_role = models.UserDetail.objects.filter(id = user_id).values_list('userType_id', flat=True)[0]
        get_roleName = models.Role.objects.filter(id = get_role).values_list('roleName', flat=True)[0]

        if get_roleName == 'Sub admin':
            episodes = models.Episode.objects.all().order_by('-id')
            for episode in episodes:
                serializer = EpisodeSerializer(episode)
                value = serializer.data
                list_episode.append(value)


        res = {
                'statuscode' : 200,
                "status":"Success",
                'data':list_episode
                }

        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')        
        


@csrf_exempt
def movie_delete(request):
    id = request.POST['id']

    if id is not None:
        try:
            movie = models.Movie.objects.get(id = id)
            movie.delete()
            try:
                watch_hours = models.WatchHours.objects.get(movie_id = id)
                watch_hours.save()
        
            except models.WatchHours.DoesNotExist:    
                res = {'Message' : 'Data is not Valid.'}   
            
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Movie has been deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Movie.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def upcoming_movie_create(request):
    if request.method == 'POST':
        # print(request.POST,'Aditya Test')
        movie_name = request.POST['movie_name']
        movie_category = request.POST['movie_category']
        movie_subcategory = request.POST['movie_subcategory']
        movie_language = request.POST['movie_language']
        movie_genre = eval('[' + request.POST.get('movie_genre',None) + ']')
        movie_cast = eval('[' + request.POST['movie_cast'] + ']')
        release_date = request.POST['release_date']
        movie_description = request.POST['movie_description']
        movie_trailer = request.POST['movie_trailer']
        movie_thumbnail = request.FILES.get('movie_thumbnail',None)
        movie_poster = request.FILES.get('movie_poster',None)
        created_by = request.POST.get('created_by',None)
        
        
        python_data = {'movie_name':movie_name,'movie_category':movie_category,'movie_subcategory':movie_subcategory,'movie_language':movie_language,'movie_genre':movie_genre,'movie_cast':movie_cast,'release_date':release_date,'movie_description':movie_description,'movie_trailer':movie_trailer,'movie_thumbnail':movie_thumbnail,'movie_poster':movie_poster,'created_by':created_by}
        serializer = UpcomingMovieSerializer(data= python_data)
        # print(serializer.data, '123456')
        if serializer.is_valid():
            # print(True)
            serializer.save()
            res = {
                'Message' : 'Upcoming Movie is created Successfully', 
                'statuscode' : 200, 
                'status' : "Success", 
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
        # print(False)
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_upcoming_movie_list(request):
    if (request.method == "POST"):
        
        movie = models.UpcomingMovie.objects.all().order_by('-id')
        serializer = UpcomingMovieSerializer(movie, many=True)
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        return Response(res)



@csrf_exempt
def upcoming_movie_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    
    
    upcoming_movie = models.UpcomingMovie.objects.get(id = id)

    try:
        
        
        upcoming_movie.id = python_data.get('id', upcoming_movie.id)
        upcoming_movie.movie_name = python_data.get('movie_name', upcoming_movie.movie_name)
        upcoming_movie.movie_category_id = python_data.get('movie_category', upcoming_movie.movie_category)
        upcoming_movie.movie_subcategory_id = python_data.get('movie_subcategory', upcoming_movie.movie_subcategory)
        upcoming_movie.movie_language_id = python_data.get('movie_language', upcoming_movie.movie_language)
        upcoming_movie.release_date = python_data.get('release_date', upcoming_movie.release_date)
        upcoming_movie.movie_description = python_data.get('movie_description', upcoming_movie.movie_description)
        upcoming_movie.movie_trailer = python_data.get('movie_trailer', upcoming_movie.movie_trailer)
        
        if type(python_data.get('movie_thumbnail', upcoming_movie.movie_thumbnail)) != str:
            upcoming_movie.movie_thumbnail = python_data.get('movie_thumbnail', upcoming_movie.movie_thumbnail)
            
        if type(python_data.get('movie_poster', upcoming_movie.movie_poster)) != str:
            upcoming_movie.movie_poster = python_data.get('movie_poster', upcoming_movie.movie_poster)
        
        
        
        upcoming_movie.save()
        upcoming_movie.movie_genre.set(eval('['+ python_data.get('movie_genre', upcoming_movie.movie_genre) + ']'))
        upcoming_movie.movie_cast.set(eval('['+ python_data.get('movie_cast', upcoming_movie.movie_cast)+ ']'))    
        

        
        res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Upcoming Movie is Updated Successfully',
                'Movie data':python_data,
            }
                
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
        
    except models.UpcomingMovie.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def upcoming_movie_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        print(id, 'Chekrk')
        try:    
            movie = models.UpcomingMovie.objects.get(id = id)
            serializer = UpcomingMovieSerializer(movie)
            # json_data = JSONRenderer().render(serializer.data)
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.UpcomingMovie.DoesNotExist:
            msg = {'Message': 'Movie not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def upcoming_movie_delete(request):
    id = request.POST.get('id', None)
    
    if id is not None:
        try:
            upcoming_movie = models.UpcomingMovie.objects.get(id = id)

            upcoming_movie.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Upcoming Movie Deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.UpcomingMovie.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def series_create(request):
    
    series_ownership = request.POST.get('series_ownership',None)
    series_name = request.POST.get('series_name',None)
    season = request.POST.get('season',None)
    language = request.POST.get('language',None)
    genre = eval('[' + request.POST.get('genre',None) + ']')
    rental_price = request.POST.get('rental_price',None)
    if rental_price == '':
        rental_price = None
    series_type = request.POST.get('series_type',None)
    series_thumbnail = request.FILES.get('series_thumbnail',None)
    series_poster = request.FILES.get('series_poster',None)
    series_description = request.POST.get('series_description',None)
    series_trailer = request.POST.get('series_trailer',None)
    
    first_episode_free = request.POST.get('first_episode_free',None)
    publish_time = request.POST.get('publish_time',None)
    status = 'Active'
    created_by = request.POST.get('created_by',None)

     
    python_data = {'series_ownership':series_ownership,'series_name':series_name,'season':season,'language':language,'genre':genre,\
        'series_type':series_type,'series_thumbnail':series_thumbnail,'series_poster':series_poster,'series_description':series_description,\
        'first_episode_free':first_episode_free,\
        'category_type':'Series', 'created_by':created_by, 'status':status, 'rental_price':rental_price, 'series_trailer':series_trailer}
    
    try:
        serializer = SeriesSerializer(data=python_data)
        if serializer.is_valid():
            serializer.save()


            res = {
                'Message' : 'Series created Successfully', 
                'statuscode' : 200, 
                'status' : "Success", 
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
        
    except:
        pass

@csrf_exempt
def series_update(request):
    id = request.POST['id']
    
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    print(python_data, 'Aditya')
    
    try:
        series = models.Series.objects.get(id = id)
        series.id = python_data.get('id', series.id)
        series.series_ownership = python_data.get('series_ownership', series.series_ownership)
        series.series_name = python_data.get('series_name', series.series_name)
        series.season = python_data.get('season', series.season)
        series.language_id = python_data.get('language', series.language_id)
        series.series_type = python_data.get('series_type', series.series_type)
        series.series_trailer = python_data.get('series_trailer', series.series_trailer)
        if type(python_data.get('series_thumbnail', series.series_thumbnail)) != str:
            series.series_thumbnail = python_data.get('series_thumbnail', series.series_thumbnail)
        
        if type(python_data.get('series_poster', series.series_poster)) != str:
            series.series_poster = python_data.get('series_poster', series.series_poster)

        series.series_description = python_data.get('series_description', series.series_description)
        if python_data.get('series_type') == 'TVOD':
            series.rental_price = python_data.get('rental_price', series.rental_price)
        
        series.status = python_data.get('status', series.status)    
        series.first_episode_free = python_data.get('first_episode_free', series.first_episode_free)    
        series.save()
        try:
            series.genre.set((eval('[' + python_data.get('genre', series.genre) + ']')))
        except:
            pass
        
        created_by = python_data.get('created_by')

        series_data = models.Series.objects.get(id = id)
        serializer = SeriesSerializer(series_data)


        res = {
            'statuscode' : 200,
            "status":"Success",
            'Message' : 'Series Updated Successfully',
            'data':serializer.data
            }
                
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    
    except models.Series.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def series_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        
        id = python_data.get('id')
        profile_id = python_data.get('profile_id')
        user_id = python_data.get('user_id')

        try:    
            profile_check = models.Wishlist.objects.filter(profile_ID_id = profile_id, series_id = id).count()
            flag_msg = False
            if profile_check != 0:
                flag_msg = True

            series_type = models.Series.objects.filter(id = id).values_list('series_type', flat=True)[0]
            print(series_type, 'dfkjhzdfjkb')
            series = models.Series.objects.get(id = id)
            serializer = SeriesSerializer(series)
            series_genre = serializer.data.get('genre')
            print(series_genre, 'Cljlskfjs')
             
            dict_related_movie = {}
            data = []
            for genre in series_genre:
                genre = dict(genre)
                value = genre['id']
                
                related_series = models.Series.objects.filter(genre = value).order_by('-id')[:6]
                serializer_related_series = SeriesSerializer(related_series, many=True)
                data = serializer_related_series.data
            
            get_season = models.Episode.objects.filter(series_name_id = id).values_list('season', flat= True).order_by('id')
            
            unique_list = []            
            for x in get_season:
                if x not in unique_list:
                    unique_list.append(x)
            
            list_episode = []

            for season in unique_list:
                dict_episode = {}

                episode = models.Episode.objects.filter(series_name_id = id, season = season, status = 'Active').order_by('id')
                serializer_episode = EpisodeSerializer(episode, many=True)
                # dict_episode.update({season:serializer_episode.data})

                dict_episode.update({'season':season,'data':serializer_episode.data})
                list_episode.append(dict_episode)
                
            now = datetime.now()
            current_date = now.strftime('%Y-%m-%d')
            
            is_subscription_expiry = True
            check_user_plan = models.Subscription_status.objects.filter(user_id = user_id, expiry_date__gte = current_date).values_list('id', 'subscribe_plan_id').order_by('-id')
            
            for user_plan in check_user_plan:
                if user_plan[1] != None:
                    is_subscription_expiry = False 
                    break
                else:
                    is_subscription_expiry = True                

            is_rental_expiry = ''
            check_movie_plan = models.Subscription_status.objects.filter(user_id = user_id, expiry_date__gte = current_date, series_id =id).count()  
            
            if check_movie_plan == 1:
                is_rental_expiry = False 
            else:
                is_rental_expiry = True 

            now = datetime.now()
            current_date = now.strftime('%Y-%m-%d')
            current_date_data = datetime.strptime(current_date, '%Y-%m-%d').date()
            
            days_count = 0
            expiry_count = models.Subscription_status.objects.filter(series =id, user=user_id).count()

            if expiry_count == 1:
                expiry_date = models.Subscription_status.objects.filter(series =id, user=user_id).values_list('expiry_date', flat=True)[0]
                if current_date_data < expiry_date:
                    count = expiry_date - current_date_data
                    days_count = count.days

            print(days_count)
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data,
                'episode':list_episode,
                "category_type":"Series",
                "series_type":series_type,
                "Related_Series" : data,
                "isWatchlist":flag_msg,
                "is_subscription_expiry":is_subscription_expiry, 
                "is_rental_expiry":is_rental_expiry,
                "days_count":days_count

                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Series.DoesNotExist:
            msg = {'Message': 'Series not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_series_list(request):
    if (request.method == "POST"):
        user_id = request.POST['id']
        get_role = models.UserDetail.objects.filter(id = user_id).values_list('userType_id', flat=True)[0]
        get_roleName = models.Role.objects.filter(id = get_role).values_list('roleName', flat=True)[0]

        if get_roleName == 'Sub admin':
            series = models.Series.objects.all().order_by('-id')
            serializer = SeriesSerializer(series, many=True)
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def series_delete(request):
    id = request.POST['id']

    if id is not None:
        try:
            series = models.Series.objects.get(id = id)
            series.delete()

            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Series is deleted Sucessfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Series.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def episode_create(request):
    if request.method == 'POST':
        print(request.POST)
        series_name = request.POST['series_name']
        season = request.POST['season']
        # access = request.POST['access']
        episode_title = request.POST['episode_title']
        episode_number = request.POST['episode_number']
        publish_type = request.POST['publish_type']
        try:
            publish_time = request.POST['publish_time']
        except:
            publish_time = datetime.today().strftime('%H:%M:%S')

        try:
            release_date = request.POST['release_date']
        except:
            release_date = datetime.today().strftime('%Y-%m-%d')

        episode_duration = request.POST['episode_duration']
        cast = type(eval(request.POST['series_cast']))
        if cast == int:
            series_cast = [eval(request.POST['series_cast'])]
        else:
            series_cast = eval(request.POST['series_cast'])


        episode_description = request.POST.get('episode_description',None)
        episodeLink_360p = request.POST['episodeLink_360p']
        episodeLink_480p = request.POST['episodeLink_480p']
        episodeLink_720p = request.POST['episodeLink_720p']
        episodeLink_1080p = request.POST['episodeLink_1080p']
        episodeMp4_URL = request.POST['episodeMp4_URL']
        episode_thumbnail = request.FILES.get('episode_thumbnail', None)
        
        episode_poster = request.FILES.get('episode_poster',None)
        
        # set_position = request.POST['set_position']
        episode_is_for18Plus = request.POST['episode_is_for18Plus']
        subtitles = request.POST['subtitles']
        allow_download = request.POST['allow_download']
        episodeViews = 0
        get_series_data = models.Series.objects.filter(id = series_name, first_episode_free__iexact = 'Yes').count()
        get_episode_data = models.Episode.objects.filter(series_name_id = series_name, season= season).count()
        
        
        if get_series_data == 1 and get_episode_data == 0:
            is_episode_free = 'Yes'
        else:
            is_episode_free = 'No'

        # is_episode_free

        
        python_data = {'series_name':series_name,'season':season,'episode_title':episode_title, \
            'publish_type':publish_type,'publish_time':publish_time,'release_date':release_date,'episode_duration':episode_duration,\
            'series_cast':series_cast,'episode_description':episode_description,'episodeLink_360p':episodeLink_360p,'episodeLink_480p':episodeLink_480p,\
            'episodeLink_720p':episodeLink_720p,'episodeLink_1080p':episodeLink_1080p,'episode_thumbnail':episode_thumbnail,\
            'episode_poster':episode_poster,'episode_is_for18Plus':episode_is_for18Plus,'subtitles':subtitles,\
            'allow_download':allow_download,'episodeViews':episodeViews, 'status':'Active', 'episodeMp4_URL':episodeMp4_URL, 'is_episode_free':is_episode_free}

        serializer = EpisodeSerializer(data= python_data)
        if serializer.is_valid():
            # serializer.save()
            episode_check = models.Episode.objects.filter(series_name_id=series_name,season=season,episode_number=episode_number).count()
            if episode_check == 0:
                episode = models.Episode.objects.create(
                    series_name_id=series_name,
                    season=season,
                    episode_number = episode_number,
                    episode_title=episode_title,
                    publish_type=publish_type,
                    publish_time=publish_time,
                    release_date=release_date,
                    episode_duration=episode_duration,
                    episode_description=episode_description,
                    episodeLink_360p=episodeLink_360p,
                    episodeLink_480p=episodeLink_480p,
                    episodeLink_720p=episodeLink_720p,
                    episodeLink_1080p=episodeLink_1080p,
                    episode_thumbnail=episode_thumbnail,
                    episode_poster=episode_poster,
                    episode_is_for18Plus=episode_is_for18Plus,
                    subtitles=subtitles,
                    allow_download=allow_download,
                    episodeViews=episodeViews,
                    status="Active", 
                    episodeMp4_URL=episodeMp4_URL, 
                    is_episode_free=is_episode_free
                )
                episode.save();
                episode.series_cast.set(series_cast)

                episode_id = models.Episode.objects.filter(episode_title= episode_title).values_list('id', flat = True)
                
                for id in episode_id:
                    id = id
                
                        

                get_series_name = models.Series.objects.filter(id = series_name).values_list('series_name', flat = True) 
                for name in get_series_name:
                    name = name
                series_plan = models.Series.objects.filter(id = series_name).values_list('series_type', flat = True)[0]

                watch_hours = models.WatchHours.objects.create(
                    episode_id = id,
                    name = name + ' (' + episode_title + ')',
                    image = episode_thumbnail, 
                    category_type = 'Episode',
                    watch_hours = '00h 00m 00s',
                    no_of_download = 0,
                    plan_detail = series_plan
                )
                watch_hours.save()

                res = {
                    'statuscode' : 200, 
                    'status' : "Success", 
                    'Message' : 'Episode created Successfully', 
                    'data':serializer.data
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            
            res = {
                'statuscode' : 406, 
                'status' : "Error", 
                'Message' : 'This episode no is already added.', 
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def episode_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    

    
    series_cast = eval(python_data.get('series_cast'))
    episode_title = python_data.get('episode_title')
    series_name = python_data.get('series_name')
    season = python_data.get('season')
    episode_number = python_data.get('episode_number')
    
    print(episode_title)

    episode = models.Episode.objects.get(id = id)
    
    views = models.Episode.objects.filter(id = id).values('episodeViews')
    for view in views:
        for view_count in view.values():
            view_count = view_count
    get_view_count = python_data.get('episodeViews', 0)
    add_view_count = int(get_view_count) + int(view_count)


    try:
         
        # get_series_name = models.Episode.objects.filter(id = id).values_list('series_name',flat=True)[0]
        # get_season = models.Episode.objects.filter(id = id).values_list('season',flat=True)[0]
        # get_episode_number = models.Episode.objects.filter(id = id).values_list('episode_number',flat=True)[0]
        
        # check_episode = models.Episode.objects.filter(series_name_id=series_name,season=season,episode_number=episode_number, id = id).count()
        episode_check_count = models.Episode.objects.filter(series_name_id=series_name,season=season,episode_number=episode_number, id = id).count()
        if episode_check_count == 1:
            episode_check = models.Episode.objects.filter(episode_title=episode_title, id = id).count()
            print(episode_check, 'Task 123')
            if episode_check == 1:
                print(True)

                episode.id = python_data.get('id', episode.id)
                episode.series_name_id = python_data.get('series_name', episode.series_name)
                episode.season = python_data.get('season', episode.season)
                # episode.access = python_data.get('access', episode.access)
                episode.episode_title = python_data.get('episode_title', episode.episode_title)
                episode.episode_number = python_data.get('episode_number', episode.episode_number)
                episode.publish_type = python_data.get('publish_type', episode.publish_type)
                episode.publish_time = python_data.get('publish_time', episode.publish_time)
                episode.release_date = python_data.get('release_date', episode.release_date)
                episode.episode_duration = python_data.get('episode_duration', episode.episode_duration)
                episode.episode_description = python_data.get('episode_description', episode.episode_description)
                episode.episodeLink_360p = python_data.get('episodeLink_360p', episode.episodeLink_360p)
                episode.episodeLink_480p = python_data.get('episodeLink_480p', episode.episodeLink_480p)
                episode.episodeLink_720p = python_data.get('episodeLink_720p', episode.episodeLink_720p)
                episode.episodeLink_1080p = python_data.get('episodeLink_1080p', episode.episodeLink_1080p)
                episode.episodeMp4_URL = python_data.get('episodeMp4_URL', episode.episodeMp4_URL)
                if type(python_data.get('episode_thumbnail', episode.episode_thumbnail)) != str:
                    episode.episode_thumbnail = python_data.get('episode_thumbnail', episode.episode_thumbnail)
                if type(python_data.get('episode_poster', episode.episode_poster)) != str:
                    episode.episode_poster = python_data.get('episode_poster', episode.episode_poster)

                # episode.set_position = python_data.get('set_position', episode.set_position)
                episode.episode_is_for18Plus = python_data.get('episode_is_for18Plus', episode.episode_is_for18Plus)
                episode.subtitles = python_data.get('subtitles', episode.subtitles)
                episode.allow_download = python_data.get('allow_download', episode.allow_download)
                episode.status = python_data.get('status', episode.status)
                episode.episodeViews = add_view_count
                episode.save()
                
                try:
                    episode.series_cast.set(eval(python_data.get('series_cast', episode.series_cast)))

                except:
                    pass
                
                get_series = models.Episode.objects.filter(id = id).values_list('series_name', flat= True)[0]
                
                series_id = python_data.get('series_name')
                episode_title = python_data.get('episode_title')
                print(series_id)
                series_name = models.Series.objects.filter(id =series_id).values_list('series_name', flat = True)[0]
                try:
                    watch_hours = models.WatchHours.objects.get(episode_id = id)
                    watch_hours.name = series_name + ' (' + episode_title + ')'
                    if type(python_data.get('episode_thumbnail', episode.episode_thumbnail)) != str:
                        watch_hours.image = python_data.get('episode_thumbnail')
                    watch_hours.save()
                except:
                    pass
                    
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Episode Updated Successfully',
                    # 'data':python_data
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
    
            else:
                episode_check = models.Episode.objects.filter(episode_title=episode_title).count()
                if episode_check == 0:
                    print(False)

                    episode.id = python_data.get('id', episode.id)
                    episode.series_name_id = python_data.get('series_name', episode.series_name)
                    episode.season = python_data.get('season', episode.season)
                    # episode.access = python_data.get('access', episode.access)
                    episode.episode_title = python_data.get('episode_title', episode.episode_title)
                    episode.episode_number = python_data.get('episode_number', episode.episode_number)
                    episode.publish_type = python_data.get('publish_type', episode.publish_type)
                    episode.publish_time = python_data.get('publish_time', episode.publish_time)
                    episode.release_date = python_data.get('release_date', episode.release_date)
                    episode.episode_duration = python_data.get('episode_duration', episode.episode_duration)
                    episode.episode_description = python_data.get('episode_description', episode.episode_description)
                    episode.episodeLink_360p = python_data.get('episodeLink_360p', episode.episodeLink_360p)
                    episode.episodeLink_480p = python_data.get('episodeLink_480p', episode.episodeLink_480p)
                    episode.episodeLink_720p = python_data.get('episodeLink_720p', episode.episodeLink_720p)
                    episode.episodeLink_1080p = python_data.get('episodeLink_1080p', episode.episodeLink_1080p)
                    episode.episodeMp4_URL = python_data.get('episodeMp4_URL', episode.episodeMp4_URL)
                    
                    if type(python_data.get('episode_thumbnail', episode.episode_thumbnail)) != str:
                        episode.episode_thumbnail = python_data.get('episode_thumbnail', episode.episode_thumbnail)
                    if type(python_data.get('episode_poster', episode.episode_poster)) != str:
                        episode.episode_poster = python_data.get('episode_poster', episode.episode_poster)

                    episode.episode_is_for18Plus = python_data.get('episode_is_for18Plus', episode.episode_is_for18Plus)
                    episode.subtitles = python_data.get('subtitles', episode.subtitles)
                    episode.allow_download = python_data.get('allow_download', episode.allow_download)
                    episode.status = python_data.get('status', episode.status)
                    episode.episodeViews = add_view_count
                    episode.save()
                    
                    try:
                        episode.series_cast.set(eval(python_data.get('series_cast', episode.series_cast)))

                    except:
                        pass
                    
                    get_series = models.Episode.objects.filter(id = id).values_list('series_name', flat= True)[0]
                    
                    series_id = python_data.get('series_name')
                    episode_title = python_data.get('episode_title')
                    print(series_id)
                    series_name = models.Series.objects.filter(id =series_id).values_list('series_name', flat = True)[0]
                    try:
                        watch_hours = models.WatchHours.objects.get(episode_id = id)
                        watch_hours.name = series_name + ' (' + episode_title + ')'
                        if type(python_data.get('episode_thumbnail', episode.episode_thumbnail)) != str:
                            watch_hours.image = python_data.get('episode_thumbnail')
                        watch_hours.save()
                    except:
                        pass
                        
                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'Episode Updated Successfully',
                        # 'data':python_data
                        }
                        
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
                else:
                    res = {
                        'statuscode' : 406, 
                        'status' : "Error", 
                        'Message' : 'This episode Name is already Exist!', 
                    }
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
        else:
            print('False')
            episode_check_co = models.Episode.objects.filter(series_name_id=series_name,season=season,episode_number=episode_number).count()
            print(episode_check_co)
            if episode_check_co == 0:
                episode_check = models.Episode.objects.filter(episode_title=episode_title).count()
                print(episode_check, 'Task 1')
                if episode_check == 0:

                    episode.id = python_data.get('id', episode.id)
                    episode.series_name_id = python_data.get('series_name', episode.series_name)
                    episode.season = python_data.get('season', episode.season)
                    # episode.access = python_data.get('access', episode.access)
                    episode.episode_title = python_data.get('episode_title', episode.episode_title)
                    episode.episode_number = python_data.get('episode_number', episode.episode_number)
                    episode.publish_type = python_data.get('publish_type', episode.publish_type)
                    episode.publish_time = python_data.get('publish_time', episode.publish_time)
                    episode.release_date = python_data.get('release_date', episode.release_date)
                    episode.episode_duration = python_data.get('episode_duration', episode.episode_duration)
                    episode.episode_description = python_data.get('episode_description', episode.episode_description)
                    episode.episodeLink_360p = python_data.get('episodeLink_360p', episode.episodeLink_360p)
                    episode.episodeLink_480p = python_data.get('episodeLink_480p', episode.episodeLink_480p)
                    episode.episodeLink_720p = python_data.get('episodeLink_720p', episode.episodeLink_720p)
                    episode.episodeLink_1080p = python_data.get('episodeLink_1080p', episode.episodeLink_1080p)
                    episode.episodeMp4_URL = python_data.get('episodeMp4_URL', episode.episodeMp4_URL)
                    if type(python_data.get('episode_thumbnail', episode.episode_thumbnail)) != str:
                        episode.episode_thumbnail = python_data.get('episode_thumbnail', episode.episode_thumbnail)
                    if type(python_data.get('episode_poster', episode.episode_poster)) != str:
                        episode.episode_poster = python_data.get('episode_poster', episode.episode_poster)

                    # episode.set_position = python_data.get('set_position', episode.set_position)
                    episode.episode_is_for18Plus = python_data.get('episode_is_for18Plus', episode.episode_is_for18Plus)
                    episode.subtitles = python_data.get('subtitles', episode.subtitles)
                    episode.allow_download = python_data.get('allow_download', episode.allow_download)
                    episode.status = python_data.get('status', episode.status)
                    episode.episodeViews = add_view_count
                    episode.save()
                    
                    try:
                        episode.series_cast.set(eval(python_data.get('series_cast', episode.series_cast)))

                    except:
                        pass
                    
                    get_series = models.Episode.objects.filter(id = id).values_list('series_name', flat= True)[0]
                    
                    series_id = python_data.get('series_name')
                    episode_title = python_data.get('episode_title')
                    print(series_id)
                    series_name = models.Series.objects.filter(id =series_id).values_list('series_name', flat = True)[0]
                    try:
                        watch_hours = models.WatchHours.objects.get(episode_id = id)
                        watch_hours.name = series_name + ' (' + episode_title + ')'
                        if type(python_data.get('episode_thumbnail', episode.episode_thumbnail)) != str:
                            watch_hours.image = python_data.get('episode_thumbnail')
                        watch_hours.save()
                    except:
                        pass
                        
                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'Episode Updated Successfully',
                        # 'data':python_data
                        }
                        
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
                else:
                    res = {
                        'statuscode' : 406, 
                        'status' : "Error", 
                        'Message' : 'This episode Name is already Exist!', 
                    }
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
            else:   
                res = {
                    'statuscode' : 406, 
                    'status' : "Error", 
                    'Message' : 'This episode is already Exist!', 
                }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
    except models.Episode.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def episode_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        try:    
            episode = models.Episode.objects.get(id = id)
            serializer = EpisodeSerializer(episode)

            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Episode.DoesNotExist:
            msg = {'Message': 'Episode not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def episode_details_admin(request):
    if (request.method == "POST"):
        id = request.POST['id']
        try:    
            episode = models.Episode.objects.get(id = id)
            
            serializer = EpisodeSerializer(episode)
            watch_hours = models.WatchHours.objects.filter(episode = id).values_list('watch_hours', flat=True)[0]
            res = {
                'statuscode' : 200,
                "status":"Success",
                "Data":serializer.data, 
                "watch_hours":watch_hours
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Episode.DoesNotExist:
            msg = {'Message': 'Episode not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def episode_list_by_series(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
    
        series_id = python_data.get('series_id')
        try:    
            episode = models.Episode.objects.filter(series_name_id = series_id)
            serializer = EpisodeSerializer(episode, many = True)
            # json_data = JSONRenderer().render(serializer.data)
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Episode.DoesNotExist:
            msg = {'Message': 'Episode not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def episode_delete(request):
    id = request.POST['id']

    if id is not None:
        try:
            episode = models.Episode.objects.get(id = id)
            episode.delete()
            try:
                watch_hours = models.WatchHours.objects.get(episode_id = id)
                watch_hours.save()
        
            except models.WatchHours.DoesNotExist:    
                res = {'Message' : 'Data is not Valid.'}  

            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Episode is Deleted Successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Episode.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def user_profile_list(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        user_id = models.UserDetail.objects.filter(id = id)
    
        if user_id :
            
            profile = models.Profile.objects.filter(user_id = id).order_by('-id')
            serializer = ProfileSerializer(profile, many=True)
            # for user in 
            # user = serializer.data['avatar']
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            msg = {'Message': 'User not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def avatar_create(request):
    if request.method == 'POST':
        avatarName = request.POST['avatarName']
        try:
            avatarImage = request.FILES['avatarImage']
        except:
            pass
        check_avatar = models.Avatar.objects.filter(avatarName__iexact = avatarName).count()
        if check_avatar == 0:
            python_data = {'avatarName':avatarName,'avatarImage':avatarImage}
            serializer = AvatarSerializer(data= python_data)
            if serializer.is_valid():
                serializer.save()
                res = {
                    'Message' : 'Avatar created Successfully', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    'data':serializer.data
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
            res = {'Message' : "The maximum file size that can be uploaded is 1MB" }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {'Message' : 'Avatar with this name Already Exist.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_avatar_list(request):
    if (request.method == "POST"):
        
        avatar = models.Avatar.objects.all().order_by('-id')
        serializer = AvatarSerializer(avatar, many=True)
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        return Response(res)



@csrf_exempt
def avatar_update(request):
    id = request.POST['id']
    python_data={}
    # image 
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    
    avatar_name = python_data.get('avatarName')

    check_avatar = models.Avatar.objects.filter(id = id, avatarName = avatar_name).count()
    if check_avatar == 1:
        avatar = models.Avatar.objects.get(id = id)
        avatar.id = python_data.get('id', avatar.id)
        avatar.avatarName = python_data.get('avatarName', avatar.avatarName)
        
        if type(python_data.get('avatarImage', avatar.avatarImage)) != str: 
            avatar.avatarImage = python_data.get('avatarImage', avatar.avatarImage)
        avatar.save()

        avatar_details = models.Avatar.objects.get(id = id)
        serializer = AvatarSerializer(avatar_details)

        res = {
            'statuscode' : 200,
            "status":"Success",
            'Message' : 'Avatar is Updated Successfully',
            'data':serializer.data
            }
            
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        check_avatar_name = models.Avatar.objects.filter(avatarName = avatar_name).count()
        if check_avatar_name == 0:
            avatar = models.Avatar.objects.get(id = id)
            avatar.id = python_data.get('id', avatar.id)
            avatar.avatarName = python_data.get('avatarName', avatar.avatarName)
            
            if type(python_data.get('avatarImage', avatar.avatarImage)) != str: 
                avatar.avatarImage = python_data.get('avatarImage', avatar.avatarImage)
            avatar.save()

            avatar_details = models.Avatar.objects.get(id = id)
            serializer = AvatarSerializer(avatar_details)

            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Avatar is Updated Successfully',
                'data':serializer.data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"Error",
                'Message' : 'Avatar Name is already Exist!',
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def avatar_delete(request):
    id = request.POST.get('id', None)

    if id is not None:
        try:
            avatar = models.Avatar.objects.get(id = id)
            avatar.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Avatar Deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Avatar.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')

    

@csrf_exempt
def user_wishlist_create(request):
    if request.method == 'POST':
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        profile_id = python_data.get('profile_ID')
        profile = models.Profile.objects.filter(id = profile_id).count()
        if profile == 1:
            serializer = WishlistSerializer(data= python_data)
            if serializer.is_valid():
                serializer.save()
                res = {
                    'Message' : 'Added to Watchlist', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    'data':serializer.data
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')

            res = {'Message' : 'Data Invalid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        res = {'Message' : 'Profile Not Found.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
       

@csrf_exempt
def wishlist_delete(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    profile_id = python_data.get('profile_id', None)
    movie_id = python_data.get('movie_id', None)
    series_id = python_data.get('series_id', None)
    
    if profile_id is not None:
        try:
            if series_id == "":
                wishlist_count = models.Wishlist.objects.filter(profile_ID_id = profile_id, movie_id= movie_id).count()
                if wishlist_count == 1:
                    wishlist = models.Wishlist.objects.filter(profile_ID_id = profile_id, movie_id= movie_id)
                    wishlist.delete()
                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'Watchlist Deleted Successfully.'
                        }
                else:
                    res = {
                    "statuscode":406,
                    "status":"Error",
                    'Message' : 'Data not Found.',
                    
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')

            if movie_id == "":
                wishlist_count = models.Wishlist.objects.filter(profile_ID_id = profile_id, series_id= series_id).count()
                if wishlist_count == 1:
                    wishlist = models.Wishlist.objects.filter(profile_ID_id = profile_id, series_id= series_id)
                    wishlist.delete()
                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'Watchlist Deleted Successfully.'
                        }
                else:
                    res = {
                    "statuscode":406,
                    "status":"Error",
                    'Message' : 'Data not Found.',
                    
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')


        except models.Wishlist.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def user_wishlist_list(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        profile = python_data.get('profile_ID')
        user_id = python_data.get('user_id')
        wishlist = models.Wishlist.objects.filter(profile_ID= profile).order_by('-id')
    
        serializer = WishlistSerializer(wishlist, many=True)
        # json_data = JSONRenderer().render(serializer.data)
        data = []
        if serializer.data:
            data = serializer.data

        now = datetime.now()
        current_date = now.strftime('%Y-%m-%d')
        
        is_subscription_expiry = True
        check_user_plan = models.Subscription_status.objects.filter(user_id = user_id, expiry_date__gte = current_date).values_list('id', 'subscribe_plan_id').order_by('-id')
        
        for user_plan in check_user_plan:
            if user_plan[1] != None:
                is_subscription_expiry = False 
                break
            else:
                is_subscription_expiry = True 
                
        

        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data,
            "is_subscription_expiry":is_subscription_expiry
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

# @api_view(['GET'])
# def upcoming_movie_list(request):
#     if (request.method == "GET"):
        
#         movie = models.Movie.objects.filter(moviePublishType = 'Later')
#         serializer = MovieSerializer(movie, many=True)
#         res = {
#             'statuscode' : 200,
#             "status":"Success",
#             'data':serializer.data
#             }
#         return Response(res)


# @api_view(['GET'])
# def upcoming_series_list(request):
#     if (request.method == "GET"):
        
#         series = models.Series.objects.filter(seriesPublishType = 'Later')
#         serializer = SeriesSerializer(series, many=True)
#         res = {
#             'statuscode' : 200,
#             "status":"Success",
#             'data':serializer.data
#             }
#         return Response(res)




####

@csrf_exempt
def subcategory_create(request):
    category = request.POST['category']
    subcategory_name = request.POST.get('subcategory_name', None)
    check_subcategory = models.Subcategory.objects.filter(subcategory_name__iexact = subcategory_name).count()
    if check_subcategory == 0:
        python_data = {'category':category, 'subcategory_name':subcategory_name, 'status': 'Active'}
        serializer = SubcategorySerializer(data= python_data)
        if serializer.is_valid():
            serializer.save()
            res = {
                'Message' : 'Subcategory is created Successfully', 
                'statuscode' : 200, 
                'status' : "Success", 
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

    res = {'Message' : 'Subcategory with this name Already Exist.'}
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def subcategory_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    try:
        status_value = python_data['status']
    except:
        pass
    
    try:
        if status_value == 'Inactive':
            movie_list = models.Movie.objects.filter(movie_subcategory = id)
    except:
        pass

    subcategory_name = python_data.get('subcategory_name')
    try:

        check_subcategory = models.Subcategory.objects.filter(id = id , subcategory_name = subcategory_name).count()
        if check_subcategory == 1:
            subcategory = models.Subcategory.objects.get(id = id)    
            serializer = SubcategorySerializer(subcategory, data= python_data)
            if serializer.is_valid():
                serializer.save()
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Subcategory Updated Successfully',
                    'data':serializer.data
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')

            res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        else:
            check_subcategory_name = models.Subcategory.objects.filter(subcategory_name = subcategory_name).count()
            if check_subcategory_name == 0:
                subcategory = models.Subcategory.objects.get(id = id)    
                serializer = SubcategorySerializer(subcategory, data= python_data)
                if serializer.is_valid():
                    serializer.save()
                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'Subcategory Updated Successfully',
                        'data':serializer.data
                        }
                        
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')

                res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            else:
                res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'Subcategory Name Already Exist!'
                        }
                        
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')

    except models.Subcategory.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')

@api_view(['POST'])
def all_subcategory_list(request):
    if (request.method == "POST"):
        
        subcategory = models.Subcategory.objects.all().order_by('-id')
        # category = subcategory.get('category')
        # print(category)
        serializer = SubcategorySerializer(subcategory, many=True)
        data = []
        if serializer.data:
            data = serializer.data

        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        return Response(res)

@csrf_exempt
def subcategory_delete(request):
    id = request.POST.get('id', None)
    
    if id is not None:
        try:
            movie_count = models.Movie.objects.filter(movie_subcategory_id = id).count()
            print(movie_count)
            if movie_count == 0:
                subcategory = models.Subcategory.objects.get(id = id)
                subcategory.delete()
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Subcategory Deleted successfully.'
                    }

                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            else:
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'This Subcategory Already used in Movies.'
                    }

                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Subcategory.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


#####

####
@csrf_exempt
def language_create(request):
    language_name = request.POST['language_name']
    language_image = request.FILES.get('language_image',None)
    python_data = {'language_name':language_name, 'language_image':language_image, 'status':"Active"}
    check_language = models.Language.objects.filter(language_name__iexact = language_name).count()
    if check_language == 0:
        serializer = LanguageSerializer(data= python_data)
        if serializer.is_valid():
            serializer.save()
            res = {
                'Message' : 'Language is created Successfully', 
                'statuscode' : 200, 
                'status' : "Success", 
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

    res = {'Message' : 'Language with this name already Exist.'}
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')

#####

@csrf_exempt
def language_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    
    language_name = python_data.get('language_name')

    try:
        check_language = models.Language.objects.filter(id = id, language_name=language_name).count()
    
        if check_language == 1:
            language = models.Language.objects.get(id = id)
            
            language.id = python_data.get('id', language.id)
            language.language_name = python_data.get('language_name', language.language_name)
            if type(python_data.get('language_image', language.language_image)) != str:
                language.language_image = python_data.get('language_image', language.language_image)
            language.save()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Language Updated Successfully',
                # 'data':python_data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        if check_language == 0:
            verify_language = models.Language.objects.filter(language_name=language_name).count()
            
            if verify_language == 0:
                language = models.Language.objects.get(id = id)    
                language.id = python_data.get('id', language.id)
                language.language_name = python_data.get('language_name', language.language_name)
                if type(python_data.get('language_image', language.language_image)) != str:
                    language.language_image = python_data.get('language_image', language.language_image)
                language.save()
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Language Updated Successfully',
                    # 'data':python_data
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            elif verify_language == 1:
                res = {
                    "statuscode":406,
                    "status":"Error",
                    'Message' : 'Language is already Exist.',
                    
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
    except models.Subcategory.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_language_list(request):
    if (request.method == "POST"):
        
        language = models.Language.objects.all().order_by('-id')
        serializer = LanguageSerializer(language, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        return Response(res)

@csrf_exempt
def language_delete(request):
    id = request.POST.get('id', None)
    
    if id is not None:
        try:
            language = models.Language.objects.get(id = id)
            language.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Language Deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Language.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def slider_banner_create(request):
    print(request.POST)
    videoType = request.POST['videoType']
    set_sequence = request.POST['set_sequence']
    expiry_date = request.POST['expiry_date']
    video_url = request.POST.get('video_url', None)
    if video_url == '':
        video_url = None
    web_banner = request.FILES.get('web_banner', None)
    app_banner = request.FILES.get('app_banner', None)
    get_sequence = models.slideBanner.objects.all().count()
    get_set_sequence = get_sequence + 1

    if set_sequence != get_set_sequence:
        check_set_seq = models.slideBanner.objects.filter(set_sequence = set_sequence).count()
        if check_set_seq == 1:
            check_set_sequence_id = models.slideBanner.objects.filter(set_sequence = set_sequence).values_list('id', flat=True)[0]
            change_set_sequence = models.slideBanner.objects.get(id =check_set_sequence_id)
            change_set_sequence.set_sequence = get_set_sequence
            change_set_sequence.save()

    python_data = {'videoType':videoType, 'web_banner':web_banner, 'app_banner':app_banner, 'set_sequence':set_sequence, 'expiry_date':expiry_date, 'video_url':video_url}
    if videoType.lower() == 'video':
        movie = request.POST['movie']
        check_banner = models.slideBanner.objects.filter(movie = movie).count()
        
        if check_banner == 0:
            data = {'movie':movie}
        else:
            res = {
                "statuscode":406,
                "status":"Error",
                'Message' : 'Slider banner is already added for this Movie.'
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
    
    elif videoType.lower() == 'series':
        series = request.POST['series']
        check_banner = models.slideBanner.objects.filter(series = series).count()
        
        if check_banner == 0:
            data = {'series':series}
        else:
            res = {
                "statuscode":406,
                "status":"Error",
                'Message' : 'Slider banner is already added for this Series.'
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
    python_data.update(data)
    
    serializer = SlideBannerSerializer(data= python_data)
    if serializer.is_valid():
        serializer.save()
        res = {
            'Message' : 'Slider is created Successfully', 
            'statuscode' : 200, 
            'status' : "Success", 
            'data':serializer.data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
    res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def slider_banner_update(request):
    
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    
    print(python_data, 'Aditya')
    
    videoType = python_data.get('videoType')
    set_sequence = python_data.get('set_sequence')
    movie = python_data.get('movie')
    series = python_data.get('series')

    try:
        get_set_sequence = models.slideBanner.objects.filter(id = id).values_list('set_sequence', flat=True)[0]
        try:
            already_set_sequence_id = models.slideBanner.objects.filter(set_sequence = set_sequence).values_list('id', flat=True)[0]
        except:
            pass

        slider = models.slideBanner.objects.get(id = id)
        if videoType == 'Video':
            check_movie = models.slideBanner.objects.filter(movie_id = movie).count()
            if check_movie == 0:
                slider.id = python_data.get('id', slider.id)
                slider.videoType = python_data.get('videoType', slider.videoType)
                slider.movie_id = python_data.get('movie', slider.movie)
                slider.series_id = None
                if type(python_data.get('web_banner', slider.web_banner)) != str: 
                    slider.web_banner = python_data.get('web_banner', slider.web_banner)
                if type(python_data.get('app_banner', slider.app_banner)) != str:
                    slider.app_banner = python_data.get('app_banner', slider.app_banner)
                    
                slider.expiry_date = python_data.get('expiry_date', slider.expiry_date)
                slider.video_url = python_data.get('video_url', slider.video_url)

                slider.status = python_data.get('status', slider.status)
                slider.set_sequence = python_data.get('set_sequence', slider.set_sequence)
                slider.save()

                check_set_sequence = models.slideBanner.objects.filter(id = id).values_list('set_sequence', flat=True)[0]
                try:
                    if check_set_sequence != get_set_sequence:
                        change_set_sequence = models.slideBanner.objects.get(id = already_set_sequence_id)
                        change_set_sequence.set_sequence = get_set_sequence
                        change_set_sequence.save()
                except:
                    pass

                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Slider Updated Successfully',
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            else:
                check_movie_data = models.slideBanner.objects.filter(id = id, movie_id = movie).count()
                print(check_movie_data, 'Chjgewr')
                if check_movie_data == 1:
                    slider.id = python_data.get('id', slider.id)
                    slider.videoType = python_data.get('videoType', slider.videoType)
                    slider.movie_id = python_data.get('movie', slider.movie)
                    slider.series_id = None
                    if type(python_data.get('web_banner', slider.web_banner)) != str: 
                        slider.web_banner = python_data.get('web_banner', slider.web_banner)
                    if type(python_data.get('app_banner', slider.app_banner)) != str:
                        slider.app_banner = python_data.get('app_banner', slider.app_banner)
                        
                    slider.expiry_date = python_data.get('expiry_date', slider.expiry_date)
                    slider.video_url = python_data.get('video_url', slider.video_url)

                    slider.status = python_data.get('status', slider.status)
                    slider.set_sequence = python_data.get('set_sequence', slider.set_sequence)
                    slider.save()

                    check_set_sequence = models.slideBanner.objects.filter(id = id).values_list('set_sequence', flat=True)[0]
                    try:
                        if check_set_sequence != get_set_sequence:
                            change_set_sequence = models.slideBanner.objects.get(id = already_set_sequence_id)
                            change_set_sequence.set_sequence = get_set_sequence
                            change_set_sequence.save()
                    except:
                        pass

                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'Slider Updated Successfully',
                        }
                        
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
                else:
                    res = {
                    'statuscode' : 406,
                    "status":"Error",
                    'Message' : 'Slider banner is already added for this Movie.',
                    }
                    
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')

        elif videoType == 'Series':
            check_series = models.slideBanner.objects.filter(series_id = series).count()
            if check_series == 0:
                slider.id = python_data.get('id', slider.id)
                slider.videoType = python_data.get('videoType', slider.videoType)
                slider.movie_id = None
                slider.series_id = python_data.get('series', slider.series)
                if type(python_data.get('web_banner', slider.web_banner)) != str: 
                    slider.web_banner = python_data.get('web_banner', slider.web_banner)
                if type(python_data.get('app_banner', slider.app_banner)) != str:
                    slider.app_banner = python_data.get('app_banner', slider.app_banner)
                    
                slider.expiry_date = python_data.get('expiry_date', slider.expiry_date)
                slider.video_url = python_data.get('video_url', slider.video_url)

                slider.status = python_data.get('status', slider.status)
                slider.set_sequence = python_data.get('set_sequence', slider.set_sequence)
                slider.save()
            else:
                check_series_data = models.slideBanner.objects.filter(id = id, series_id = series).count()
                
                if check_series_data == 1:    
                    slider.id = python_data.get('id', slider.id)
                    slider.videoType = python_data.get('videoType', slider.videoType)
                    slider.movie_id = None
                    slider.series_id = python_data.get('series', slider.series)
                    if type(python_data.get('web_banner', slider.web_banner)) != str: 
                        slider.web_banner = python_data.get('web_banner', slider.web_banner)
                    if type(python_data.get('app_banner', slider.app_banner)) != str:
                        slider.app_banner = python_data.get('app_banner', slider.app_banner)
                        
                    slider.expiry_date = python_data.get('expiry_date', slider.expiry_date)
                    slider.video_url = python_data.get('video_url', slider.video_url)

                    slider.status = python_data.get('status', slider.status)
                    slider.set_sequence = python_data.get('set_sequence', slider.set_sequence)
                    slider.save()


                    check_set_sequence = models.slideBanner.objects.filter(id = id).values_list('set_sequence', flat=True)[0]
                    try:
                        if check_set_sequence != get_set_sequence:
                            change_set_sequence = models.slideBanner.objects.get(id = already_set_sequence_id)
                            change_set_sequence.set_sequence = get_set_sequence
                            change_set_sequence.save()
                    except:
                        pass        

                    res = {
                        'statuscode' : 200,
                        "status":"Success",
                        'Message' : 'Slider Updated Successfully',
                        }
                        
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
                else:
                    res = {
                    'statuscode' : 406,
                    "status":"Error",
                    'Message' : 'Slider banner is already added for this Series.',
                    }
                    
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')

                
    except models.slideBanner.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_slide_banner_list(request):
    if (request.method == "POST"):
        now = datetime.now()
        current_date = now.strftime('%Y-%m-%d')
        print(current_date)
        slider_banner = models.slideBanner.objects.filter(expiry_date__gte = current_date).order_by('-id')
        serializer = SlideBannerSerializer(slider_banner, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        return Response(res)


@csrf_exempt
def slider_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        try:    
            live_stream = models.slideBanner.objects.get(id = id)
            serializer = SlideBannerSerializer(live_stream)
            # json_data = JSONRenderer().render(serializer.data)
            data = []
            if serializer.data:
                data = serializer.data
            
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.slideBanner.DoesNotExist:
            msg = {'Message': 'Slider not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def slider_banner_delete(request):
    id = request.POST.get('id', None)
    
    if id is not None:
        try:
            list_set_sequence = models.slideBanner.objects.all()
            list_data = []
            for set_sequence_data in list_set_sequence:
                set_sequence_value = models.slideBanner.objects.filter(id = set_sequence_data.id).values_list('set_sequence', flat=True)[0]
                list_data.append(int(set_sequence_value))
            
            print(list_data, 'Chkdjfh')
            max_set = max(list_data)
            get_id_max_sequence = models.slideBanner.objects.filter(set_sequence = max_set).values_list('id', flat=True)[0]


            get_set_sequence = models.slideBanner.objects.filter(id = id).values_list('set_sequence', flat=True)[0]
            print(get_set_sequence)
            slider = models.slideBanner.objects.get(id = id)
            slider.delete()
            
            check_sequence = models.slideBanner.objects.filter(id = get_id_max_sequence).count()
            if check_sequence == 1:
                change_sequence = models.slideBanner.objects.get(id = get_id_max_sequence)
                change_sequence.set_sequence = get_set_sequence
                change_sequence.save()

            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Slider Deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.slideBanner.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def notification_create(request):
    customers = eval(request.POST['customers'])
    notification_title = request.POST.get('notification_title', None)
    description = request.POST.get('description', None)
    notification_image = request.FILES.get('notification_image',None)
    
    
    python_data = {'customers':customers, 'notification_title':notification_title, 'description':description, 'notification_image':notification_image}
    serializer = NotificationSerializer(data= python_data)
    if serializer.is_valid():
        notification_create = models.Notification.objects.create(
            notification_title = notification_title,
            description = description,
            notification_image = notification_image
        )
        notification_create.save()
        get_notification_id = models.Notification.objects.filter(notification_title = notification_title, description = description).values_list('id', flat=True)[0]
        for custom in customers:
            user_notification = models.UserNotification.objects.create(
                notification_id = get_notification_id,
                customers_id = custom, 
                notification_read = 'false'
            )
            user_notification.save()
        # notification_create.customers.set(customers)
        res = {
            'Message' : 'Notification Sent Successfully', 
            'statuscode' : 200, 
            'status' : "Success", 
            'data':serializer.data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
    print(serializer.errors )
    res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')

# @csrf_exempt
# def user_list_notification(request):
#     id = request.POST['id']
#     user_list = models.UserNotification.objects.filter(notification_id = id)
#     serializer = UserNotificationSerializer(user_list, many=True)

#     res = {
#             'statuscode' : 200,
#             "status":"Success",
#             # 'Message' : 'Notification Updated Successfully',
#             'data':serializer.data
#             }
        
#     json_data = JSONRenderer().render(res)
#     return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def notification_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    
    # genre = type(eval(request.POST['movie_genre']))
    customers = type(eval(request.POST['customers']))
    
    if customers == int:
        customers = [eval(request.POST['customers'])]
    else:
        customers = eval(request.POST['customers'])
    

    try:
        user_list = models.UserNotification.objects.filter(notification_id = id)
        for user in user_list:
            delete_user = models.UserNotification.objects.get(id = user.id)
            delete_user.delete()

        notification = models.Notification.objects.get(id = id)
        notification.id = python_data.get('id', notification.id)
        notification.notification_title = python_data.get('notification_title', notification.notification_title)
        notification.description = python_data.get('description', notification.description)
        if type(python_data.get('notification_image', notification.notification_image)) != str: 
            notification.notification_image = python_data.get('notification_image', notification.notification_image)
        notification.save() 

        for custom in customers:
            user_notification = models.UserNotification.objects.create(
                notification_id = id,
                customers_id = custom, 
                notification_read = 'false'
            )
            user_notification.save()   
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'Message' : 'Notification Updated Successfully',
            # 'data':python_data
            }
            
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    
    except models.Notification.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def all_notification_list(request):
    if (request.method == "POST"):
        id = request.POST['id']
        get_role = models.UserDetail.objects.filter(id = id).values_list('userType_id', flat=True)[0]
        get_roleName = models.Role.objects.filter(id = get_role).values_list('roleName', flat=True)[0]
        print(get_roleName)
        list_data =[]
        if get_roleName == 'Sub admin':
            notification = models.Notification.objects.all().order_by('-id')
            for notify in notification:
                print(notify.id)
                serializer = NotificationSerializer(notify)
                user_list = models.UserNotification.objects.filter(notification_id = notify.id)
                user_serializer = UserNotificationSerializer(user_list, many=True)
                data = serializer.data
                data.update({'customers':user_serializer.data})
                list_data.append(data)

            # serializer = NotificationSerializer(notification, many=True)
        elif get_roleName == 'Admin':
            notification = models.Notification.objects.all().order_by('-id')
            for notify in notification:
                print(notify.id)
                serializer = NotificationSerializer(notify)
                user_list = models.UserNotification.objects.filter(notification_id = notify.id)
                user_serializer = UserNotificationSerializer(user_list, many=True)
                data = serializer.data
                data.update({'customers':user_serializer.data})
                list_data.append(data)

        else:
            notification = models.Notification.objects.filter(customers = id).order_by('-id')
            for notify in notification:
                print(notify.id)
                serializer = NotificationSerializer(notify)
                user_list = models.UserNotification.objects.filter(notification_id = notify.id)
                user_serializer = UserNotificationSerializer(user_list, many=True)
                data = serializer.data
                data.update({'customers':user_serializer.data})
                list_data.append(data)
        
        # data = []

        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':list_data
            }
        json_data = JSONRenderer().render(res) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def notification_delete(request):
    id = request.POST.get('id', None)
    
    if id is not None:
        try:
            user_list = models.UserNotification.objects.filter(notification_id = id)
            for user in user_list:
                delete_user = models.UserNotification.objects.get(id = user.id)
                delete_user.delete()

            notification = models.Notification.objects.get(id = id)

            notification.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Notification Deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Notification.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def create_continue_watching(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    user = python_data.get('user')
    profile = python_data.get('profile')
    select_type = python_data.get('select_type')
    movie = python_data.get('movie')
    series = python_data.get('series')
    episode = python_data.get('episode')
    last_watching_time = python_data.get('last_watching_time')

    if select_type == 'Movie':
        check_watch_movie = models.ContinueWatching.objects.filter(user_id = user, profile_id = profile, movie_id = movie).count()
        print(check_watch_movie)
        if check_watch_movie == 1:
            watch_movie_id = models.ContinueWatching.objects.filter(user_id = user, profile_id = profile, movie_id = movie).values_list('id', flat=True)[0]
            continue_watching = models.ContinueWatching.objects.get(id = watch_movie_id)
            continue_watching.movie_id = python_data.get('movie')
            continue_watching.last_watching_time = python_data.get('last_watching_time')
            continue_watching.save()

        elif check_watch_movie == 0:
            continue_watching = models.ContinueWatching.objects.create(
                user_id = user,
                profile_id = profile,
                select_type = select_type,
                movie_id = movie,
                series_id = None,
                episode_id = None,
                last_watching_time = last_watching_time
            )
            continue_watching.save()
    
    if select_type == 'Series':
        check_watch_series = models.ContinueWatching.objects.filter(user_id = user, profile_id = profile, series_id = series).count()
        if check_watch_series == 1:
            watch_series_id = models.ContinueWatching.objects.filter(user_id = user, profile_id = profile, series_id = series).values_list('id', flat=True)[0]
            continue_watching = models.ContinueWatching.objects.get(id = watch_series_id)
            continue_watching.series_id = python_data.get('series')
            continue_watching.episode_id = python_data.get('episode')
            continue_watching.last_watching_time = python_data.get('last_watching_time')
            continue_watching.save()
        
        elif check_watch_series == 0:
            continue_watching = models.ContinueWatching.objects.create(
                user_id = user,
                profile_id = profile,
                select_type = select_type,
                movie_id = None,
                series_id = series,
                episode_id = episode,
                last_watching_time = last_watching_time
            )
            continue_watching.save()
    print('Successfull.')
    res = {
        'Message' : 'Continue watching data saved Successfully', 
        'statuscode' : 200, 
        'status' : "Success", 
        }
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')
    

@csrf_exempt
def continue_watching_update(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    serializer = ContinueWatchingSerializer(data= python_data)
    id = python_data.get('id', None)
    try:
        continue_watching = models.ContinueWatching.objects.get(id = id)
        serializer = ContinueWatchingSerializer(continue_watching, data= python_data)
        if serializer.is_valid():
            serializer.save()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Continue Watching Updated Successfully',
                'data':serializer.data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    
    except models.ContinueWatching.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def continue_watching_delete(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    id = python_data.get('id', None)
    
    if id is not None:
        try:
            watching = models.ContinueWatching.objects.get(id = id)
            watching.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Continue watching is ended.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.ContinueWatching.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def logout(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    deviceId = python_data.get('deviceId', None)
    user_id = python_data.get('user_id', None)
    print(python_data, 'Cheril Logout')
    get_id = models.Login.objects.filter(deviceId = deviceId, user_id = user_id).values_list('id', flat= True)
    for id in get_id:
        id = id
    if get_id:
        try:
            logout = models.Login.objects.get(id = id)
            logout.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'You are successfully Logout.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Login.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def logout_all(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    user_id = python_data.get('user_id', None)
    get_id = models.Login.objects.filter(user_id = user_id).values_list('id', flat= True)
    
    if get_id:
        try:
            for id in get_id:
                id = id
                logout = models.Login.objects.get(id = id)
                logout.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'You are successfully Logout from All Devices.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Login.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def device_list(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        user = python_data.get('user')
        login = models.Login.objects.filter(user_id= user).order_by('-id')
    
        serializer = LoginDetailsSerializer(login, many=True)


        data = []
        if serializer.data:
            data = serializer.data

        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def get_user(request):
    # if (request.method == "POST"):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    email = python_data.get('email')
    try:    
        subscribe_plan = "null"
        user_id = models.UserDetail.objects.filter(email = email).values_list('id', flat=True)[0]
        check_subscribe_status = models.Subscription_status.objects.filter(user_id = user_id).count()
        if check_subscribe_status != 0:
            get_subscribe_status = models.Subscription_status.objects.filter(user_id = user_id).order_by('-id')[0]
            serializer_subscription = SubscriptionStatusSerializer(get_subscribe_status)            
            subscribe_plan = serializer_subscription.data

        user_details = models.UserDetail.objects.get(email = email)
        serializer = UserDetailsSerializer(user_details)
        # json_data = JSONRenderer().render(serializer.data)
        data = []
        if serializer.data:
            data = serializer.data
                
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data,
            "subscribe_plan":subscribe_plan
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

    except models.UserDetail.DoesNotExist:
        msg = {'Message': 'email is not found.'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def edit_user_details(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    email = python_data.get('email', None)

    try:
        user = models.UserDetail.objects.get(email = email)
        serializer = UserDetailsSerializer(user, data= python_data)
        if serializer.is_valid():
            serializer.save()
            res = {
                'Message' : 'User Details Updated Successfully',
                "statuscode":200,
                "status":"Success",
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

    except models.UserDetail.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def dashboard(request):
    # if (request.method == "POST"):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    profile_id = python_data.get('profile_id')
    user_id = python_data.get('user_id')
    profile_check = models.Profile.objects.filter(id = profile_id, user=user_id).count()
    if profile_check != 0:
        ## Code for Banner
        banner = models.slideBanner.objects.all().order_by('-id')
        # banner_data = 'No records found'
        serializer_banner = SlideBannerSerializer(banner, many= True)
        banner_data = serializer_banner.data
        
        ## Code for continue watching
        get_image = ''
        user_details = models.ContinueWatching.objects.filter(profile_id = profile_id, user_id=user_id).count()
        continue_watching_data = []
        if user_details != 0:
            user_details = models.ContinueWatching.objects.filter(profile_id = profile_id, user_id=user_id).order_by('-id')
            for details in user_details:
                get_select_type = models.ContinueWatching.objects.filter(id = details.id).values_list('select_type', flat=True)[0]
                if get_select_type == 'Movie':
                    movie_id = models.ContinueWatching.objects.filter(id = details.id).values_list('movie', flat=True)[0]
                    get_image = models.Movie.objects.filter(id = movie_id).values_list('movie_poster', flat=True)[0]
                    
                    get_movie_durations = models.Movie.objects.filter(id = movie_id).values_list('movie_duration', flat=True)[0]
                    h, m, s = map(int, get_movie_durations.split(':'))
                    movie_seconds =  h * 3600 + m * 60 + s
                    
                    get_continue_watching_time = str(models.ContinueWatching.objects.filter(id = details.id).values_list('last_watching_time', flat=True)[0])
                    hh, mm, ss = map(int, get_continue_watching_time.split(':'))
                    continue_watching_seconds =  hh * 3600 + mm * 60 + ss
                    
                    percentage = round((continue_watching_seconds / movie_seconds) * 100)

                    print(movie_seconds, 'movie_seconds', continue_watching_seconds, 'continue_watching_seconds', percentage, 'percentage')

                elif get_select_type == 'Series':
                    episode_id = models.ContinueWatching.objects.filter(id = details.id).values_list('episode', flat=True)[0]
                    get_image = models.Episode.objects.filter(id = episode_id).values_list('episode_poster', flat=True)[0]

                    get_episode_durations = models.Episode.objects.filter(id = episode_id).values_list('episode_duration', flat=True)[0]
                    h, m, s = map(int, get_episode_durations.split(':'))
                    episode_seconds =  h * 3600 + m * 60 + s
                    
                    get_continue_watching_time = str(models.ContinueWatching.objects.filter(id = details.id).values_list('last_watching_time', flat=True)[0])
                    hh, mm, ss = map(int, get_continue_watching_time.split(':'))
                    continue_watching_seconds =  hh * 3600 + mm * 60 + ss
                    
                    percentage = round((continue_watching_seconds / episode_seconds) * 100)

                    # print(episode_seconds, 'episode_seconds',continue_watching_seconds, 'continue_watching_seconds',  percentage, 'percentage')
                
                serializer = ContinueWatchingSerializer(details)
                data_continue = serializer.data
                data_continue.update({'image':get_image, 'watching_percentage':percentage})
                continue_watching_data.append(data_continue)
        
        ## Code for subcategory data
        subcategory = models.Subcategory.objects.all()
        list_data = []
        for sub in subcategory:
            movie = models.Movie.objects.filter(movie_subcategory = sub.id, status = 'Active').order_by('-id')[:5]
            serializer_movie = MovieSerializer(movie, many = True)
            list_data.append(SubcategorySerializer(sub).data)
            list_data[-1].update({"video":serializer_movie.data})

        ## Code for Series 
        list_series = []
        series = models.Series.objects.all().order_by('-id')[:10]
        for series_id in series :
            episode_count = models.Episode.objects.filter(series_name_id = series_id.id).count()
            if episode_count > 0:
                list_series.append(series_id)
        series_data = []
        serializer_banner = SeriesSerializer(list_series, many= True)
        series_data = serializer_banner.data

        upcoming_movie = models.UpcomingMovie.objects.all().order_by('-id')
        serializer_upcoming = UpcomingMovieSerializer(upcoming_movie, many=True)
        upcoming_list = serializer_upcoming.data

        now = datetime.now()
        current_date = now.strftime('%Y-%m-%d')
        
        is_subscription_expiry = True
        check_user_plan = models.Subscription_status.objects.filter(user_id = user_id, expiry_date__gte = current_date).values_list('id', 'subscribe_plan_id').order_by('-id')
        
        for user_plan in check_user_plan:
            if user_plan[1] != None:
                is_subscription_expiry = False 
                break
            else:
                is_subscription_expiry = True 
        
        
        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d %H:%M:%S")
        
        profile_update = models.Profile.objects.get(id= profile_id)
        profile_update.last_login = current_time
        profile_update.save()



        res = {
                'statuscode' : 200, 
                "status":"Success",
                'data':{
                        "Banner":{
                            "Name":"Banner",
                            "data":banner_data
                        },
                        "Continue_Watching":{
                            "Name" :"Continue Watching",
                            "data": continue_watching_data
                        },
                        "Subcategory":{
                            "Name": "Subcategory",
                            "data":list_data
                        },
                        "Series":{
                            "Name": "Series",
                            "data":series_data
                        },
                        "Upcoming_movie":{
                            "Name": "Upcoming Movie",
                            "data" : upcoming_list
                        },

                    },
                'is_subscription_expiry':is_subscription_expiry
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

    else:
        msg = {'Message': 'Data not found.'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def data_by_filter(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        genre_id = python_data.get('genre_id', None)
    
        category_id = python_data.get('category_id', None)
        filter_data = 'models.Movie.objects.filter('
        if genre_id != None:
            filter_data += 'movie_genre__in = genre_id,'
            
        if category_id != None:
            filter_data += 'movie_category__in = category_id,'
        
        filter_data += ').distinct()'
        # print(filter_data, 'nishit')
        try:    
            
            # filter_by_genre = models.Genre.objects.get(id = genre_id)
            filter_by_genre = eval(filter_data)
            serializer = MovieSerializer(filter_by_genre, many=True)
            # json_data = JSONRenderer().render(serializer.data)
            data = []
            if serializer.data:
                data = serializer.data
            
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.Genre.DoesNotExist:
            msg = {'Message': 'Gener with this user is not found.'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


# from datetime import date
# from dateutil.relativedelta import relativedelta
# from django.db.models.functions import Trunc

@csrf_exempt
def total_user(request):
    if (request.method == "POST"):
        year = request.POST['year']
        android_count = models.UserDetail.objects.filter(deviceType = "Android").count()
        
       
        
        total_android = 0
        
        now = datetime.now()
        # current_year = now.strftime("%Y")
        jan_start, jan_end = (year + '-01-01', year + '-01-31')
        feb_start, feb_end = (year + '-02-01', year + '-02-28')
        march_start, march_end = (year + '-03-01', year + '-03-31')
        april_start, april_end = (year + '-04-01', year + '-04-30')
        may_start, may_end = (year + '-05-01', year + '-05-31')
        june_start, june_end = (year + '-06-01', year + '-06-30')
        july_start, july_end = (year + '-07-01', year + '-07-31')
        august_start, august_end = (year + '-08-01', year + '-08-31')
        sept_start, sept_end = (year + '-09-01', year + '-09-30')
        oct_start, oct_end = (year + '-10-01', year + '-10-31')
        nov_start, nov_end = (year + '-11-01', year + '-11-30')
        dec_start, dec_end = (year + '-12-01', year + '-12-31')
        
        android_jan_month = models.UserDetail.objects.filter(created_at__gte = jan_start, created_at__lte=jan_end).count()
        android_feb_month = models.UserDetail.objects.filter(created_at__gte = feb_start, created_at__lte=feb_end).count()
        android_march_month = models.UserDetail.objects.filter(created_at__gte = march_start, created_at__lte=march_end).count()
        android_april_month = models.UserDetail.objects.filter(created_at__gte = april_start, created_at__lte=april_end).count()
        android_may_month = models.UserDetail.objects.filter(created_at__gte = may_start, created_at__lte=may_end).count()
        android_june_month = models.UserDetail.objects.filter(created_at__gte = june_start, created_at__lte=june_end).count()
        android_july_month = models.UserDetail.objects.filter(created_at__gte = july_start, created_at__lte=july_end).count()
        android_august_month = models.UserDetail.objects.filter(created_at__gte = august_start, created_at__lte=august_end).count()
        android_sept_month = models.UserDetail.objects.filter(created_at__gte = sept_start, created_at__lte=sept_end).count()
        android_oct_month = models.UserDetail.objects.filter(created_at__gte = oct_start, created_at__lte=oct_end).count()
        android_nov_month = models.UserDetail.objects.filter(created_at__gte = nov_start, created_at__lte=nov_end).count()
        android_dec_month = models.UserDetail.objects.filter(created_at__gte = dec_start, created_at__lte=dec_end).count()
        
        android_user = [android_jan_month, android_feb_month, android_march_month, android_april_month, android_may_month, android_june_month, android_july_month, android_august_month, android_sept_month, android_oct_month, android_nov_month, android_dec_month]
        for ele in range(0, len(android_user)):
            total_android = total_android + android_user[ele]
        
        total = total_android
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':[
                {
                "name":"Android User",
                "data": android_user
                }
            ],
            'total_user': total
            }
        # return Response(res)

        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')




@csrf_exempt
def count_on_dashboard(request):
    if (request.method == "POST"):
        id = request.POST['id']
        get_role = models.UserDetail.objects.filter(id = id).values_list('userType_id', flat=True)[0]
        get_roleName = models.Role.objects.filter(id = get_role).values_list('roleName', flat=True)[0]
        if get_roleName == 'Sub admin':
            movie_count = models.Movie.objects.all().count()
            series_count = models.Series.objects.all().count()
            # live_stream_count = models.LiveStream.objects.all().count()
            transaction_count = models.Transaction.objects.all().count()
            tvod_count = models.Transaction.objects.filter(transaction_type = 'TVOD').count()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':[
                    {
                        "name":"Total Movie",
                        "data": movie_count
                    },
                    {
                        "name":"Total Web Series",
                        "data": series_count
                    },
                    # {
                    #     "name":"Live Stream",
                    #     "data": live_stream_count
                    # },
                    {
                        "name":"TVOD Users",
                        "data": tvod_count
                    },
                    {
                        "name":"Transaction",
                        "data": transaction_count
                    },
                    
                    
                ]
                }
        
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def movies_data_dashboard(request):
    if (request.method == "POST"):
        id = request.POST['id']           
        recently_added_movies = models.Movie.objects.all().order_by('-id')[:15]
        
        serializer = MovieSerializer(recently_added_movies, many=True)
        
        list_movie = []
        dict_movie = {}
        most_watch_movies = models.WatchHours.objects.filter(category_type = 'Movie').order_by('-watch_hours')[:5]
        
        for most_watch in most_watch_movies:
            watch_data = models.WatchHours.objects.get(name = most_watch.name)
            serializer_watch_data = WatchHoursSerializer(watch_data)
            print('most_watch', most_watch)
            get_id = models.Movie.objects.filter(movie_name = most_watch.name).values_list('id', flat=True)[0]
            print(get_id, 'get_id')
            
            get_movie = models.Movie.objects.get(id = get_id)
        
            serializer_most_watch = MovieSerializer(get_movie)
            # dict_movie.update({'watch_hours':serializer_watch_data.data})
            data_dict = serializer_most_watch.data
            data_dict.update({'watch_hours':serializer_watch_data.data})
            list_movie.append(data_dict)

        res = {
            'statuscode' : 200,
            "status":"Success",
            'recently_added_data':serializer.data,
            'most_watch_movies':list_movie
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@api_view(['POST'])
def recent_subscriber_dashboard(request):
    if (request.method == "POST"):
        
        recent_subscribe = models.Transaction.objects.order_by('-id')[:5]
        print(recent_subscribe)
        serializer = TransactionSerializer(recent_subscribe, many=True)
        
        data = []
        if serializer.data:
            data = serializer.data

        res = {
            'statuscode' : 200,
            "status":"Success",
            'recently_subscriber':data        
        }
        return Response(res)



@csrf_exempt
def most_watch_tv_show_dashboard(request):
    if (request.method == "POST"):
        id = request.POST['id']
        get_role = models.UserDetail.objects.filter(id = id).values_list('userType_id', flat=True)[0]
        get_roleName = models.Role.objects.filter(id = get_role).values_list('roleName', flat=True)[0]
        print(get_roleName)
        list_sum_time = []
        
        get_series = models.Series.objects.all().values_list('id', flat= True)
        for series in get_series:
            series_list= []

            series_dict= {}
            series_view =[]
            sum_time= 0
            get_episode = models.Episode.objects.filter(series_name_id = series).values_list('id', flat= True)
            
            for episode in get_episode:
                series_list.append(episode)
                get_views = models.Episode.objects.filter(id = episode).values_list('episodeViews', flat=True)[0]
                series_view.append(get_views)
                get_watch_hours = models.WatchHours.objects.filter(episode_id = episode).values_list('watch_hours', flat= True)
                # print(get_watch_hours, 'het_watch')
                for hours in get_watch_hours:
                    split_data = hours.split(' ')
                    hour = ((split_data[0])[:-1])
                    minute = ((split_data[1])[:-1])
                    second = ((split_data[2])[:-1])

                    get_time_second = int(hour) * 3600 + int(minute) * 60 + int(second)
                   
                    sum_time += get_time_second


            total_view = sum(series_view)
            data_tuple = {'series':series, 'sum_time':sum_time, 'total_view':total_view}
            list_sum_time.append(data_tuple)
     
            value = list_sum_time
            sort_value = value.sort(key=lambda x: x.get('sum_time') , reverse=True)
        value = value
        list_series_data = []
        data_watch = {}
        for data_series in value:
            series_data = data_series['series']
            time_data = data_series['sum_time']
            total_view = data_series['total_view']

            hours = time_data // 3600
            time_data %= 3600
            minutes = time_data // 60
            time_data %= 60
            time = (hours, minutes, time_data)
            
            watch_hours_data_check = str(time[0])+'h '+str(time[1])+'m '+str(time[2])+'s'
            
        
            most_watch_tvshow = models.Series.objects.get(id =series_data)
            serializer_most_watch = SeriesSerializer(most_watch_tvshow)
            data_watch = serializer_most_watch.data 
            data_watch.update({'watch_hours':watch_hours_data_check, 'total_view':total_view})
            list_series_data.append(data_watch)
        

        # data_watch = []
        # if serializer_most_watch.data:
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            # 'recently_added_data':list_series_data,
            'most_watch_tv_shows':list_series_data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    

@csrf_exempt
def customer_list(request):
    if (request.method == "POST"):
        get_id_customer = models.Role.objects.filter(roleName = 'Customer').values_list('id', flat=False)
        for get_id in get_id_customer:
            for customer_id in get_id:
                customer_id = customer_id

        try:
            user_list = models.UserDetail.objects.filter(userType_id = customer_id).order_by('-id')
            serializer = UserDetailSerializer(user_list, many = True)

            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.UserRight.DoesNotExist:
            msg = {'Message': 'Profile Details not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def customer_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        get_id_customer = models.Role.objects.filter(roleName = 'Customer').values_list('id', flat=False)
        for get_id in get_id_customer:
            for customer_id in get_id:
                customer_id = customer_id

        try:    
            customer = models.UserDetail.objects.get(id = id, userType_id = customer_id)
            serializer = UserDetailSerializer(customer)

            profile = models.Profile.objects.filter(user_id = id)
            serializer_profile = ProfileSerializer(profile, many=True)

            list_transaction = []
            transactions = models.Transaction.objects.filter(user_id = id, transaction_type = 'SVOD')
            for transaction in transactions:
                expiry_date = models.Subscription_status.objects.filter(transaction_id = transaction.id).values_list('expiry_date', flat=True)[0]
                serializer_transaction = TransactionsSerializer(transaction)
                data = serializer_transaction.data
                data.update({'expiry_date':expiry_date})
                list_transaction.append(data)

            subscription_status = models.Subscription_status.objects.filter(user_id = id)
            
            serializer_subscription = SubscriptionStatusSerializer(subscription_status, many=True)
            # print(serializer_subscription.data)
            
            download_count = models.downloadHistory.objects.filter(user_id = id).count()
            download = models.downloadHistory.objects.filter(user_id = id)
            serializer_download = DownloadHistorySerializer(download, many=True)

            get_email = models.UserDetail.objects.filter(id = id).values_list('email', flat=True)[0]
            watch_count = models.userWatchedHistory.objects.filter(user = get_email).count()

            # get_email = models.UserDetail.objects.filter(id= user_id).values_list('email', flat = True)[0]
            watch_history = models.userWatchedHistory.objects.filter(user = get_email).order_by('id')
            # subscription = models.userWatchedHistory.objects.all()

            serializer_watch_history = userWatchedHistorySerializer(watch_history, many=True)
            
            rental_movie_count = models.rentalMovie.objects.filter(user_id = id).count()
            rental_movie = models.rentalMovie.objects.filter(user_id = id)
            serializer_rental_movie = rentalMovieSerializer(rental_movie, many=True)
  
            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data,
                'profile': serializer_profile.data,
                'transaction_history':list_transaction,
                'download':serializer_download.data,
                'download_count':download_count,
                'watch_count':watch_count,
                'movie_watch_list':serializer_watch_history.data,
                'rental_movie_count':rental_movie_count,
                'rental_movie_list':serializer_rental_movie.data

                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.UserDetail.DoesNotExist:
            msg = {'Message': 'Customer not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def customer_delete(request):
    id = request.POST['id']
    
    if id is not None:
        try:
            customer = models.UserDetail.objects.get(id = id)
            customer.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'User Deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.UserDetail.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


# @api_view(['POST'])
# def all_module_details(request):
#     if (request.method == "POST"):
        
#         module = models.ModuleRights.objects.all()
#         serializer = ModuleRightsSerializer(module, many=True)
#         data = []
#         if serializer.data:
#             data = serializer.data
        
#         res = {
#             'statuscode' : 200,
#             "status":"Success",
#             'data':data
#             }
#         return Response(res)

# @api_view(['POST'])
# def all_module_listing(request):
#     if (request.method == "POST"):
        
#         module = models.ModuleRights.objects.all()
#         serializer = ModuleSerializer(module, many=True)
#         data = []
#         if serializer.data:
#             data = serializer.data
        
#         res = {
#             'statuscode' : 200,
#             "status":"Success",
#             'data':data
#             }
#         return Response(res)



@csrf_exempt
def search(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    user_id = python_data.get('user_id')
    search = python_data.get('search')
    check_user = models.UserDetail.objects.filter(id = user_id).count()
    if check_user != 0:
        movie_result = models.Movie.objects.filter(movie_name__icontains=search)
        series_result = models.Series.objects.filter(series_name__icontains=search)
        list_of_data = []
        serializer_movie = MovieSerializer(movie_result, many=True)
        serializer_series = SeriesSerializer(series_result, many=True)
        
        data = serializer_movie.data + serializer_series.data
        
        response_data = {
            "statuscode":200,
            "status":"Success",
            'data': data
            # 'series': serializer_series.data
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        response_data = {
            'message': 'No user Found.'
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def user_status_update(request):
    id = request.POST['id']
    status = request.POST['status']
    python_data = {'id':id, 'status':status}
    try:
        user = models.UserDetail.objects.get(id = id)
        user.id = python_data.get('id', user.id)
        user.status = python_data.get('status', user.status)  
        user.save() 
        if python_data.get('status') == 'Inactive':
            res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Customer Inactivated successfully.',                
                    }
        if python_data.get('status') == 'Active':
            res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'Message' : 'Customer Activated successfully.',                
                    }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
        
        
    except models.Subscription.DoesNotExist:
        msg = {'Message': 'Data not found'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def transaction_create(request):
    if request.method == 'POST':
        # TVOD- rental , SVOD
        print(request.body)
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        print(python_data)
        user = python_data.get('user')
        email = python_data.get('email')
        mobile_no = python_data.get('mobile_no')
        location = python_data.get('location')
        plan = python_data.get('plan', None)###SVOD
        if plan == '':
            plan = None
        
        gateway = python_data.get('gateway', None)
        if gateway == '':
            gateway = None

        payment_amount = python_data.get('payment_amount', None)
        if payment_amount == '':
            payment_amount = None

        payment_method = python_data.get('payment_method', None)
        if payment_method == '':
            payment_method = None

        payment_id = python_data.get('payment_id',None)
        device_type = python_data.get('device_type')
        if device_type == '':
            device_type = None
        
        
        device_id = python_data.get('device_id')
        if device_id == '':
            device_id = None
        
        movie = python_data.get('movie', None)## TVOD
        if movie == '':
            movie = None
        
        series = python_data.get('series', None)## TVOD
        if series == '':
            series = None
        
        transaction_type = python_data.get('transaction_type')

        
        if payment_id == '' or payment_id == None:
            status = 'Failed'
            payment_id = None
        else:
            status = 'Success'

        now = datetime.now()
        current_date = now.strftime('%Y-%m-%d')

        dictionary_data = {'user':user, 'email':email, 'mobile_no':mobile_no, 'gateway':gateway, 'payment_amount':float(payment_amount),\
            'payment_method':payment_method,'payment_id':payment_id, 'device_type':device_type, 'transaction_type':transaction_type,\
            'date':current_date, 'status':status, 'location':location, 'device_id':device_id}

        if transaction_type.lower() == 'tvod':
            dictionary_data.update({'movie':movie, 'series':series})
        
        if transaction_type.lower() == 'svod':
            dictionary_data.update({'plan':plan})
        
        serializer = TransactionSerializer(data= dictionary_data)
        if serializer.is_valid():
            serializer.save()

            get_transaction_id = models.Transaction.objects.filter(email = email,payment_id = payment_id, status = status).values_list('id', flat=True)[0]
            
            
            if transaction_type.lower() == 'svod':
                user_details = models.UserDetail.objects.get(id = user)
                user_details.subscription_id = dictionary_data.get('plan', user_details.subscription_id)
                user_details.lastRenewedON = current_date
                user_details.save()

            if transaction_type.lower() == 'svod':
                get_days = models.Subscription.objects.filter(id = plan).values_list('no_of_days', flat = True)[0]
                # print(get_days, '132564')
                expiry_date = now + timedelta(days = get_days)
                subscribe_status = models.Subscription_status.objects.create(
                    user_id = user,
                    subscribe_plan_id = plan,
                    expiry_date = expiry_date,
                    subscription_type = 'SVOD',
                    transaction_id = get_transaction_id
                ).save()

            if transaction_type.lower() == 'tvod':
                if series == None:
                    movie_name = models.Movie.objects.filter(id = movie).values_list('movie_name', flat = True)[0]
                    get_days = models.Movie.objects.filter(id = movie).values_list('available_for_days', flat = True)[0]
                    # print(get_days, '132564')
                    expiry_date = now + timedelta(days = int(get_days))
                    subscribe_status = models.Subscription_status.objects.create(
                        user_id = user,
                        movie_id = movie,
                        expiry_date = expiry_date,
                        subscription_type = 'TVOD',
                        transaction_id = get_transaction_id
                    ).save()
                    rental_movie = models.rentalMovie.objects.create(
                        user_id = user,
                        name = movie_name,
                        device_id = device_id,
                        device_name = device_type,
                        location = location
                    ).save()


            res = {
                'Message' : 'Transaction Complete Successfully', 
                'statuscode' : 200, 
                'status' : "Success", 
                'data':serializer.data
                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
        res = {'Message' : 'Data is not Valid.', 'Error': serializer.errors }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@api_view(['POST'])
def all_successfull_transaction(request):
    if (request.method == "POST"):
        
        success = models.Transaction.objects.all().order_by('-id')
        serializer = TransactionSerializer(success, many=True)
        success_data = []
        if serializer.data:
            success_data = serializer.data

        total_amount_list = []
        total = models.Transaction.objects.all().values_list('payment_amount', flat=True)
        for amount in total:
            total_amount_list.append(float(amount))
        total_amount = sum(total_amount_list)

        
        total_tvod_list = []
        total_tvod = models.Transaction.objects.filter(transaction_type ='TVOD').values_list('payment_amount', flat=True)
        for tvod_amount in total_tvod:
            total_tvod_list.append(float(tvod_amount))
        total_tvod_amount = sum(total_tvod_list)

        total_svod_list = []
        total_svod = models.Transaction.objects.filter(transaction_type ='SVOD').values_list('payment_amount', flat=True)
        for svod_amount in total_svod:
            total_svod_list.append(float(svod_amount))
        total_svod_amount = sum(total_svod_list)

        failed = models.Transaction.objects.filter(status__icontains = 'Failed')
        serializer = TransactionSerializer(failed, many=True)
        failed_data = []
        if serializer.data:
            failed_data = serializer.data
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':success_data,
            'total_amout':total_amount,
            'total_tvod_amount':total_tvod_amount,
            'total_svod_amount':total_svod_amount,
            'failed':failed_data,

            }
        return Response(res)

@api_view(['POST'])
def all_failed_transaction(request):
    if (request.method == "POST"):
        
        success = models.Transaction.objects.filter(status__icontains = 'Failed')
        serializer = TransactionSerializer(success, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        return Response(res)


@api_view(['POST'])
def all_watch_hours_list(request):
    if (request.method == "POST"):
        
        watch_hours = models.WatchHours.objects.filter(views__gte = 1).order_by('-id')
        serializer = WatchHoursSerializer(watch_hours, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        return Response(res)


@csrf_exempt
def watch_hours_update(request):
    name = request.POST['name']
    watching_hours = request.POST.get('watch_hours', 0)
    if watching_hours == '':
        watching_hours = 0

    no_of_download = request.POST.get('no_of_download',0)
    if no_of_download == '':
        no_of_download = 0

    watch_hours_get = models.WatchHours.objects.filter(name = name).values_list('watch_hours', flat= True)
    for hours in watch_hours_get:
        hours = hours
    
    split_data = hours.split(' ')
    hour = ((split_data[0])[:-1])
    minute = ((split_data[1])[:-1])
    second = ((split_data[2])[:-1])

    get_time_second = int(hour) * 3600 + int(minute) * 60 + int(second)
    h, m, s = watching_hours.split(':')
    get_time = int(h) * 3600 + int(m) * 60 + int(s)
    

    
    seconds = get_time_second + get_time
    hours = seconds // 3600
    seconds %= 3600
    minutes = seconds // 60
    seconds %= 60
    time = (hours, minutes, seconds)
    
    watch_hours_data = str(time[0])+'h '+str(time[1])+'m '+str(time[2])+'s'
    


    no_of_download_get = models.WatchHours.objects.filter(name = name).values_list('no_of_download', flat= True)    
    for download in no_of_download_get:
        download = download
        
    add_download = int(no_of_download) + int(download) 

    watch_hours = models.WatchHours.objects.get(name = name)
    # watch_hours.id = python_data.get('id', watch_hours.id)
    watch_hours.watch_hours = watch_hours_data
    watch_hours.no_of_download = add_download
    watch_hours.save()

    response_data = {
        "statuscode":200,
        "status":"Success",
        'message': 'Data added successfully.'
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def complaint_create(request):
    user = request.POST['user']
    complaint_type = request.POST['complaint_type']
    name = request.POST['name']
    
    email = request.POST['email']
    mobileNumber = request.POST['mobileNumber']
    description = request.POST['description']
    try:
        image = request.FILES['image']
    except:
        image = None
    # status = request.POST['status']
    print(image, 'Cheril Api is working')

        
    complaint = models.Complaint.objects.create(
        user_id = user,
        complaint_type = complaint_type,
        name = name,
        email = email,
        mobileNumber = mobileNumber,
        description = description,
        image = image
    ).save();

    latest_id = models.Complaint.objects.latest('id').id
    get_image = models.Complaint.objects.filter(id=latest_id).values_list('image', flat=True)[0]
    print(image)

    if get_image != "":
        description_mail = request.POST['description']
        if description_mail == "":
            description_mail = ' - '
        
        complaint_id_generate = 'LB' + str(latest_id)
        complaint = models.Complaint.objects.get(id = latest_id)
        complaint.complaint_id = complaint_id_generate
        complaint.save()
        htmlgen = ("<html><body><div><p>Thank you for Register a complaint for the issue you are facing. Your complaint has been received, \
                        and our team is already working diligently to investigate the matter thoroughly. </p></div><br /><div><h3>Below are your complaint details.</h3></div> \
                        <div><p>Name : "+ name +"</p>\
                            <p>Email : "+ email +" </p>\
                            <p>Mobile No : "+ mobileNumber +" </p>\
                            <p>Complaint Type : "+ complaint_type +" </p>\
                            <p>Complaint ID : "+ complaint_id_generate +"</p>\
                            <p>Description : "+ description_mail +" </p>\
                            <p>Image : </p><img src='https://api.tygonseries.com/"+get_image+"' alt='tygon'/>\
                            </div><br/>\
                        <div><p>Thank you for bringing this matter to our attention. We value your feedback and will do our utmost to regain your trust in our brand.</p></div><br>\
                        <div><p>From, </p><img src='https://admin.tygonseries.com/static/media/top_corner_logo.ebff0fa09f629ec1da85.png' alt='tygon' height='40px'/></div></body></html>")

        # send_mail('Thank You For Complaint','password','setting.EMAIL_HOST_USER',[email], fail_silently=False, html_message=htmlgen)
        send_mail('Complaint '+ (complaint_id_generate) + ' - Tygon','password','setting.EMAIL_HOST_USER',[email], fail_silently=False, html_message=htmlgen)

        response_data = {
            "statuscode":200,
            "status":"Success",
            'message': 'Complaint sent successfully.'
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')

    else:
        description_mail = request.POST['description']
        if description_mail == "":
            description_mail = ' - '
        
        complaint_id_generate = 'LB' + str(latest_id)
        complaint = models.Complaint.objects.get(id = latest_id)
        complaint.complaint_id = complaint_id_generate
        complaint.save()
        htmlgen = ("<html><body><div><p>Thank you for Register a complaint for the issue you are facing. Your complaint has been received, \
                        and our team is already working diligently to investigate the matter thoroughly. </p></div><br /><div><h3>Below are your complaint details.</h3></div> \
                        <div><p>Name : "+ name +"</p>\
                            <p>Email : "+ email +" </p>\
                            <p>Mobile No : "+ mobileNumber +" </p>\
                            <p>Complaint Type : "+ complaint_type +" </p>\
                            <p>Complaint ID : "+ complaint_id_generate +"</p>\
                            <p>Description : "+ description_mail +" </p>\
                            </div><br/>\
                        <div><p>Thank you for bringing this matter to our attention. We value your feedback and will do our utmost to regain your trust in our brand.</p></div><br>\
                        <div><p>From, </p><img src='https://admin.tygonseries.com/static/media/top_corner_logo.ebff0fa09f629ec1da85.png' alt='tygon' height='40px'/></div></body></html>")

        # send_mail('Thank You For Complaint','password','setting.EMAIL_HOST_USER',[email], fail_silently=False, html_message=htmlgen)
        send_mail('Complaint '+ (complaint_id_generate) + ' - Tygon','password','setting.EMAIL_HOST_USER',[email], fail_silently=False, html_message=htmlgen)

        response_data = {
            "statuscode":200,
            "status":"Success",
            'message': 'Complaint sent successfully.'
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_complaint_list(request):
    if (request.method == "POST"):
        complaint = models.Complaint.objects.all().order_by('-id')
        serializer = ComplaintSerializer(complaint, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data
            }
        return Response(res)

@csrf_exempt
def complaint_status_update(request):
    id = request.POST['id']
    # status = request.POST['status']
    python_data = {'status':'Close'}
    get_email = models.Complaint.objects.filter(id = id).values_list('email', flat=True)[0]
    get_complaint_id = models.Complaint.objects.filter(id = id).values_list('complaint_id', flat=True)[0]
    
    now = datetime.now()
    current_date = now.strftime("%d-%m-%Y")

    complaint = models.Complaint.objects.get(id = id)
    complaint.status = python_data.get('status', complaint.status)
    complaint.closed_at = now.strftime("%Y-%m-%d")
    
    complaint.save()

    
    user = complaint.user_id
    customer = [user]        
    notification_title =  'complaint resolved'
    description =  'Your complaint is resolved on the ' +  current_date

    python_data = {'customers':customer, 'notification_title':notification_title, 'description':description}
    
    serializer = NotificationSerializer(data= python_data)
    if serializer.is_valid():
        print(True)
        serializer.save()

    htmlgen = ("<html><body><div><p>We are writing to inform you that your recent complaint <b>"+ get_complaint_id + "</b> has been successfully resolved, and we sincerely apologize for any inconvenience you may have experienced during this process.\
                </p></div><div><p>At Tygon Series, we strive to provide exceptional customer service and take all feedback seriously.  We understand that dealing with a complaint can be frustrating, and we thank you for your patience \
                 and understanding throughout the process. Your feedback has been instrumental in helping us identify areas for improvement and ensuring that similar issues do not occur in the future.</p></div><div><p>If you have any further questions \
                or concerns related to this matter or any other aspect of our services, please do not hesitate to contact our customer support team at </p><p>+91  9446753374 | tygonott@gmail.com</p><p> We are here to assist you and provide the best possible\
                 assistance.</p></div><div><p>Thank you for being a valued customer.</p></div><br/><div><p>Best regards,</p><p>Tygon Series  </p><img src='https://admin.tygonseries.com/static/media/top_corner_logo.ebff0fa09f629ec1da85.png' \
                alt='tygon' height='40px' /></div></body></html>")

    
    send_mail('Resolution of Your Complaint - Tygon Series','password','setting.EMAIL_HOST_USER',[get_email], fail_silently=False, html_message=htmlgen)

    response_data = {
        "statuscode":200,
        "status":"Success",
        'Message': 'Complaint is Close now.'
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def monthly_revenue(request):
    if (request.method == "POST"):
        year = request.POST['year']
        total_android = 0
        total_ios = 0
        
        # now = datetime.now()
        # current_year = now.strftime("%Y")
        jan_start, jan_end = (year + '-01-01', year + '-01-31')
        feb_start, feb_end = (year + '-02-01', year + '-02-28')
        march_start, march_end = (year + '-03-01', year + '-03-31')
        april_start, april_end = (year + '-04-01', year + '-04-30')
        may_start, may_end = (year + '-05-01', year + '-05-31')
        june_start, june_end = (year + '-06-01', year + '-06-30')
        july_start, july_end = (year + '-07-01', year + '-07-31')
        august_start, august_end = (year + '-08-01', year + '-08-31')
        sept_start, sept_end = (year + '-09-01', year + '-09-30')
        oct_start, oct_end = (year + '-10-01', year + '-10-31')
        nov_start, nov_end = (year + '-11-01', year + '-11-30')
        dec_start, dec_end = (year + '-12-01', year + '-12-31')
        
        jan_month_revenue = models.Transaction.objects.filter(created_at__gte = jan_start, created_at__lte=jan_end).values_list('payment_amount', flat= True)
        list_jan = []
        for jan in jan_month_revenue:
            jan = float(jan)
            list_jan.append(jan)
        
        feb_month_revenue = models.Transaction.objects.filter(created_at__gte = feb_start, created_at__lte=feb_end).values_list('payment_amount', flat= True)
        list_feb = []
        for feb in feb_month_revenue:
            feb = float(feb)
            list_feb.append(feb)
        
        march_month_revenue = models.Transaction.objects.filter(created_at__gte = march_start, created_at__lte=march_end).values_list('payment_amount', flat= True)
        list_march = []
        for march in march_month_revenue:
            march = float(march)
            list_march.append(march)
        
        april_month_revenue = models.Transaction.objects.filter(created_at__gte = april_start, created_at__lte=april_end).values_list('payment_amount', flat= True)
        list_april = []
        for april in april_month_revenue:
            april = float(april)
            list_april.append(april)

        may_month_revenue = models.Transaction.objects.filter(created_at__gte = may_start, created_at__lte=may_end).values_list('payment_amount', flat= True)
        list_may = []
        for may in may_month_revenue:
            may = float(may)
            list_may.append(may)

        june_month_revenue = models.Transaction.objects.filter(created_at__gte = june_start, created_at__lte=june_end).values_list('payment_amount', flat= True)
        list_june = []
        for june in june_month_revenue:
            june = float(june)
            list_june.append(june)

        july_month_revenue = models.Transaction.objects.filter(created_at__gte = july_start, created_at__lte=july_end).values_list('payment_amount', flat= True)
        list_july = []
        for july in july_month_revenue:
            july = float(july)
            list_july.append(july)
        
        august_month_revenue = models.Transaction.objects.filter(created_at__gte = august_start, created_at__lte=august_end).values_list('payment_amount', flat= True)
        list_august = []
        for august in august_month_revenue:
            august = float(august)
            list_august.append(august)
        
        sept_month_revenue = models.Transaction.objects.filter(created_at__gte = sept_start, created_at__lte=sept_end).values_list('payment_amount', flat= True)
        list_sept = []
        for sept in sept_month_revenue:
            sept = float(sept)
            list_sept.append(sept)
        
        oct_month_revenue = models.Transaction.objects.filter(created_at__gte = oct_start, created_at__lte=oct_end).values_list('payment_amount', flat= True)
        list_oct = []
        for oct in oct_month_revenue:
            oct = float(oct)
            list_oct.append(oct)
        
        nov_month_revenue = models.Transaction.objects.filter(created_at__gte = nov_start, created_at__lte=nov_end).values_list('payment_amount', flat= True)
        list_nov = []
        for nov in nov_month_revenue:
            nov = float(nov)
            list_nov.append(nov)
        
        dec_month_revenue = models.Transaction.objects.filter(created_at__gte = dec_start, created_at__lte=dec_end).values_list('payment_amount', flat= True)
        list_dec = []
        for dec in dec_month_revenue:
            dec = float(dec)
            list_dec.append(dec)
        
        data = [sum(list_jan), sum(list_feb), sum(list_march), sum(list_april), sum(list_may), sum(list_june), sum(list_july), sum(list_august), sum(list_sept), sum(list_oct), sum(list_nov), sum(list_dec)]
        total_amount_yearly = sum(data)
        res = {
            'statuscode' : 200,
            "status":"Success",
            'monthly_revenue' : data,
            'Total_yearly_amount': total_amount_yearly
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def tvod_revenue(request):
    if (request.method == "POST"):
        year = request.POST['year']
        total_android = 0
        total_ios = 0
        
        # now = datetime.now()
        # current_year = now.strftime("%Y")
        jan_start, jan_end = (year + '-01-01', year + '-01-31')
        feb_start, feb_end = (year + '-02-01', year + '-02-28')
        march_start, march_end = (year + '-03-01', year + '-03-31')
        april_start, april_end = (year + '-04-01', year + '-04-30')
        may_start, may_end = (year + '-05-01', year + '-05-31')
        june_start, june_end = (year + '-06-01', year + '-06-30')
        july_start, july_end = (year + '-07-01', year + '-07-31')
        august_start, august_end = (year + '-08-01', year + '-08-31')
        sept_start, sept_end = (year + '-09-01', year + '-09-30')
        oct_start, oct_end = (year + '-10-01', year + '-10-31')
        nov_start, nov_end = (year + '-11-01', year + '-11-30')
        dec_start, dec_end = (year + '-12-01', year + '-12-31')
        
        jan_month_revenue = models.Transaction.objects.filter(created_at__gte = jan_start, created_at__lte=jan_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_jan = []
        for jan in jan_month_revenue:
            jan = float(jan)
            list_jan.append(jan)
        
        feb_month_revenue = models.Transaction.objects.filter(created_at__gte = feb_start, created_at__lte=feb_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_feb = []
        for feb in feb_month_revenue:
            feb = float(feb)
            list_feb.append(feb)
        
        march_month_revenue = models.Transaction.objects.filter(created_at__gte = march_start, created_at__lte=march_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_march = []
        for march in march_month_revenue:
            march = float(march)
            list_march.append(march)
        
        april_month_revenue = models.Transaction.objects.filter(created_at__gte = april_start, created_at__lte=april_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_april = []
        for april in april_month_revenue:
            april = float(april)
            list_april.append(april)

        may_month_revenue = models.Transaction.objects.filter(created_at__gte = may_start, created_at__lte=may_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_may = []
        for may in may_month_revenue:
            may = float(may)
            list_may.append(may)

        june_month_revenue = models.Transaction.objects.filter(created_at__gte = june_start, created_at__lte=june_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_june = []
        for june in june_month_revenue:
            june = float(june)
            list_june.append(june)

        july_month_revenue = models.Transaction.objects.filter(created_at__gte = july_start, created_at__lte=july_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_july = []
        for july in july_month_revenue:
            july = float(july)
            list_july.append(july)
        
        august_month_revenue = models.Transaction.objects.filter(created_at__gte = august_start, created_at__lte=august_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_august = []
        for august in august_month_revenue:
            august = float(august)
            list_august.append(august)
        
        sept_month_revenue = models.Transaction.objects.filter(created_at__gte = sept_start, created_at__lte=sept_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_sept = []
        for sept in sept_month_revenue:
            sept = float(sept)
            list_sept.append(sept)
        
        oct_month_revenue = models.Transaction.objects.filter(created_at__gte = oct_start, created_at__lte=oct_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_oct = []
        for oct in oct_month_revenue:
            oct = float(oct)
            list_oct.append(oct)
        
        nov_month_revenue = models.Transaction.objects.filter(created_at__gte = nov_start, created_at__lte=nov_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_nov = []
        for nov in nov_month_revenue:
            nov = float(nov)
            list_nov.append(nov)
        
        dec_month_revenue = models.Transaction.objects.filter(created_at__gte = dec_start, created_at__lte=dec_end, transaction_type__iexact='tvod').values_list('payment_amount', flat= True)
        list_dec = []
        for dec in dec_month_revenue:
            dec = float(dec)
            list_dec.append(dec)
        
        data = [sum(list_jan), sum(list_feb), sum(list_march), sum(list_april), sum(list_may), sum(list_june), sum(list_july), sum(list_august), sum(list_sept), sum(list_oct), sum(list_nov), sum(list_dec)]
        total_amount_yearly = sum(data)
        print(total_amount_yearly, 'total_amount_yearly')
        res = {
            'statuscode' : 200,
            "status":"Success",
            'monthly_revenue' : data,
            'TVOD_revenue': total_amount_yearly
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def total_subscribe_user(request):
    if (request.method == "POST"):
        
        get_subscribe_plan = models.Subscription.objects.filter(status = 'Active')
        
        dict_subscription ={}
        count = []
        data_of_dictionary =[]
        for plan in get_subscribe_plan:
            count_subscribe_user = models.Transaction.objects.filter(plan_id = plan.id).count()
            data_of_dictionary.append({"name": plan.plan_name, "data": int(count_subscribe_user)})
            
            
            count.append(int(count_subscribe_user))
        count = sum(count)
       
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':data_of_dictionary,
            'total_users':count
            }
        return Response(res)


@csrf_exempt
def about_us_update(request):
    
    id = request.POST['id']
    print(id)
    python_data={}
    # image 
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})
    print(python_data)
    
    about_us = models.AboutUs.objects.get(id = id)
    
    about_us.id = python_data.get('id', about_us.id)
    about_us.email = python_data.get('email', about_us.email)
    about_us.mobileNumber = python_data.get('mobileNumber', about_us.mobileNumber)
    about_us.description = python_data.get('description', about_us.description)
    about_us.facebook_url = python_data.get('facebook_url', about_us.facebook_url)
    about_us.linkedln_url = python_data.get('linkedln_url', about_us.linkedln_url)
    about_us.youtube_url = python_data.get('youtube_url', about_us.youtube_url)
    about_us.instagram_url = python_data.get('instagram_url', about_us.instagram_url)
    
    about_us.save()
       
    response_data = {
        "statuscode":200,
        "status":"Success",
        'Message': 'About Us Updated Successfully.',
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def privacy_policy_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.POST.items():
        python_data.update({i:j})

    
    privacy_policy = models.PrivacyPolicy.objects.get(id = id)
    
    privacy_policy.id = python_data.get('id', privacy_policy.id)
    # privacy_policy.user = python_data.get('user', privacy_policy.user)
    privacy_policy.description = python_data.get('description', privacy_policy.description) 
    privacy_policy.save()
       
    response_data = {
        "statuscode":200,
        "status":"Success",
        'Message': 'Privacy Policy Updated Successfully.',
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def terms_and_conditions_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.POST.items():
        python_data.update({i:j})

    
    terms_and_conditions = models.TermsAndCondition.objects.get(id = id)
    
    terms_and_conditions.id = python_data.get('id', terms_and_conditions.id)
    # terms_and_conditions.user = python_data.get('user', terms_and_conditions.user)
    terms_and_conditions.description = python_data.get('description', terms_and_conditions.description) 
    terms_and_conditions.save()
       
    response_data = {
        "statuscode":200,
        "status":"Success",
        'Message': 'Terms & Conditions Updated Successfully.',
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def refund_policy_update(request):
    id = request.POST['id']
    python_data={}
    for i,j in request.POST.items():
        python_data.update({i:j})

    
    refund_policy = models.RefundPolicy.objects.get(id = id)
    
    refund_policy.id = python_data.get('id', refund_policy.id)
    # refund_policy.user = python_data.get('user', refund_policy.user)
    refund_policy.description = python_data.get('description', refund_policy.description) 
    refund_policy.save()
       
    response_data = {
        "statuscode":200,
        "status":"Success",
        'Message': 'Refund Policy Updated Successfully.',
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def download(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    user = python_data.get('user')
    profile = python_data.get('profile')
    movie = python_data.get('movie', None)
    series = python_data.get('series', None)
    episode = python_data.get('episode', None)
    category_type = python_data.get('category_type')
    device_name = python_data.get('device_name')
    location = python_data.get('location')

    if category_type.lower() == 'movie':
        check_download = models.download.objects.filter(user_id = user, profile_id = profile, movie_id = movie).count()
        if check_download == 0:
            download = models.download.objects.create(
                user_id = user,
                profile_id = profile, 
                movie_id = movie,
                device_name = device_name,
                location = location
            )
            download.save()

            download_history = models.downloadHistory.objects.create(
                user_id = user,
                profile_id = profile, 
                movie_id = movie,
                device_name = device_name,
                location = location
            )
            download_history.save()

            res = {
                'statuscode' : 200, 
                'status' : "Success",
                'Message' : 'Movie Download Successfully', 

                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {
                "statuscode":406,
                "status":"Error",
                'Message' : 'Movie Already Downloaded in Your System.'
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

    if category_type.lower() == 'series':
        check_download = models.download.objects.filter(user_id = user, profile_id = profile, series_id = series, episode_id = episode).count()
        if check_download == 0:
            download = models.download.objects.create(
                user_id = user,
                profile_id = profile, 
                series_id = series,
                episode_id = episode,
                device_name = device_name,
                location = location
            )
            download.save()

            download_history = models.downloadHistory.objects.create(
                user_id = user,
                profile_id = profile, 
                series_id = series,
                episode_id = episode,
                device_name = device_name,
                location = location
            )
            download_history.save()

            res = {
                'statuscode' : 200, 
                'status' : "Success",
                'Message' : 'Episode Download Successfully', 

                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {
                "statuscode":406,
                "status":"Error",
                'Message' : 'Episode Already Downloaded in Your System.'
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def delete_download(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    id = python_data.get('id', None)
    
    if id is not None:
        try:
            download = models.download.objects.get(id = id)
            download.delete()
            res = {
                'statuscode' : 200,
                "status":"Success",
                'Message' : 'Download Deleted successfully.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.download.DoesNotExist:    
            res = {'Message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def user_watched_history(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    print(python_data)
    user = python_data.get('user', None)
    user_profile = python_data.get('user_profile', None)
    device_name = python_data.get('device_name', None)
    location = python_data.get('location', None)
    category_type = python_data.get('category_type', None)
    movie = python_data.get('movie', None)
    print(movie, 'Cheril')
    series = python_data.get('series', None)
    episode = python_data.get('episode', None)
    user_email = models.UserDetail.objects.filter(id = user).values_list('email', flat=True)[0]
    user_profile_name = models.Profile.objects.filter(id = user_profile).values_list('profileName', flat=True)[0]

    now = datetime.now()
    current_time = now.strftime("%Y-%m-%d %H:%M:%S")
    
    watch_hours = python_data.get('watch_hours', None)
    h, m, s = watch_hours.split(':')

    watch_hours_data = str(h)+'h '+str(m)+'m '+str(s)+'s'
    
    if category_type == 'Movie':
        movie_name = models.Movie.objects.filter(id = movie).values_list('movie_name', flat=True)[0]

        check_user_watch_details = models.userWatchedHistory.objects.filter(user = user_email, watch_by = user_profile_name, name = movie_name).count()
        if check_user_watch_details == 0:
            

            user_watched_history = models.userWatchedHistory.objects.create(
                user = user_email, 
                name = movie_name,
                watch_hours = watch_hours_data,
                last_watch_on = current_time,
                watch_by = user_profile_name, 
                device_name = device_name, 
                location = location    
            )
            user_watched_history.save()
            get_movie_view = models.Movie.objects.filter(id = movie).values_list('movieViews', flat = True)[0]

            add_view = int(get_movie_view) + 1
            movie_update = models.Movie.objects.get(id = movie)
            movie_update.movieViews = add_view
            movie_update.save()

            get_movie_view_watchhours = models.WatchHours.objects.filter(movie_id = movie).values_list('views', flat = True)[0]
            add_view_watchhours = int(get_movie_view_watchhours) + 1
            movie_watch_hours_update = models.WatchHours.objects.get(movie_id = movie)
            movie_watch_hours_update.movieViews = add_view_watchhours
            movie_watch_hours_update.save()


            res = {
                'statuscode' : 200, 
                'status' : "Success", 
                'Message' : 'User Watch hours created.'
            }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        elif check_user_watch_details == 1:
            get_id = models.userWatchedHistory.objects.filter(user = user_email, watch_by = user_profile_name, name = movie_name).values_list('id', flat=True)[0]    
            user_watched_history = models.userWatchedHistory.objects.get(id = get_id)
            user_watched_history.id = python_data.get('id', user_watched_history.id)
            user_watched_history.watch_hours = watch_hours_data
            user_watched_history.last_watch_on = current_time
            user_watched_history.save()
            

            res = {
                'statuscode' : 200, 
                'status' : "Success", 
                'Message' : 'User Watch hours Updated.'
            }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

    elif category_type == 'Series':
        series_name = models.Series.objects.filter(id = series).values_list('series_name', flat=True)[0]
        episode_name = models.Episode.objects.filter(id = episode).values_list('episode_title', flat=True)[0]
        name = series_name + ' ( ' + episode_name + ' )'
        check_user_watch_details = models.userWatchedHistory.objects.filter(user = user_email, watch_by = user_profile_name, name = name).count()
        
        if check_user_watch_details == 0:
            user_watched_history = models.userWatchedHistory.objects.create(
                user = user_email, 
                name = name,
                watch_hours = watch_hours_data,
                last_watch_on = current_time,
                watch_by = user_profile_name, 
                device_name = device_name, 
                location = location, 
                
            )
            user_watched_history.save()

            get_episode_view = models.Episode.objects.filter(id = episode).values_list('episodeViews', flat = True)[0]
            add_view = int(get_episode_view) + 1
            episode_update = models.Episode.objects.get(id = episode)
            episode_update.episodeViews = add_view
            episode_update.save()

            get_episode_view_watchhours = models.WatchHours.objects.filter(episode_id = episode).values_list('views', flat = True)[0]
            add_view_watchhours = int(get_episode_view_watchhours) + 1
            episode_watch_hours_update = models.WatchHours.objects.get(episode_id = episode)
            episode_watch_hours_update.movieViews = add_view_watchhours
            episode_watch_hours_update.save()

            res = {
                'statuscode' : 200, 
                'status' : "Success", 
                'Message' : 'User Watch hours created.'
            }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        elif check_user_watch_details == 1:
            get_id = models.userWatchedHistory.objects.filter(user = user_email, watch_by = user_profile_name, name = name).values_list('id', flat=True)[0]    
            user_watched_history = models.userWatchedHistory.objects.get(id = get_id)
            user_watched_history.id = python_data.get('id', user_watched_history.id)
            user_watched_history.watch_hours = watch_hours_data
            user_watched_history.last_watch_on = current_time

            user_watched_history.save()
            

            res = {
                'statuscode' : 200, 
                'status' : "Success", 
                'Message' : 'User Watch hours Updated.'
            }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

    msg = {'Message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def all_user_watched_history_list(request):
    if (request.method == "POST"):
        user_id = request.POST['user_id']
        
        get_email = models.UserDetail.objects.filter(id= user_id).values_list('email', flat = True)[0]
        subscription = models.userWatchedHistory.objects.filter(user = get_email).order_by('id')
        # subscription = models.userWatchedHistory.objects.all()

        serializer = userWatchedHistorySerializer(subscription, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def movie_watch_user_list(request):
    if (request.method == "POST"):
        movie_id = request.POST['id']
        
        get_movie_name = models.Movie.objects.filter(id= movie_id).values_list('movie_name', flat = True)[0]
        movie_watch = models.userWatchedHistory.objects.filter(name = get_movie_name).order_by('id')
        # subscription = models.userWatchedHistory.objects.all()

        serializer = userWatchedHistorySerializer(movie_watch, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def episode_watch_user_list(request):
    if (request.method == "POST"):
        episode_id = request.POST['id']
        get_episode_name = models.Episode.objects.filter(id= episode_id).values_list('episode_title', flat = True)[0]
        get_series_id = models.Episode.objects.filter(id= episode_id).values_list('series_name', flat = True)[0]
        get_series_name = models.Series.objects.filter(id= get_series_id).values_list('series_name', flat = True)[0]
        name = get_series_name + ' ( ' + get_episode_name + ' )'
        episode_watch = models.userWatchedHistory.objects.filter(name = name).order_by('-id')
        # subscription = models.userWatchedHistory.objects.all()

        serializer = userWatchedHistorySerializer(episode_watch, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def live_streaming_dashboard(request):
    # if (request.method == "POST"):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    profile_id = python_data.get('profile_id')
    user_id = python_data.get('user_id')
    
    profile_check = models.Profile.objects.filter(id = profile_id, user=user_id).count()
    if profile_check != 0:
        ## Code for Banner
        list_banner = []
        banners = models.slideBanner.objects.filter().values_list('id', 'stream')
        for banner in banners:
            ban = banner[1]
            if ban != None:
                get_value = models.slideBanner.objects.get(id = banner[0])
                list_banner.append(get_value)
        
        serializer_banner = SlideBannerSerializer(list_banner, many= True)
        banner_data = serializer_banner.data
        
        # ## Code for category data
        categories = models.LiveStreamCategory.objects.filter(status = "Active")
        print(categories)
        list_data = []
        for category in categories:
            stream = models.LiveStream.objects.filter(stream_category = category.id, ).order_by('-id')[:5]
            
            serializer_movie = LiveStreamSerializer(stream, many = True)
            list_data.append(LiveStreamCategorySerializer(category).data)
            list_data[-1].update({"video":serializer_movie.data})

        now = datetime.now()
        current_date = now.strftime('%Y-%m-%d')
        
        is_subscription_expiry = True
        check_user_plan = models.Subscription_status.objects.filter(user_id = user_id, expiry_date__gte = current_date).values_list('id', 'subscribe_plan_id').order_by('-id')
        
        for user_plan in check_user_plan:
            if user_plan[1] != None:
                is_subscription_expiry = False 
                break
            else:
                is_subscription_expiry = True 

        res = {
                'statuscode' : 200, 
                "status":"Success",
                'data':{
                        "Banner":{
                            "Name":"Banner",
                            "data":banner_data
                        },
                        "Category":{
                            "Name": "Category",
                            "data":list_data
                        },
                    },
                'is_subscription_expiry':is_subscription_expiry
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

    else:
        msg = {'Message': 'Data not found.'}
        json_data = JSONRenderer().render(msg) 
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def about_us(request):
    if (request.method == "POST"):
        about_us = models.AboutUs.objects.all()
        serializer = AboutUsSerializer(about_us, many=True)
        # data = []
        # if serializer.data:
        #     data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : serializer.data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def privacy_policy(request):
    if (request.method == "POST"):
        privacy_policy = models.PrivacyPolicy.objects.all()
        serializer = PrivacyPolicySerializer(privacy_policy, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def terms_and_conditions(request):
    if (request.method == "POST"):
        terms_and_conditions = models.TermsAndCondition.objects.all()
        serializer = TermsAndConditionSerializer(terms_and_conditions, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def refund_policy(request):
    if (request.method == "POST"):
        refund_policy = models.RefundPolicy.objects.all()
        serializer = RefundPolicySerializer(refund_policy, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def notification(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')

        notification = models.Notification.objects.filter(customers = id)
        serializer = NotificationSerializer(notification, many=True)
        data = []
        if serializer.data:
            data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def daily_revenue(request):
    if (request.method == "POST"):
        user_id = request.POST['id']
        get_data = models.dailyRevenueDate.objects.filter(id = 1).values_list('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')
        
        for data in get_data:
            list_final_data = []
            for date in data:
                list_data = []
                transaction_data = models.Transaction.objects.filter(created_at = date).values_list('payment_amount', flat = True)
                for transaction in transaction_data:
                    list_data.append(float(transaction))
                addition = sum(list_data)
                # print(addition)
                list_final_data.append(addition)
        total_sum = sum(list_final_data)

        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : list_final_data,
            'total_amount_weekly' : total_sum
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')




# from PIL import Image, ImageDraw, ImageFont
# @csrf_exempt
# def image_create(request):
    
#     img = Image.open('/home/ubuntu/my_ott/MyOTT/static/OTT/static/image.png')
#     d = ImageDraw.Draw(img)
#     fnt = ImageFont.truetype('lato-medium.ttf', 25)
#     d.text((60,60), 'This is testing !!!', font = fnt, fill=(255,255,255))
#     img.save('/home/ubuntu/my_ott/MyOTT/static/OTT/static/image_try.png')
#     res = {
#         'Message' : 'Profile is created Successfully', 
#         'statuscode' : 200, 
#         'status' : "Success", 
#         'data':serializer.data
#         }
#     json_data = JSONRenderer().render(res)
#     return HttpResponse(json_data, content_type= 'application/json')


# import cv2
# import textwrap

# @csrf_exempt
# def put_text(img, text, x_value, y_value):
#     font = cv2.FONT_HERSHEY_DUPLEX
#     wrapped_text = textwrap.wrap(text, width=10)
#     x, y = 200, 40
#     font_size = 2
#     font_thickness = 3

#     for i, line in enumerate(wrapped_text):
#         textsize = cv2.getTextSize(line, font, font_size, font_thickness)[0]

#         gap = textsize[1] + 40
#         y = y_value + i * gap
#         #y = int((img.shape[0] + textsize[1]) / 2) + i * gap
#         x = int((img.shape[1] - textsize[0]) / 2)
#         cv2.putText(img, line, (x_value, y), font,
#                     font_size,
#                     (255,255,255),
#                     font_thickness,
#                     lineType = cv2.LINE_AA)


# img = cv2.imread("/home/ubuntu/my_ott/MyOTT/static/OTT/static/image.png")
# put_text(img, "Creative Minds Are Best", 80, 150)
# cv2.imwrite("/home/ubuntu/my_ott/MyOTT/static/OTT/static/image_try.png", img)





# class ChangePasswordView(generics.UpdateAPIView):
#     """
#     An endpoint for changing password.
#     """
#     serializer_class = ChangePasswordSerializer
#     model = User
#     permission_classes = (IsAuthenticated,)

#     def get_object(self, queryset=None):
#         obj = self.request.user
#         return obj

#     def update(self, request, *args, **kwargs):
#         self.object = self.get_object()
#         serializer = self.get_serializer(data=request.data)

#         if serializer.is_valid():
#             # Check old password
#             if not self.object.check_password(serializer.data.get("old_password")):
#                 return Response({"old_password": ["Wrong password."]}, status=status.HTTP_400_BAD_REQUEST)
#             # set_password also hashes the password that the user will get
#             # self.object.set_password(serializer.data.get("new_password"))
#             # self.object.save()
#             response = {
#                 'status': 'success',
#                 'code': status.HTTP_200_OK,
#                 'message': 'Password updated successfully',
#                 'data': []
#             }

#             return Response(response)

#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class ChangePasswordView(views.APIView):
    # This view should be accessible also for unauthenticated users.
    permission_classes = (permissions.AllowAny,)

    @csrf_exempt
    def post(self, request, format=None):
        data=self.request.data

        
        serializer = ChangePasswordSerializer(data=self.request.data,context={ 'request': self.request })
        serializer.is_valid(raise_exception=True)
        print(serializer.is_valid(raise_exception=True))
        try:
            user_not = serializer.validated_data['user_not']  
            response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":406,
                    "status": "Error",
                    "Message": "Password is not Matched.",
                }
        except:
            pass
        
        try:
            user = serializer.validated_data['user']   
            username = data.get('username')
            password = data.get('new_password')
            if not username.isdigit():
                email = username
                get_username = User.objects.filter(email = email).values_list('username', flat=True)[0]
                username = get_username
            
            update_data = User.objects.get(username = username)
            update_data.set_password(password)
            update_data.save() 
            
            response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":200,
                    "status": "Success",
                    "Message": "Password Change Successfully.",
                }
        except:
            pass

        try:
            user_not_found = serializer.validated_data['user_not_found']  
            response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":406,
                    "status": "Error",
                    "Message": "User Not Found.",
                }
        except:
            pass

        return Response(response_data, status=status.HTTP_202_ACCEPTED)

@csrf_exempt
def list_category_genre(request):
    if (request.method == "POST"):
        category = models.Category.objects.all()
        serializer_category = CategorySerializer(category, many=True)
        genre = models.Genre.objects.all()
        serializer_genre = GenreSerializer(genre, many=True)

        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'category' : serializer_category.data,
            'genre' : serializer_genre.data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def app_setting(request):
    if (request.method == "POST"):
        app_setting = models.appSetting.objects.all()
        serializer = AppSettingSerializer(app_setting, many=True)
        # data = []
        # if serializer.data:
        #     data = serializer.data
        
        res = {
            'statuscode' : 200, 
            'status' : "Success", 
            'data' : serializer.data
        }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def app_setting_update(request):
    
    id = request.POST['id']
    python_data={}
    # image 
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    
    app_setting = models.appSetting.objects.get(id = id)
    
    app_setting.id = python_data.get('id', app_setting.id)
    app_setting.app_version = python_data.get('app_version', app_setting.app_version)
    app_setting.developed_by = python_data.get('developed_by', app_setting.developed_by)
    app_setting.support_email = python_data.get('support_email', app_setting.support_email)
    app_setting.mobile_number = python_data.get('mobile_number', app_setting.mobile_number)
    if type(python_data.get('app_logo', app_setting.app_logo)) != str: 
        app_setting.app_logo = python_data.get('app_logo', app_setting.app_logo)
    app_setting.save()
       
    response_data = {
        "statuscode":200,
        "status":"Success",
        'Message': 'App Setting Updated Successfully.',
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def max_login_duration(request):
    
    get_date_time = models.Login.objects.all().values_list('last_used', flat = True)
    # print(get_date_time, 'get_date_time')
    count_of_twelve_to_three_am = 0
    count_of_three_to_six_am = 0
    count_of_six_to_nine_am = 0
    count_of_nine_to_twelve_pm = 0
    count_of_twelve_to_three_pm = 0
    count_of_three_to_six_pm = 0
    count_of_six_to_nine_pm = 0
    count_of_nine_to_twelve_am = 0
       
    for date_time in get_date_time:
        date_time = date_time
        time_object = datetime.strptime(date_time,'%Y-%m-%d %H:%M:%S').time()
        
        twelve_am = datetime.strptime('00:00', '%H:%M').time()
        three_am = datetime.strptime('03:00', '%H:%M').time()
        six_am = datetime.strptime('06:00', '%H:%M').time()
        nine_am = datetime.strptime('09:00', '%H:%M').time()
        twelve_pm = datetime.strptime('12:00', '%H:%M').time()
        three_pm = datetime.strptime('15:00', '%H:%M').time()
        six_pm = datetime.strptime('18:00', '%H:%M').time()
        nine_pm = datetime.strptime('21:00', '%H:%M').time()
        
        if time_object >= twelve_am and time_object < three_am:
            count_of_twelve_to_three_am += 1
        
        elif time_object >= three_am and time_object < six_am:
            count_of_three_to_six_am += 1

        elif time_object >= six_am and time_object < nine_am:
            count_of_six_to_nine_am += 1

        elif time_object >= nine_am and time_object < twelve_pm:
            count_of_nine_to_twelve_pm += 1
        
        elif time_object >= twelve_pm and time_object < three_pm:
            count_of_twelve_to_three_pm += 1
        
        elif time_object >= three_pm and time_object < six_pm:
            count_of_three_to_six_pm += 1

        elif time_object >= six_pm and time_object < nine_pm:
            count_of_six_to_nine_pm += 1
        
        elif time_object >= nine_pm and time_object < twelve_am:
            count_of_nine_to_twelve_am += 1

    list_data = [count_of_twelve_to_three_am, count_of_three_to_six_am,count_of_six_to_nine_am,count_of_nine_to_twelve_pm,\
            count_of_twelve_to_three_pm,count_of_three_to_six_pm,count_of_six_to_nine_pm,count_of_nine_to_twelve_am]
    
        
    response_data = {
        "statuscode":200,
        "status":"Success",
        'data': list_data
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def renewal(request):
    if (request.method == "POST"):
        year = request.POST['year']
        # android_count = models.UserDetail.objects.filter(deviceType = "Android").count()
        
        total_android = 0
        
        now = datetime.now()
        # current_year = now.strftime("%Y")
        jan_start, jan_end = (year + '-01-01', year + '-01-31')
        feb_start, feb_end = (year + '-02-01', year + '-02-28')
        march_start, march_end = (year + '-03-01', year + '-03-31')
        april_start, april_end = (year + '-04-01', year + '-04-30')
        may_start, may_end = (year + '-05-01', year + '-05-31')
        june_start, june_end = (year + '-06-01', year + '-06-30')
        july_start, july_end = (year + '-07-01', year + '-07-31')
        august_start, august_end = (year + '-08-01', year + '-08-31')
        sept_start, sept_end = (year + '-09-01', year + '-09-30')
        oct_start, oct_end = (year + '-10-01', year + '-10-31')
        nov_start, nov_end = (year + '-11-01', year + '-11-30')
        dec_start, dec_end = (year + '-12-01', year + '-12-31')
        
        new_register_jan_month = models.UserDetail.objects.filter(created_at__gte = jan_start, created_at__lte=jan_end).count()
        new_register_feb_month = models.UserDetail.objects.filter(created_at__gte = feb_start, created_at__lte=feb_end).count()
        new_register_march_month = models.UserDetail.objects.filter(created_at__gte = march_start, created_at__lte=march_end).count()
        new_register_april_month = models.UserDetail.objects.filter(created_at__gte = april_start, created_at__lte=april_end).count()
        new_register_may_month = models.UserDetail.objects.filter(created_at__gte = may_start, created_at__lte=may_end).count()
        new_register_june_month = models.UserDetail.objects.filter(created_at__gte = june_start, created_at__lte=june_end).count()
        new_register_july_month = models.UserDetail.objects.filter(created_at__gte = july_start, created_at__lte=july_end).count()
        new_register_august_month = models.UserDetail.objects.filter(created_at__gte = august_start, created_at__lte=august_end).count()
        new_register_sept_month = models.UserDetail.objects.filter(created_at__gte = sept_start, created_at__lte=sept_end).count()
        new_register_oct_month = models.UserDetail.objects.filter(created_at__gte = oct_start, created_at__lte=oct_end).count()
        new_register_nov_month = models.UserDetail.objects.filter(created_at__gte = nov_start, created_at__lte=nov_end).count()
        new_register_dec_month = models.UserDetail.objects.filter(created_at__gte = dec_start, created_at__lte=dec_end).count()
        
        new_register = [new_register_jan_month, new_register_feb_month, new_register_march_month, new_register_april_month, new_register_may_month, new_register_june_month, new_register_july_month, new_register_august_month, new_register_sept_month, new_register_oct_month, new_register_nov_month, new_register_dec_month]
        print(new_register)

        jan_count = 0
        feb_count = 0
        march_count = 0
        april_count = 0
        may_count = 0
        june_count = 0
        july_count = 0
        august_count = 0
        sept_count = 0
        oct_count = 0
        nov_count = 0
        dec_count = 0

        jan_count_first = 0
        feb_count_first = 0
        march_count_first = 0
        april_count_first = 0
        may_count_first = 0
        june_count_first = 0
        july_count_first = 0
        august_count_first = 0
        sept_count_first = 0
        oct_count_first = 0
        nov_count_first = 0
        dec_count_first = 0


        jan_start_date, jan_end_date = (datetime.strptime(jan_start, '%Y-%m-%d').date(), datetime.strptime(jan_end, '%Y-%m-%d').date())
        feb_start_date, feb_end_date = (datetime.strptime(feb_start, '%Y-%m-%d').date(), datetime.strptime(feb_end, '%Y-%m-%d').date())
        march_start_date, march_end_date = (datetime.strptime(march_start, '%Y-%m-%d').date(), datetime.strptime(march_end, '%Y-%m-%d').date())
        april_start_date, april_end_date = (datetime.strptime(april_start, '%Y-%m-%d').date(), datetime.strptime(april_end, '%Y-%m-%d').date())
        may_start_date, may_end_date = (datetime.strptime(may_start, '%Y-%m-%d').date(), datetime.strptime(may_end, '%Y-%m-%d').date())
        june_start_date, june_end_date = (datetime.strptime(june_start, '%Y-%m-%d').date(), datetime.strptime(june_end, '%Y-%m-%d').date())
        july_start_date, july_end_date = (datetime.strptime(july_start, '%Y-%m-%d').date(), datetime.strptime(july_end, '%Y-%m-%d').date())
        august_start_date, august_end_date = (datetime.strptime(august_start, '%Y-%m-%d').date(), datetime.strptime(august_end, '%Y-%m-%d').date())
        sept_start_date, sept_end_date = (datetime.strptime(sept_start, '%Y-%m-%d').date(), datetime.strptime(sept_end, '%Y-%m-%d').date())
        oct_start_date, oct_end_date = (datetime.strptime(oct_start, '%Y-%m-%d').date(), datetime.strptime(oct_end, '%Y-%m-%d').date())
        nov_start_date, nov_end_date = (datetime.strptime(nov_start, '%Y-%m-%d').date(), datetime.strptime(nov_end, '%Y-%m-%d').date())
        dec_start_date, dec_end_date = (datetime.strptime(dec_start, '%Y-%m-%d').date(), datetime.strptime(dec_end, '%Y-%m-%d').date())
        # print(jan_start_test, type(jan_start_test))

        get_user_id = models.Transaction.objects.all().values_list('id','user_id')
        for data in get_user_id:
            id = data[0]
            get_user = data[1]
        
            get_single_data = models.Transaction.objects.filter(user_id = get_user, status= "Success").count()
            if get_single_data == 1:
                get_date = models.Transaction.objects.filter(user_id = get_user, status= "Success").values_list('created_at', flat=True)[0]
                
                if get_date >=jan_start_date and get_date <=jan_end_date:
                    jan_count_first += 1
                elif get_date >=feb_start_date and get_date <=feb_end_date:
                    feb_count_first += 1
                elif get_date >=march_start_date and get_date <=march_end_date:
                    march_count_first += 1
                elif get_date >=april_start_date and get_date <=april_end_date:
                    april_count_first += 1
                elif get_date >=may_start_date and get_date <=may_end_date:
                    may_count_first += 1
                elif get_date >=june_start_date and get_date <=june_end_date:
                    june_count_first += 1
                elif get_date >=july_start_date and get_date <=july_end_date:
                    july_count_first += 1
                elif get_date >=august_start_date and get_date <=august_end_date:
                    august_count_first += 1
                elif get_date >=sept_start_date and get_date <=sept_end_date:
                    sept_count_first += 1
                elif get_date >=oct_start_date and get_date <=oct_end_date:
                    oct_count_first += 1
                elif get_date >=nov_start_date and get_date <=nov_end_date:
                    nov_count_first += 1
                elif get_date >=dec_start_date and get_date <=dec_end_date:
                    dec_count_first += 1

                first_time_subscription = [jan_count_first ,feb_count_first ,march_count_first ,april_count_first ,may_count_first ,june_count_first ,july_count_first ,august_count_first , sept_count_first ,oct_count_first ,nov_count_first ,dec_count_first ,]
            else:
                # print(id, get_user)
                get_date = models.Transaction.objects.filter(id = id, user_id = get_user, status= "Success").values_list('created_at', flat=True)[0]
                if get_date >=jan_start_date and get_date <=jan_end_date:
                    jan_count += 1
                elif get_date >=feb_start_date and get_date <=feb_end_date:
                    feb_count += 1
                elif get_date >=march_start_date and get_date <=march_end_date:
                    march_count += 1
                elif get_date >=april_start_date and get_date <=april_end_date:
                    april_count += 1
                elif get_date >=may_start_date and get_date <=may_end_date:
                    may_count += 1
                elif get_date >=june_start_date and get_date <=june_end_date:
                    june_count += 1
                elif get_date >=july_start_date and get_date <=july_end_date:
                    july_count += 1
                elif get_date >=august_start_date and get_date <=august_end_date:
                    august_count += 1
                elif get_date >=sept_start_date and get_date <=sept_end_date:
                    sept_count += 1
                elif get_date >=oct_start_date and get_date <=oct_end_date:
                    oct_count += 1
                elif get_date >=nov_start_date and get_date <=nov_end_date:
                    nov_count += 1
                elif get_date >=dec_start_date and get_date <=dec_end_date:
                    dec_count += 1
                
                renew_subscription = [jan_count ,feb_count ,march_count ,april_count ,may_count ,june_count ,july_count ,august_count , sept_count ,oct_count ,nov_count ,dec_count ,]
        first_time_subscription = first_time_subscription
        renew_subscription = renew_subscription
        
        
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':[
                {
                "name":"Free Registration",
                "data": new_register
                },
                {
                "name":"Paid Subscription",
                "data": first_time_subscription
                },
                {
                "name":"Renew Subscription",
                "data": renew_subscription
                }
            ]
            }
        # return Response(res)

        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def notification_read_status_update(request):
    id = request.POST['id']
    notification_id = request.POST['notification_id']
    
    notification = models.UserNotification.objects.filter(customers = id, notification_id = notification_id).count()
    if notification == 1:
        notify_id = models.UserNotification.objects.filter(customers = id, notification_id = notification_id).values_list('id', flat=True)[0]

        notification = models.UserNotification.objects.get(id = notify_id)
        notification.notification_read = 'true'
        notification.save()

        response_data = {
            "statuscode":200,
            "status":"Success",
            'Message': 'Notification Read Successfully.',
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')
    
    else:
        response_data = {
            "statuscode":406,
            "status":"Error",
            'Message': 'Data not Found.',
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')
    

@csrf_exempt
def notification_unread_count(request):
    id = request.POST['id']
    notification_count = models.Notification.objects.filter(notification_read='false',customers = id).count()
    print(notification_count)

    response_data = {
        "statuscode":200,
        "status":"Success",
        'data': notification_count,
    }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')
    

@csrf_exempt
def mobile_number_check(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    countryCode = python_data.get('countryCode')
    mobileNumber = python_data.get('mobileNumber')
    mobile_number = str(countryCode) + ' ' + str(mobileNumber)

    print(mobile_number)

    check_mobile = models.UserDetail.objects.filter(mobileNumber = mobile_number).count()
    if check_mobile == 1:
        response_data = {
            "statuscode":200,
            "status":"true",
            "message": "Mobile Number is Registered."
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')
    
    elif check_mobile == 0:
        response_data = {
            "statuscode":400,
            "status":"false",
            "message": "Your Mobile No. is Not Registered, Please Register it"
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')
    
    else:
        response_data = {
            "statuscode":400,
            "status":"false",
            "message": "Your Number is register multiple time."
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')
    

@csrf_exempt
def user_transaction_history(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    user = python_data.get('user')
    list_data = []
    dict_data = {}
    transaction_data = models.Transaction.objects.filter(user_id = user)
    print(transaction_data)
    for transaction in transaction_data:
        expiry_date = models.Subscription_status.objects.filter(user_id = user, transaction_id = transaction).values_list('expiry_date', flat=True)[0]
        serializer = TransactionSerializer(transaction)
        data = serializer.data
        data.update({'expiry_date':expiry_date})
        list_data.append(data)

    response_data = {
        "statuscode":200,
        "status":"Success",
        'message': 'Transaction List',
        'data':list_data
       }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')