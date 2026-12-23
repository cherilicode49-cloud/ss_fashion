
from OTT import models
import os, json
from django.http import JsonResponse
from django.contrib.auth.hashers import make_password
from django.db import connection
from django.contrib.auth.models import User, auth
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from rest_framework import generics
from .serializer import LoginSerializer,UserDetailsSerializer,UserRoleSerializer,CategorySerializer, \
    UserSerializer,LoginDetailsSerializer,UserForgotPasswordSerializer, UserRegisterSerializer,\
    SocialIDUserRegisterSerializer ,SocialUserSerializer,WebLoginSerializer,forgotOTPSerializer, UnitSerializer, ProductSerializer, \
    CustomerSerializer, ProductSaleSerializer, ProductProductSaleSerializer, TransactionSerializer, ProductBillSaleSerializer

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
from datetime import date, datetime, timedelta, timezone
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework import permissions
from rest_framework import views
from django.core.mail import send_mail
from pyfcm import FCMNotification
from decimal import Decimal, InvalidOperation
from django.http import JsonResponse
from django.db.models import Sum
from django.db.models.functions import Cast
from django.db.models import DecimalField

# import datetime


class LoginView(views.APIView):
    # This view should be accessible also for unauthenticated users.
    permission_classes = (permissions.AllowAny,)

    @csrf_exempt
    def post(self, request, format=None):
        data=self.request.data
        print(data, 'dskjagasjkdg')
        try:
            username = data.get('username')
            fcm_token = data.get('FCMToken')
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
                    fcm_update = models.UserDetail.objects.get(email=mail)
                    fcm_update.FCMToken = fcm_token
                    fcm_update.save()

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
            user_inactive = serializer.validated_data['user_inactive']  
            response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":406,
                    "status": 0,
                    "message": "Your Account is Inactive by Admin, Please Contact Admin!",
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

        try:
            not_verify = serializer.validated_data['not_verify']  
            response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":406,
                    "status": 0,
                    "message": "Please verify Your account.",
                }
            print(response_data, 'True2')
            return Response(response_data, status=status.HTTP_202_ACCEPTED)
            
        except:
            pass

class RegisterAPIView(APIView):
    serializer_class = serializer.UserRegisterSerializer
    serializer_user = serializer.UserSerializer
    # serializer_userRight = serializer.UserRightSerializer

    # @csrf_exempt
    def post(self, request, format=None):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        print(python_data, '')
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
        FCMToken = python_data.get('FCMToken')


        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d %H:%M:%S")

        try:
            userType_name = models.Role.objects.filter(roleName = 'Student').values_list('id', flat=False)
            # userType_name = models.Role.objects.filter(roleName = userType)
            
            for user_role in userType_name:
                user_role = user_role    
        except:
            pass

        serializer = self.serializer_class(data = request.data)
        serializer_user = self.serializer_user(data = request.data)
        


        mobile_verify = models.UserDetail.objects.filter(mobileNumber = mobile).count()
        email_verify = models.UserDetail.objects.filter(email = email).count()

        mobile_number = str(countryCode) + ' ' + str(mobile) 

        print(mobile_verify, email_verify, 'Cheril Count')
        now = datetime.now()
        # now_plus_1 = now + timedelta(seconds = 45)
        now_plus_1 = now + timedelta(minutes = 2)
        if mobile_verify == 0 and email_verify == 0:
            if serializer.is_valid():
                digits = "0123456789"
                OTP = ""
                for i in range(4) :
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
                    userType_id = user_role[0],
                    created_at = current_time,
                    FCMToken =FCMToken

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

                # htmlgen = ("<html><body><div><p>Hello " + email +","+"</p></div><div><p>Welcome to Tygon Series, and congratulations! We are happy to \
                #             let you know that your registration with Tygon Series was successful, and you are now a legitimate member. We \
                #             appreciate you choosing to become a member of our expanding family.</p></div><div><p>You can access a variety of films, short \
                #             films, music videos, and other content with a premium subscription, all of which are intended to improve your experience. </p></div>\
                #             <div><p>Use the login information you generated during registration or a social media login to access your account.</p><p>Our devoted \
                #             support staff is available to help you if you run into any problems or have any inquiries. Contact us at</p><p>+91 9446753374 | \
                #             tygonott@gmail.com</p></div><div><p>Thank you once again for joining us! We are thrilled to have you on board and look \
                #             forward to providing you with the best experience possible.</p></div><br /><div><p>Best regards,</p><p>Tygon Series \
                #             </p><img src='https://admin.tygonseries.com/static/media/logo.d0bfdda7866046badec5.png' alt='laiibhari' height='40px' />\
                #             </div></body></html>")
                htmlgen = get_template("registration_email.html").render(context)

                send_mail('New Register to Maths Tutor','OTP','setting.EMAIL_HOST_USER',[email], fail_silently=False, html_message=htmlgen)
                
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

            # print(serializer.errors)
            # res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
            # json_data = JSONRenderer().render(res)
            # return HttpResponse(json_data, content_type= 'application/json')
            else:
                print('123')
                res = {
                    "statuscode":406,
                    "status":"Error",
                    'message' : 'This Mobile Number or Email is already Register.'}
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                    "statuscode":406,
                    "status":"Error",
                    'message' : 'This Mobile Number or Email is already Register.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
            # print(True)
            # res = {'message' : 'This Mobile Number or Email is already Register.'}
            # json_data = JSONRenderer().render(res)
            # return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def verify_user(request) :
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    # email = python_data.get('email')
    mobileNumber = python_data.get('mobileNumber')
    
    get_email = User.objects.filter(username = mobileNumber).values_list('email', flat=True)[0]
    user_id = models.UserDetail.objects.filter(email = get_email).values_list('id', flat=True)[0]
    verify_user = models.UserDetail.objects.get(id = user_id)
    verify_user.isActive = 'true'
    verify_user.save()

    res = {
        'statuscode' : 200,
        "status":"Success",
        'message':'User Verify Successful.'
        }
        
    json_data = JSONRenderer().render(res)
    return HttpResponse(json_data, content_type= 'application/json')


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
        for i in range(4) :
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
                        'message' : 'OTP Verify Successfully.'
                        }
                        
                    json_data = JSONRenderer().render(res)
                    return HttpResponse(json_data, content_type= 'application/json')
                res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')

            res = {'message' : 'OTP is not matched.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        res = {'message' : 'OTP timeout.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        res = {'message' : 'Data Not Found.'}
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
    for i in range(4) :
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
                    'message' : 'OTP send Successfully',
                    'OTP':OTP
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            
            res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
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
                    'message' : 'OTP send Successfully.',
                    'OTP':OTP
                    }
                    
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            
            res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

    except models.UserDetail.DoesNotExist:
        msg = {'message': 'Enter Valid User.'}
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
                    'message':"OTP Verify Successfully."
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   
        else:
            res = {
                    "status":"Failed",
                    'message':"Username or OTP is wrong."
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   
    else:
        verify_username_OTP = models.UserDetail.objects.filter(email= username, OTP = OTP).count()
    
        if verify_username_OTP == 1:
            res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'message':"OTP Verify Successfully."
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   
        else:
            res = {
                    "status":"Failed",
                    'message':"Username or OTP is wrong."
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
                'message':"Password Update Successfully."
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')   
        else:
            res = {
                    'message':"Password Not"
                    }
                    
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
    
        return HttpResponse(serializer.errors, content_type= 'application/json')
    else:
        res = {
                "status":"Failed",
                'message':"User not Found."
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
                'message' : 'You are successfully Logout.'
                }

            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
        except models.Login.DoesNotExist:    
            res = {'message' : 'Data is not Valid.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        
    msg = {'message': 'Enter Valid Id.'}
    json_data = JSONRenderer().render(msg) 
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def app_customer_list(request):
    if (request.method == "POST"):

        user_list = models.Customer.objects.all().order_by('-id')
        list_final_data = []
        for user in user_list:
            serializer = CustomerSerializer(user).data

            list_invoice = models.ProductBill.objects.filter(customer = user.id).order_by('-id')
            invoice_count = models.ProductBill.objects.filter(customer = user.id).count()
            
            list_final_price = []
            list_data = []

            for invoice in list_invoice:
                list_data_get = []
                
                product_list = models.ProductSale.objects.filter(invoice = invoice.id)
                final_price = models.ProductBill.objects.filter(id = invoice.id).values_list('grand_total', flat=True)[0]
                list_final_price.append(float(final_price))

  
            all_transaction = models.Transaction.objects.filter(customer = user.id).order_by('-id')
            transaction_serialiser = TransactionSerializer(all_transaction, many=True)

            list_amount = []
            for transaction in all_transaction:
                amount= models.Transaction.objects.filter(id = transaction.id).values_list('amount', flat=True)[0]
                list_amount.append(float(amount))
            total_final_price = float(sum(list_final_price))
            total_transaction = float(sum(list_amount))
            pending_amount = total_final_price - total_transaction

            serializer.update({'total_final_price':total_final_price, 'total_transaction':total_transaction, \
                               'pending_amount':pending_amount, "invoice_count":invoice_count})
            list_final_data.append(serializer)

        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':list_final_data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def customer_list(request):
    if (request.method == "POST"):
        user = request.POST['id']

        user_list = models.Customer.objects.filter(created_by = user).order_by('-id')
        serializer = CustomerSerializer(user_list, many = True)

        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def customer_details(request):
    if (request.method == "POST"):
        json_data = request.body
        stream = io.BytesIO(json_data)
        python_data = JSONParser().parse(stream)
        id = python_data.get('id')
        get_id_customer = models.Role.objects.filter(roleName = 'Student').values_list('id', flat=False)
        for get_id in get_id_customer:
            for customer_id in get_id:
                customer_id = customer_id

        try:    
            customer = models.UserDetail.objects.get(id = id, userType_id = customer_id)
            serializer = UserDetailSerializer(customer)

            profile = models.Profile.objects.filter(user_id = id)
            serializer_profile = ProfileSerializer(profile, many=True)

            
            # download_count = models.downloadHistory.objects.filter(user_id = id).count()
            # download = models.downloadHistory.objects.filter(user_id = id)
            # serializer_download = DownloadHistorySerializer(download, many=True)

            get_email = models.UserDetail.objects.filter(id = id).values_list('email', flat=True)[0]
            watch_count = models.userWatchedHistory.objects.filter(user = get_email).count()

            # get_email = models.UserDetail.objects.filter(id= user_id).values_list('email', flat = True)[0]
            watch_history = models.userWatchedHistory.objects.filter(user = get_email).order_by('id')
            # subscription = models.userWatchedHistory.objects.all()

            # serializer_watch_history = userWatchedHistorySerializer(watch_history, many=True)
            

            res = {
                'statuscode' : 200,
                "status":"Success",
                'data':serializer.data,
                'profile': serializer_profile.data,
                # 'download':serializer_download.data,
                # 'download_count':download_count,
                'watch_count':watch_count,
                # 'movie_watch_list':serializer_watch_history.data

                }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        except models.UserDetail.DoesNotExist:
            msg = {'message': 'Customer not found'}
            json_data = JSONRenderer().render(msg) 
            return HttpResponse(json_data, content_type= 'application/json')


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
                    "message": "Password is not Matched.",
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
                    "message": "Password Change Successfully.",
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
                    "message": "User Not Found.",
                }
        except:
            pass

        return Response(response_data, status=status.HTTP_202_ACCEPTED)



@csrf_exempt
def role_list(request):
    if (request.method == "POST"):
        get_id_customer = models.Role.objects.all()
        serializer = UserRoleSerializer(get_id_customer, many = True)

        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')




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
                                "message": "Congratulation!! You have logged in successfully",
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
                                "message": "You have Entered Wrong Password.",
                            }
                    except:
                        pass

                    
                    try:
                        invalid = serializer.validated_data['invalid']  
                        response_data = {
                                # 'refresh': str(refresh),
                                # 'access': str(refresh.access_token),
                                "statuscode":406,
                                "status": "Error",
                                "message": "You're not authorised user.",
                            }
                    except:
                        pass

                    return Response(response_data, status=status.HTTP_202_ACCEPTED)
                else:
                    response_data = {
                        "statuscode":406,
                        "status":"Error",
                        'message' : 'You cannot log into the system because your profile has been disabled; please contact the system administrator to have it activated.'
                    }
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)

            else:
                response_data = {
                    "statuscode":406,
                    "status":"Error",
                    'message' : 'Mobile no is not registered with the system'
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
                        print(user, 'User Details True conditon')
                        
                        final_dict = {}
                        # user_righ = models.UserRight.objects.filter(user_id = user_id).values_list('module','create','edit','view','delete','export_excel','import_excel')
                        
                        # for righ in user_righ:
                        #     get_module = models.ModuleRights.objects.filter(id = righ[0]).values_list('module_name', flat=True)[0]
                        
                        #     get_dict = {
                        #         get_module : {
                        #             'create':righ[1],
                        #             'edit':righ[2],
                        #             'view':righ[3],
                        #             'delete':righ[4],
                        #             'export_excel':righ[5],
                        #             'import_excel':righ[6]
                        #         }
                        #     }
                        #     final_dict.update(get_dict)

                    
                        
                        # list_right = [final_dict]
                        # get_user_id = models.UserDetail.objects.filter(email = mail).values_list('id', flat=True)[0]
                        # check_history = models.WebLoginHistory.objects.filter(email = mail, user_id = get_user_id).count()

                        # if check_history == 0:
                        #     history = models.WebLoginHistory.objects.create(
                        #         user_id = get_user_id,
                        #         email = mail,
                        #         login_time = current_time
                        #     )
                        #     history.save();
                        #     first_time = True
                        
                        # if check_history == 1:
                        #     check_history_id = models.WebLoginHistory.objects.filter(email = mail, user_id = get_user_id).values_list('id',flat=True)[0]
                        #     history = models.WebLoginHistory.objects.get(id = check_history_id)
                        #     history.login_time = current_time
                        #     history.save()
                        #     first_time = False

                        response_data = {
                                    # 'refresh': str(refresh),
                                    # 'access': str(refresh.access_token),
                                    "statuscode":200,
                                    "status": "Success",
                                    "message": "Congratulation!! You have logged in successfully",
                                    "username": username,
                                    "email": mail,
                                    "id": serializer_user.data,
                                    # "Rights":list_right,
                                    # "is_login_first_time":first_time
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
                                "message": "You have Entered Wrong Password.",
                            }
                    except:
                        pass

                    try:
                        invalid = serializer.validated_data['invalid']  
                        response_data = {
                                # 'refresh': str(refresh),
                                # 'access': str(refresh.access_token),
                                "statuscode":406,
                                "status": "Error",
                                "message": "You're not authorised user.",
                            }
                    except:
                        pass

                    return Response(response_data, status=status.HTTP_202_ACCEPTED)
                else:
                    response_data = {
                        "statuscode":406,
                        "status":"Error",
                        'message' : 'You cannot log into the system because your profile has been disabled; please contact the system administrator to have it activated.'
                    }
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)

            else:
                response_data = {
                    "statuscode":406,
                    "status":"Error",
                    'message' : 'Email id is not registered with the system.'
                }
                return Response(response_data, status=status.HTTP_202_ACCEPTED)



### CRUD Category
@csrf_exempt
def category_create(request):
    if request.method == 'POST':
        category_name = request.POST['category_name']
                
        check_category = models.Category.objects.filter(category_name__iexact = category_name).count()
        if check_category == 0:
            python_data = {'category_name':category_name }
            serializer = CategorySerializer(data= python_data)
            if serializer.is_valid():
                serializer.save()
                # print('Done', True)
                res = {
                    'message' : 'Category is created Successfully', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
            res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {'message' : 'Category with this name is Already Exist.'}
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
   
    category_check = models.Category.objects.filter(id = id, category_name=category_name).count()
    if category_check == 0:
        category_check_name = models.Category.objects.filter(category_name=category_name).count()
        if category_check_name == 0:
            category = models.Category.objects.get(id = id)
            category.id = python_data.get('id', category.id)
            category.category_name = python_data.get('category_name', category.category_name)
            category.save()
            
            res = {
                'statuscode' : 200,
                "status":"Success",
                'message' : 'Category is Updated Successfully',
                # 'data':python_data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"Error",
                'message' : 'Category Alreaty Exist!'
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

    else:
        res = {
            'statuscode' : 406,
            "status":"Error",
            'message' : 'Category Alreaty Exist!'
            }
            
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def category_delete(request):
    id = request.POST['id']
    check_id = models.Category.objects.filter(id = id).count()
    if check_id == 1:
        category = models.Category.objects.get(id = id)
        category.delete()
        res = {
            'statuscode' : 200,
            "status":"Success",
            'message' : 'Category is Deleted Successfully.'
            }

        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        res = {
            'statuscode' : 406,
            "status":"Error",
            'message' : 'Something Went Wrong!'
            }
            
        json_data = JSONRenderer().render(res)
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


@csrf_exempt
def unit_create(request):
    if request.method == 'POST':
        unit_name = request.POST['unit_name']
                
        check_Unit = models.Unit.objects.filter(unit_name__iexact = unit_name).count()
        if check_Unit == 0:
            python_data = {'unit_name':unit_name }
            serializer = UnitSerializer(data= python_data)
            if serializer.is_valid():
                serializer.save()
                # print('Done', True)
                res = {
                    'message' : 'Unit is created Successfully', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            # return HttpResponse(JSONRenderer().render(serializer.errors), content_type= 'application/json')
            res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {'message' : 'Unit with this name is Already Exist.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def unit_update(request):
    id = request.POST['id']
    python_data={}
    # image 
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    unit_name = python_data.get('unit_name')
   
    unit_check = models.Unit.objects.filter(id = id, unit_name=unit_name).count()
    if unit_check == 0:
        unit_check_name = models.Unit.objects.filter(unit_name=unit_name).count()
        if unit_check_name == 0:
            unit = models.Unit.objects.get(id = id)
            unit.id = python_data.get('id', unit.id)
            unit.unit_name = python_data.get('unit_name', unit.unit_name)
            unit.save()
            
            res = {
                'statuscode' : 200,
                "status":"Success",
                'message' : 'unit is Updated Successfully',
                # 'data':python_data
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')
        else:
            res = {
                'statuscode' : 406,
                "status":"Error",
                'message' : 'unit Alreaty Exist!'
                }
                
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

    else:
        res = {
            'statuscode' : 406,
            "status":"Error",
            'message' : 'unit Alreaty Exist!'
            }
            
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def unit_delete(request):
    id = request.POST['id']
    check_id = models.Unit.objects.filter(id = id).count()
    if check_id == 1:
        category = models.Unit.objects.get(id = id)
        category.delete()
        res = {
            'statuscode' : 200,
            "status":"Success",
            'message' : 'unit is Deleted Successfully.'
            }

        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        res = {
            'statuscode' : 406,
            "status":"Error",
            'message' : 'Something Went Wrong!'
            }
            
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@api_view(['POST'])
def all_unit_list(request):
    if (request.method == "POST"):
        
        unit = models.Unit.objects.all().order_by('-id')
        serializer = UnitSerializer(unit, many=True)
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        return Response(res)


@csrf_exempt
def product_create(request):
    if request.method == 'POST':
        
        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d %H:%M:%S")
        
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        product_name = python_data.get('product_name', None)
        HSN = python_data.get('HSN', None)
        selling_price = python_data.get('selling_price', None)
        purchase_price = python_data.get('purchase_price', None)
        unit_of_measure = python_data.get('unit_of_measure', None)
        status = python_data.get('status', None)
        gst_rate = python_data.get('gst_rate', None)
        image = python_data.get('image', None)
        
        # print(request.POST, 'reqakjdgf POst')
                
        check_product = models.Product.objects.filter(product_name__iexact = product_name).count()
        if check_product == 0:
            python_data = {'product_name':product_name,'selling_price':selling_price,\
                'unit_of_measure':unit_of_measure,'status':status, 'created_at':current_time}
            print(python_data, 'python data')
            serializer = ProductSerializer(data= python_data)
            if serializer.is_valid():
                print(True)
                product = models.Product.objects.create(
                    product_name=product_name,
                    HSN=HSN,
                    gst_rate=gst_rate,
                    selling_price=selling_price,
                    purchase_price=purchase_price,
                    unit_of_measure=unit_of_measure,
                    image=image,
                    status=status,
                    created_at=current_time,
                    # updated_at=current_time,  # Fix: set updated_at
                )

                res = {
                    'message': 'Product is created Successfully',
                    'statuscode': 200,
                    'status': 'Success',
                }

                json_data = JSONRenderer().render(res)
                return HttpResponse(
                    json_data,
                    content_type='application/json'
                )
            print(serializer.errors, 'Check Error')
            res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        res = {'message' : 'Product with this name is Already Exist.'}
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')




@csrf_exempt
def product_update(request):
    if request.method == 'POST':
        id = request.POST['id']
        python_data={}
        for i,j in request.FILES.items():
            python_data.update({i:j})
        
        for i,j in request.POST.items():
            python_data.update({i:j})
        
        now = datetime.now()        
        current_time = now.strftime("%Y-%m-%d %H:%M:%S")
        print(python_data, 'python_datapython_data')
        product_name = python_data.get('product_name')
        check_product = models.Product.objects.filter(id = id, product_name = product_name).count()
        if check_product == 1:
            product = models.Product.objects.get(id = id)
            product.product_name = python_data.get('product_name', product.product_name)
            # product.product_description = python_data.get('product_description', product.product_description)
            
            product.HSN = python_data.get('HSN', product.HSN)
            product.gst_rate = python_data.get('gst_rate', product.gst_rate)
            product.selling_price = python_data.get('selling_price', product.selling_price)
            product.purchase_price = python_data.get('purchase_price', product.purchase_price)
            product.unit_of_measure = python_data.get('unit_of_measure', product.unit_of_measure)
            if type(python_data.get('image')) != str:
                product.image = python_data.get('image', product.image)
                     

            product.status = python_data.get('status', product.status)
            product.save()
            res = {
                    'message' : 'Product is Update Successfully', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    }
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')

        if check_product == 0:
            check_product_name = models.Product.objects.filter(product_name = product_name).count()
            if check_product_name == 0:
                product = models.Product.objects.get(id = id)
                product.product_name = python_data.get('product_name', product.product_name)
                # product.product_description = python_data.get('product_description', product.product_description)
                
                product.HSN = python_data.get('HSN', product.HSN)
                # product.cost = python_data.get('cost', product.cost)
                product.gst_rate = python_data.get('gst_rate', product.gst_rate)

                product.selling_price = python_data.get('selling_price', product.selling_price)
                product.purchase_price = python_data.get('purchase_price', product.purchase_price)
                product.unit_of_measure = python_data.get('unit_of_measure', product.unit_of_measure)
            
                product.status = python_data.get('status', product.status)
                product.save()
                res = {
                    'message' : 'Product is Update Successfully', 
                    'statuscode' : 200, 
                    'status' : "Success", 
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')
            if check_product_name == 1:
                res = {
                    'message' : 'Product with this name is Already Exist.',
                    'statuscode' : 406, 
                    'status' : "Error", 
                    }
                json_data = JSONRenderer().render(res)
                return HttpResponse(json_data, content_type= 'application/json')

        else:      
            res = {'message' : 'Product with this name is Already Exist.'}
            json_data = JSONRenderer().render(res)
            return HttpResponse(json_data, content_type= 'application/json')




@api_view(['POST'])
def all_product_list(request):
    if (request.method == "POST"):
        
        product = models.Product.objects.all().order_by('-id')
        serializer = ProductSerializer(product, many=True)
        res = {
            'statuscode' : 200,
            "status":"Success",
            'data':serializer.data
            }
        return Response(res)


# @csrf_exempt
# def customer_create(request):
#     if request.method == 'POST':
        
#         now = datetime.now()
#         current_time = now.strftime("%Y-%m-%d")

#         name = request.POST.get('name',None)
#         email = request.POST.get('email',None)
#         mobileNumber = request.POST.get('mobileNumber',None)
#         GST = request.POST.get('GST',None)
#         state = request.POST.get('state',None)
#         city = request.POST.get('city', None)
#         payment_duration = request.POST.get('payment_duration', None)
#         address = request.POST.get('address',None)
#         pincode = request.POST.get('pincode',None)
#         created_by = request.POST.get('created_by',None)
        
#         state_code = request.POST.get('state_code',None)
#         delivery_state = request.POST.get('delivery_state',None)
#         delivery_state_code = request.POST.get('delivery_state_code',None)
#         delivery_city = request.POST.get('delivery_city',None)
#         delivery_address = request.POST.get('delivery_address',None)
#         delivery_pincode = request.POST.get('delivery_pincode',None)
#         print(request.POST, 'request.POST.getrequest.POST.get')   
#         check_customer = models.Customer.objects.filter(email = email).count()
#         if check_customer == 0:
#             python_data = {'name':name,'email':email,'mobileNumber':mobileNumber,'state':state,'city':city, \
#                 'address':address,'pincode':pincode,'created_by':created_by}
#             print(python_data, 'python data')
#             serializer = CustomerSerializer(data= python_data)
#             if serializer.is_valid():
#                 print(True)
#                 customer = models.Customer.objects.create(
#                     name = name,
#                     email = email,
#                     mobileNumber = mobileNumber,
#                     GST=GST,
#                     state = state,
#                     city = city,
#                     address = address,
#                     pincode = pincode,
#                     payment_duration = payment_duration,
#                     created_at = current_time,
#                     state_code  = state_code,
#                     delivery_state = delivery_state,
#                     delivery_state_code = delivery_state_code,
#                     delivery_city = delivery_city,
#                     delivery_address = delivery_address,
#                     delivery_pincode = delivery_pincode,
#                     created_by_id = created_by
#                 )
#                 customer.save();
#                 print("True Condition working ")

#                 res = {
#                     'message' : 'Customer is created Successfully', 
#                     'statuscode' : 200, 
#                     'status' : "Success", 
#                     }
#                 json_data = JSONRenderer().render(res)
#                 return HttpResponse(json_data, content_type= 'application/json')
#             print(serializer.errors, 'Check Error')
#             res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
#             json_data = JSONRenderer().render(res)
#             return HttpResponse(json_data, content_type= 'application/json')

#         res = {'message' : 'Customer with this email is Already Exist.'}
#         json_data = JSONRenderer().render(res)
#         return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def customer_create(request):

    if request.method != 'POST':
        return JsonResponse({
            'status': 'Failed',
            'statuscode': 405,
            'message': 'Only POST method is allowed'
        }, status=405)

    try:
        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d")

        # ==========================================
        # GET DATA
        # ==========================================

        name = request.POST.get('name')
        email = request.POST.get('email')
        mobileNumber = request.POST.get('mobileNumber')
        GST = request.POST.get('GST')

        state = request.POST.get('state')
        city = request.POST.get('city')

        payment_duration = request.POST.get('payment_duration')

        address = request.POST.get('address')
        pincode = request.POST.get('pincode')

        created_by = request.POST.get('created_by')

        state_code = request.POST.get('state_code')

        delivery_state = request.POST.get('delivery_state')
        delivery_state_code = request.POST.get('delivery_state_code')
        delivery_city = request.POST.get('delivery_city')
        delivery_address = request.POST.get('delivery_address')
        delivery_pincode = request.POST.get('delivery_pincode')

        print(
            request.POST,
            'request.POST'
        )

        # ==========================================
        # EMAIL / MOBILE ARE OPTIONAL
        # ==========================================

        # Convert empty strings to None
        if email == '':
            email = None

        if mobileNumber == '':
            mobileNumber = None

        # ==========================================
        # CHECK DUPLICATE EMAIL
        # Only check if email is provided
        # ==========================================

        if email:

            check_customer = models.Customer.objects.filter(
                email=email
            ).exists()

            if check_customer:
                return JsonResponse({
                    'message': 'Customer with this email is Already Exist.',
                    'statuscode': 400,
                    'status': 'Failed'
                }, status=400)

        # ==========================================
        # CHECK DUPLICATE MOBILE
        # Only check if mobile number is provided
        # ==========================================

        if mobileNumber:

            check_mobile = models.Customer.objects.filter(
                mobileNumber=mobileNumber
            ).exists()

            if check_mobile:
                return JsonResponse({
                    'message': 'Customer with this mobile number is Already Exist.',
                    'statuscode': 400,
                    'status': 'Failed'
                }, status=400)

        # ==========================================
        # SERIALIZER DATA
        # ==========================================

        python_data = {
            'name': name,
            'email': email,
            'mobileNumber': mobileNumber,
            'state': state,
            'city': city,
            'address': address,
            'pincode': pincode,
            'created_by': created_by
        }

        print(
            python_data,
            'python data'
        )

        # ==========================================
        # VALIDATE
        # ==========================================

        serializer = CustomerSerializer(
            data=python_data
        )

        if not serializer.is_valid():

            print(
                serializer.errors,
                'Check Error'
            )

            return JsonResponse({
                'status': 'Failed',
                'statuscode': 400,
                'message': 'Data is not Valid.',
                'Error': serializer.errors
            }, status=400)

        # ==========================================
        # CREATE CUSTOMER
        # ==========================================

        customer = models.Customer.objects.create(

            name=name,

            email=email,

            mobileNumber=mobileNumber,

            GST=GST,

            state=state,

            city=city,

            address=address,

            pincode=pincode,

            payment_duration=payment_duration,

            created_at=current_time,

            state_code=state_code,

            delivery_state=delivery_state,

            delivery_state_code=delivery_state_code,

            delivery_city=delivery_city,

            delivery_address=delivery_address,

            delivery_pincode=delivery_pincode,

            created_by_id=created_by
        )

        print(
            "Customer created successfully"
        )

        # ==========================================
        # RESPONSE
        # ==========================================

        return JsonResponse({

            'message': 'Customer is created Successfully',

            'statuscode': 200,

            'status': 'Success',

            'customer_id': customer.id

        }, status=200)

    # ==========================================
    # GENERAL ERROR
    # ==========================================

    except Exception as e:

        print(
            "Customer create error:",
            str(e),
            flush=True
        )

        return JsonResponse({

            'status': 'Failed',

            'statuscode': 500,

            'message': str(e)

        }, status=500)


@csrf_exempt
def customer_delete(request):
    id = request.POST['id']
    check_id = models.Customer.objects.filter(id = id).count()
    if check_id == 1:
        customer = models.Customer.objects.get(id = id)
        customer.delete()
        res = {
            'statuscode' : 200,
            "status":"Success",
            'message' : 'Customer Deleted Successfully.'
            }

        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        res = {
            'statuscode' : 406,
            "status":"Error",
            'message' : 'Something Went Wrong!'
            }
            
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


# @csrf_exempt
# def customer_update(request):
#     if request.method == 'POST':
#         id = request.POST['id']
#         python_data={}
#         for i,j in request.FILES.items():
#             python_data.update({i:j})
        
#         for i,j in request.POST.items():
#             python_data.update({i:j})
#         print(python_data, 'python_data', flush=True)
#         customer = models.Customer.objects.get(id = id)
#         customer.name = python_data.get('name', customer.name)
#         customer.email = python_data.get('email', customer.email)
#         customer.mobileNumber = python_data.get('mobileNumber', customer.mobileNumber)
#         customer.payment_duration = python_data.get('payment_duration', customer.payment_duration)
#         customer.state = python_data.get('state', customer.state)
#         customer.city = python_data.get('city', customer.city)
#         customer.GST = python_data.get('GST', customer.GST)
#         customer.address = python_data.get('address', customer.address)
#         customer.pincode = python_data.get('pincode', customer.pincode)
#         customer.state_code = python_data.get('state_code', customer.state_code)
#         customer.delivery_state = python_data.get('delivery_state', customer.delivery_state)
#         customer.delivery_state_code = python_data.get('delivery_state_code', customer.delivery_state_code)
#         customer.delivery_city = python_data.get('delivery_city', customer.delivery_city)
#         customer.delivery_address = python_data.get('delivery_address', customer.delivery_address)
#         customer.delivery_pincode = python_data.get('delivery_pincode', customer.delivery_pincode)
        
#         customer.save()
#         res = {
#                 'message' : 'Customer is Update Successfully', 
#                 'statuscode' : 200, 
#                 'status' : "Success", 
#                 }
#         json_data = JSONRenderer().render(res)
#         return HttpResponse(json_data, content_type= 'application/json')

@csrf_exempt
def customer_update(request):

    if request.method != 'POST':
        return JsonResponse({
            'message': 'Only POST method is allowed',
            'statuscode': 405,
            'status': 'Failed'
        }, status=405)

    try:

        customer_id = request.POST.get('id')

        if not customer_id:
            return JsonResponse({
                'message': 'Customer ID is required',
                'statuscode': 400,
                'status': 'Failed'
            }, status=400)

        # ==========================================
        # GET CUSTOMER
        # ==========================================

        customer = models.Customer.objects.get(
            id=customer_id
        )

        # ==========================================
        # FIELDS
        # ==========================================

        fields = [
            'name',
            'email',
            'mobileNumber',
            'payment_duration',
            'state',
            'city',
            'GST',
            'address',
            'pincode',
            'state_code',
            'delivery_state',
            'delivery_state_code',
            'delivery_city',
            'delivery_address',
            'delivery_pincode',
        ]

        # ==========================================
        # UPDATE FIELDS
        # ==========================================

        for field in fields:

            if field not in request.POST:
                continue

            value = request.POST.get(field)

            # Remove leading/trailing whitespace
            if value is not None:
                value = value.strip()

            # Ignore empty values
            if value == '':
                continue

            # Remove spaces from mobile number
            if field == 'mobileNumber':
                value = value.replace(' ', '')

            # Remove whitespace from email
            if field == 'email':
                value = value.strip()

            setattr(
                customer,
                field,
                value
            )

        # ==========================================
        # DUPLICATE EMAIL CHECK
        # ==========================================

        if 'email' in request.POST:

            email = request.POST.get('email')

            if email:
                email = email.strip()

                email_exists = models.Customer.objects.filter(
                    email=email
                ).exclude(
                    id=customer.id
                ).exists()

                if email_exists:
                    return JsonResponse({
                        'message': 'Customer with this email is Already Exist.',
                        'statuscode': 400,
                        'status': 'Failed'
                    }, status=400)

        # ==========================================
        # DUPLICATE MOBILE CHECK
        # ==========================================

        if 'mobileNumber' in request.POST:

            mobileNumber = request.POST.get(
                'mobileNumber'
            )

            if mobileNumber:
                mobileNumber = mobileNumber.strip()
                mobileNumber = mobileNumber.replace(' ', '')

                mobile_exists = models.Customer.objects.filter(
                    mobileNumber=mobileNumber
                ).exclude(
                    id=customer.id
                ).exists()

                if mobile_exists:
                    return JsonResponse({
                        'message': 'Customer with this mobile number is Already Exist.',
                        'statuscode': 400,
                        'status': 'Failed'
                    }, status=400)

        # ==========================================
        # SAVE
        # ==========================================

        customer.save()

        # ==========================================
        # RESPONSE
        # ==========================================

        return JsonResponse({
            'message': 'Customer is updated successfully',
            'statuscode': 200,
            'status': 'Success',
        }, status=200)

    # ==========================================
    # CUSTOMER NOT FOUND
    # ==========================================

    except models.Customer.DoesNotExist:

        return JsonResponse({
            'message': 'Customer not found',
            'statuscode': 404,
            'status': 'Failed'
        }, status=404)

    # ==========================================
    # GENERAL ERROR
    # ==========================================

    except Exception as e:

        print(
            "Customer update error:",
            str(e),
            flush=True
        )

        return JsonResponse({
            'message': 'Customer update failed',
            'statuscode': 500,
            'status': 'Failed',
            'error': str(e)
        }, status=500)


@csrf_exempt
def search_product(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)

    search = python_data.get('search')
    
    list_data = []
    product_result = models.Product.objects.filter(product_name__icontains=search)
    # serialiser = ProductSerializer(product_result, many=True)
    # list_data = serialiser.data
    for product in product_result:
        data = {}
        id = product.id    
        product_name = product.product_name
        data.update({'id':id, 'product_name':product_name})
        list_data.append(data)

    response_data = {
        "statuscode":200,
        "status":"Success",
        'data': list_data
        # 'series': serializer_series.data
    }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def product_detail(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)

    id = python_data.get('id')
    check_product =  models.Product.objects.filter(id = id).count()
    if check_product == 1: 
        product = models.Product.objects.get(id = id)
        serialiser = ProductSerializer(product)

        response_data = {
            "statuscode":200,
            "status":"Success",
            'data': serialiser.data
            # 'series': serializer_series.data
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')
    else:
        response_data = {
            "statuscode":406,
            "status":"Error",
            'message': "Something Went Wrong!"
            # 'series': serializer_series.data
        }
        json_data = JSONRenderer().render(response_data)
        return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def product_sale_review(request):
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    product_list = python_data.get('product_list')    
    customer  = python_data.get('customer')    
    get_state = models.Customer.objects.filter(id = customer).values_list('state', flat=True)[0]
    list_product = []
    list_gst = []
    list_price = []
    list_price_before_gst = []
    for product in product_list:
        product_dict = {}
        product_id = product.get('product_id')
        quantity = product.get('quantity')
        selling_price = product.get('selling_price')
        product_price = round(float(quantity) * float(selling_price), 2)
        product_dict.update({'product_id':product_id, "quantity":quantity, 'selling_price':selling_price, "product_price":product_price})

        
        list_price_before_gst.append(product_price)
        list_product.append(product_dict)


    total_price_before_gst = round(sum(list_price_before_gst), 2)

    product_sgst = round(float(total_price_before_gst) * 0.09, 2)
    product_cgst = round(float(total_price_before_gst) * 0.09, 2)
    product_igst = round(float(total_price_before_gst) * 0.18, 2)
    
    if get_state == 'Gujarat':
        outside = False
    else:
        outside = True
    
    total_price = round(total_price_before_gst + product_igst)

    response_data = {
        "statuscode":200,
        "status":"Success",
        "list_product":list_product,
        "total_price_before_gst":total_price_before_gst,
        "product_sgst" : product_sgst,
        "product_cgst" : product_cgst,
        "product_igst" : product_igst,
        "outside" : outside,
        "total_price":total_price
    }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')
   

@csrf_exempt
def product_sale_create(request):
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    print(python_data, 'Cjeck Python data')
    customer = python_data.get('customer')
    date = python_data.get('date')
    review = python_data.get('review')
    total_sgst = python_data.get('total_sgst')
    total_cgst = python_data.get('total_cgst')
    total_igst = python_data.get('total_igst', None)
    amount_before_tax = python_data.get('amount_before_tax')
    grand_total = python_data.get('grand_total')
    invoice = python_data.get('invoice')
    
    
    bill_create = models.ProductBill.objects.create(
        customer_id = customer, 
        invoice = invoice,
        date = date,
        review = review,
        total_sgst = total_sgst,
        total_cgst = total_cgst,
        total_igst = total_igst,
        amount_before_tax = amount_before_tax,
        grand_total = grand_total
        )
    bill_create.save()


    for count_product in range(0,20):
        product = 'product_' + str(count_product)
        selling_price = 'selling_price_' + str(count_product)
        quantity = 'quantity_' + str(count_product)
        final_price = 'final_price_' + str(count_product)
        product_sgst = 'product_sgst_' + str(count_product)
        product_cgst = 'product_cgst_' + str(count_product)
        product_igst = 'product_igst_' + str(count_product)

        # print(subtitle, 'aflahdfa')
        if python_data.get(product) and python_data.get(selling_price) and python_data.get(quantity) and python_data.get(final_price):
            product_value = python_data.get(product)
            selling_price_value = python_data.get(selling_price)
            quantity_value = python_data.get(quantity)
            final_price_value = python_data.get(final_price)
            product_sgst_value = python_data.get(product_sgst)
            product_cgst_value = python_data.get(product_cgst)
            product_igst_value = python_data.get(product_igst)
            
            sale = models.ProductSale.objects.create(
                product_id = product_value, 
                invoice_id = bill_create.id, 
                quantity = quantity_value,
                selling_price = selling_price_value,
                final_price = final_price_value,
                product_sgst = product_sgst_value,
                product_cgst = product_cgst_value,
                product_igst = product_igst_value
            )
            sale.save()
            
            count_product += 1
        else:
            break 

    response_data = {
        "statuscode":200,
        "status":"Success",
        "message":"Bill Generated Successfully."
    }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')
    




@csrf_exempt
def product_sale_update(request):
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    print(python_data, 'Cjeck Python data')
    customer = python_data.get('customer')
    invoice = python_data.get('invoice')
    date = python_data.get('date')
    review = python_data.get('review')
    total_sgst = python_data.get('total_sgst')
    total_cgst = python_data.get('total_cgst')
    total_igst = python_data.get('total_igst', None)
    amount_before_tax = python_data.get('amount_before_tax')
    grand_total = python_data.get('grand_total')
    id= python_data.get('id')
    
    
    bill_create = models.ProductBill.objects.get(id = id)
    bill_create.date = python_data.get('date', bill_create.date)
    bill_create.invoice = python_data.get('invoice', bill_create.invoice)
    
    bill_create.review = python_data.get('review', bill_create.review)
    bill_create.total_sgst = python_data.get('total_sgst', bill_create.total_sgst)
    bill_create.total_cgst = python_data.get('total_cgst', bill_create.total_cgst)
    bill_create.total_igst = python_data.get('total_igst', bill_create.total_igst)
    bill_create.amount_before_tax = python_data.get('amount_before_tax', bill_create.amount_before_tax)
    bill_create.grand_total = python_data.get('grand_total', bill_create.grand_total)
    bill_create.save()
    
    get_invoice_id = models.ProductBill.objects.filter(customer_id = customer, invoice = invoice).values_list('id', flat=True)[0]
    print(get_invoice_id, 'get_invoice_id')
    for count_product in range(0,20):
        product = 'product_' + str(count_product)
        selling_price = 'selling_price_' + str(count_product)
        quantity = 'quantity_' + str(count_product)
        final_price = 'final_price_' + str(count_product)
        product_sgst = 'product_sgst_' + str(count_product)
        product_cgst = 'product_cgst_' + str(count_product)
        product_igst = 'product_igst_' + str(count_product)

        # print(subtitle, 'aflahdfa')
        if python_data.get(product) and python_data.get(selling_price) and python_data.get(quantity) and python_data.get(final_price):
            product_value = python_data.get(product)
            selling_price_value = python_data.get(selling_price)
            quantity_value = python_data.get(quantity)
            final_price_value = python_data.get(final_price)
            product_sgst_value = python_data.get(product_sgst)
            product_cgst_value = python_data.get(product_cgst)
            product_igst_value = python_data.get(product_igst)
            check_product = models.ProductSale.objects.filter(product_id = product_value, invoice_id = get_invoice_id).count()
            if check_product == 0:
                sale = models.ProductSale.objects.create(
                    product_id = product_value, 
                    invoice_id = get_invoice_id, 
                    quantity = quantity_value,
                    selling_price = selling_price_value,
                    final_price = final_price_value,
                    product_sgst = product_sgst_value,
                    product_cgst = product_cgst_value,
                    product_igst = product_igst_value
                )
                sale.save()
            
            elif check_product == 1:
                product_data_id = models.ProductSale.objects.filter(product_id = product_value, invoice_id = get_invoice_id).values_list('id', flat=True)[0]
                sale = models.ProductSale.objects.get(id = product_data_id)
                sale.quantity=quantity_value
                sale.selling_price=selling_price_value
                sale.final_price=final_price_value
                sale.product_sgst=product_sgst_value
                sale.product_cgst=product_cgst_value
                sale.product_igst=product_igst_value
                sale.save()
            else:
                pass

            count_product += 1
        else:
            break 

    response_data = {
        "statuscode":200,
        "status":"Success",
        "message":"Bill Generated Successfully."
    }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')
    

# @csrf_exempt
# def all_product_sale_detail(request):
#     sale = models.ProductSale.objects.all().order_by('-id')
#     serialiser = ProductSaleSerializer(sale, many=True)
   
#     response_data = {
#         "statuscode":200,
#         "status":"Success",
#         "data":serialiser.data
#     }
#     json_data = JSONRenderer().render(response_data)
#     return HttpResponse(json_data, content_type= 'application/json')



# @csrf_exempt
# def all_product_sale_detail(request):

#     list_invoice = models.ProductBill.objects.all().order_by('-id')
#     list_final_price = []
#     list_data = []
#     list_total_price = []
#     list_all_transaction= []
#     for invoice in list_invoice:
#         print(invoice.customer, 'Check customer ')
#         list_data_get = []
        

        
#         product_list = models.ProductSale.objects.filter(invoice = invoice.id)
#         final_price = models.ProductBill.objects.filter(id = invoice.id).values_list('grand_total', flat=True)[0]
#         list_final_price.append(float(final_price))
#         for product in product_list:
#             dict_data = {}

#             product_serialiser = ProductProductSaleSerializer(product)
#             data = product_serialiser.data
#             list_data_get.append(data)
#         list_data_get = len(list_data_get)
#         serialiser_customer = CustomerSerializer(invoice.customer)
#         print(invoice.total_igst, 'invoice.total_igstinvoice.total_igst', invoice.total_sgst)
#         if invoice.total_igst != "" or float(invoice.total_igst) != 0 :
#             total_price = float(invoice.total_igst) + float(invoice.amount_before_tax)
#         else:
#             total_price = float(invoice.total_sgst) + float(invoice.total_cgst) + float(invoice.amount_before_tax)

        
#         list_total_price.append(total_price)
#         dict_data.update({"invoice":invoice.invoice, "data":list_data_get, 'invoice_amount':final_price, 'date':invoice.date,\
#             "total_sgst":invoice.total_sgst, "total_cgst":invoice.total_cgst, "customer":serialiser_customer.data,"total_igst":invoice.total_igst,\
#                 "amount_before_tax":invoice.amount_before_tax, 'total_price':total_price})
#         list_data.append(dict_data)

#     all_transaction = models.Transaction.objects.all().order_by('-id')
#     transaction_serialiser = TransactionSerializer(all_transaction, many=True)

#     list_amount = []
#     for transaction in all_transaction:
#         amount= models.Transaction.objects.filter(id = transaction.id).values_list('amount', flat=True)[0]
#         list_amount.append(float(amount))
#     print(list_amount, 'list_amount')


#     total_collected = round(sum(list_amount))
#     total_sales = round(sum(list_total_price))
#     total_pending_amount = round(total_sales - total_collected)
#     response_data = {
#         "statuscode":200,
#         "status":"Success",
#         "total_collected" : total_collected,
#         "total_pending_amount" : total_pending_amount,
#         "total_sales":total_sales,
#         "data":list_data
#     }
#     json_data = JSONRenderer().render(response_data)
#     return HttpResponse(json_data, content_type= 'application/json')




@csrf_exempt
def all_product_sale_detail(request):

    # ---------------------------------------------------------
    # GET ALL INVOICES
    # ---------------------------------------------------------
    list_invoice = models.ProductBill.objects.all().order_by('-id')

    list_data = []
    list_final_price = []
    list_total_price = []

    # ---------------------------------------------------------
    # INVOICE / SALES DATA
    # ---------------------------------------------------------
    for invoice in list_invoice:

        print(invoice.customer, 'Check customer')

        # -----------------------------------------------------
        # PRODUCT COUNT FOR THIS INVOICE
        # -----------------------------------------------------
        product_list = models.ProductSale.objects.filter(
            invoice=invoice.id
        )

        product_data = []

        for product in product_list:
            product_serializer = ProductProductSaleSerializer(product)
            product_data.append(product_serializer.data)

        # Only count products
        product_count = len(product_data)

        # -----------------------------------------------------
        # INVOICE GRAND TOTAL
        # -----------------------------------------------------
        final_price = invoice.grand_total or 0

        try:
            final_price = float(final_price)
        except (ValueError, TypeError):
            final_price = 0

        list_final_price.append(final_price)

        # -----------------------------------------------------
        # CUSTOMER
        # -----------------------------------------------------
        customer_data = CustomerSerializer(invoice.customer).data

        # -----------------------------------------------------
        # TAX VALUES
        # Safely handle:
        # ""
        # None
        # "0"
        # 0
        # "9540"
        # -----------------------------------------------------
        try:
            igst = float(invoice.total_igst or 0)
        except (ValueError, TypeError):
            igst = 0

        try:
            sgst = float(invoice.total_sgst or 0)
        except (ValueError, TypeError):
            sgst = 0

        try:
            cgst = float(invoice.total_cgst or 0)
        except (ValueError, TypeError):
            cgst = 0

        try:
            amount_before_tax = float(invoice.amount_before_tax or 0)
        except (ValueError, TypeError):
            amount_before_tax = 0

        print(
            igst,
            'invoice.total_igst',
            sgst,
            'invoice.total_sgst',
            cgst,
            'invoice.total_cgst',
            amount_before_tax,
            'amount_before_tax'
        )

        # -----------------------------------------------------
        # TOTAL PRICE
        #
        # If IGST exists:
        #     amount_before_tax + IGST
        #
        # Otherwise:
        #     amount_before_tax + SGST + CGST
        # -----------------------------------------------------
        if igst != 0:
            total_price = igst + amount_before_tax
        else:
            total_price = sgst + cgst + amount_before_tax

        list_total_price.append(total_price)

        # -----------------------------------------------------
        # RESPONSE DATA
        # -----------------------------------------------------
        dict_data = {
            "invoice": invoice.invoice,
            "data": product_count,
            "invoice_amount": final_price,
            "date": invoice.date,
            "total_sgst": invoice.total_sgst,
            "total_cgst": invoice.total_cgst,
            "customer": customer_data,
            "total_igst": invoice.total_igst,
            "amount_before_tax": invoice.amount_before_tax,
            "total_price": total_price,
        }

        list_data.append(dict_data)

    # ---------------------------------------------------------
    # TRANSACTIONS
    # ---------------------------------------------------------
    all_transaction = models.Transaction.objects.all().order_by('-id')

    # Keep serializer if you need it later
    transaction_serializer = TransactionSerializer(
        all_transaction,
        many=True
    )

    list_amount = []

    for transaction in all_transaction:

        try:
            amount = float(transaction.amount or 0)
        except (ValueError, TypeError):
            amount = 0

        list_amount.append(amount)

    print(list_amount, 'list_amount')

    # ---------------------------------------------------------
    # TOTALS
    # ---------------------------------------------------------
    total_collected = round(sum(list_amount))
    total_sales = round(sum(list_total_price))
    total_pending_amount = round(
        total_sales - total_collected
    )

    # ---------------------------------------------------------
    # FINAL RESPONSE
    # ---------------------------------------------------------
    response_data = {
        "statuscode": 200,
        "status": "Success",
        "total_collected": total_collected,
        "total_pending_amount": total_pending_amount,
        "total_sales": total_sales,
        "data": list_data,
    }

    json_data = JSONRenderer().render(response_data)

    return HttpResponse(
        json_data,
        content_type='application/json'
    )




@csrf_exempt
def customer_details(request):
    # id = request.POST['id']
    json_data = request.body
    stream = io.BytesIO(json_data)
    python_data = JSONParser().parse(stream)
    id = python_data.get('id')
    check_customer = models.Customer.objects.filter(id = id).count()
    if check_customer == 1:
        customer = models.Customer.objects.get(id = id)
        customer_serialiser = CustomerSerializer(customer)

        list_invoice = models.ProductBill.objects.filter(customer = id).order_by('-id')
        list_final_price = []
        list_data = []

        for invoice in list_invoice:
            list_data_get = []
            
            product_list = models.ProductSale.objects.filter(invoice = invoice.id)
            final_price = models.ProductBill.objects.filter(id = invoice.id).values_list('grand_total', flat=True)[0]
            list_final_price.append(float(final_price))
            for product in product_list:
                dict_data = {}

                product_serialiser = ProductProductSaleSerializer(product)
                data = product_serialiser.data
                list_data_get.append(data)

            dict_data.update({"invoice":invoice.invoice, "invoice_id":invoice.id,  "data":list_data_get, 'invoice_amount':final_price, 'date':invoice.date,\
                "total_sgst":invoice.total_sgst, "total_cgst":invoice.total_cgst, "total_igst":invoice.total_igst, "amount_before_tax":invoice.amount_before_tax})
            list_data.append(dict_data)

        all_transaction = models.Transaction.objects.filter(customer = id).order_by('-id')
        transaction_serialiser = TransactionSerializer(all_transaction, many=True)

        list_amount = []
        for transaction in all_transaction:
            amount= models.Transaction.objects.filter(id = transaction.id).values_list('amount', flat=True)[0]
            list_amount.append(float(amount))
        total_final_price = float(sum(list_final_price))
        total_transaction = float(sum(list_amount))
        pending_amount = total_final_price - total_transaction

    response_data = {
        "statuscode":200,
        "status":"Success",
        "customer":customer_serialiser.data,
        "product_list":list_data,
        "transaction_history":transaction_serialiser.data,
        "total_amount":total_final_price,
        "total_transaction":total_transaction,
        "pending_amount":pending_amount
    }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def transaction_create(request):
    customer = request.POST['customer']
    # receiver = request.POST['receiver', None]
    mode_of_payment = request.POST['mode_of_payment']
    amount = request.POST['amount']
    date = request.POST['date']

    check_customer = models.Customer.objects.filter(id = customer).count()
    if check_customer == 1:
        transaction = models.Transaction.objects.create(
            customer_id = customer, 
            # receiver_id = receiver,
            amount = amount,
            mode_of_payment = mode_of_payment,
            date = date
        )
        transaction.save()

    response_data = {
        "statuscode":200,
        "status":"Success",
        "message":"Transaction Completed!"
    }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')



@csrf_exempt
def total_user(request):
    if (request.method == "POST"):
        year = request.POST['year']
        now = datetime.now()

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
        
        jan_month = models.Customer.objects.filter(created_at__gte = jan_start, created_at__lte=jan_end).count()
        feb_month = models.Customer.objects.filter(created_at__gte = feb_start, created_at__lte=feb_end).count()
        march_month = models.Customer.objects.filter(created_at__gte = march_start, created_at__lte=march_end).count()
        april_month = models.Customer.objects.filter(created_at__gte = april_start, created_at__lte=april_end).count()
        may_month = models.Customer.objects.filter(created_at__gte = may_start, created_at__lte=may_end).count()
        june_month = models.Customer.objects.filter(created_at__gte = june_start, created_at__lte=june_end).count()
        july_month = models.Customer.objects.filter(created_at__gte = july_start, created_at__lte=july_end).count()
        august_month = models.Customer.objects.filter(created_at__gte = august_start, created_at__lte=august_end).count()
        sept_month = models.Customer.objects.filter(created_at__gte = sept_start, created_at__lte=sept_end).count()
        oct_month = models.Customer.objects.filter(created_at__gte = oct_start, created_at__lte=oct_end).count()
        nov_month = models.Customer.objects.filter(created_at__gte = nov_start, created_at__lte=nov_end).count()
        dec_month = models.Customer.objects.filter(created_at__gte = dec_start, created_at__lte=dec_end).count()
        
        user = [jan_month, feb_month, march_month, april_month, may_month, june_month, july_month, august_month, sept_month, oct_month, nov_month, dec_month]
        total = sum(user) 
    
                    
        res = {
            'statuscode' : 200,
            "status":"true",
            'user': user,
            'total_user': total
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def sales_dashboard(request):
    if (request.method == "POST"):
        year = request.POST['year']
        now = datetime.now()
        print(year, 'year')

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

        ## Daily sale 
        current_date_data = now.strftime('%Y-%m-%d')
        list_daily_sale = []
        daily_sale = models.ProductBill.objects.filter(date = current_date_data).values_list('grand_total', flat=True)
        for sale in daily_sale:
            list_daily_sale.append(float(sale))
        daily_sales = float(sum(list_daily_sale))
        
        
        sale_jan_month = models.ProductBill.objects.filter(created_at__gte = jan_start, created_at__lte=jan_end).values_list('grand_total', flat=True)
        list_jan_data = []
        for jan in sale_jan_month:
            list_jan_data.append(float(jan))
        total_jan = float(sum(list_jan_data))
        
        sale_feb_month = models.ProductBill.objects.filter(created_at__gte = feb_start, created_at__lte=feb_end).values_list('grand_total', flat=True)
        list_feb_data = []
        for feb in sale_feb_month:
            list_feb_data.append(float(feb))
        total_feb = float(sum(list_feb_data))

        sale_march_month = models.ProductBill.objects.filter(created_at__gte = march_start, created_at__lte=march_end).values_list('grand_total', flat=True)
        list_march_data = []
        for march in sale_march_month:
            list_march_data.append(float(march))
        total_march = float(sum(list_march_data))

        sale_april_month = models.ProductBill.objects.filter(created_at__gte = april_start, created_at__lte=april_end).values_list('grand_total', flat=True)
        list_april_data = []
        for april in sale_april_month:
            list_april_data.append(float(april))
        total_april = float(sum(list_april_data))

        sale_may_month = models.ProductBill.objects.filter(created_at__gte = may_start, created_at__lte=may_end).values_list('grand_total', flat=True)
        list_may_data = []
        for may in sale_may_month:
            list_may_data.append(float(may))
        total_may = float(sum(list_may_data))
        
        sale_june_month = models.ProductBill.objects.filter(created_at__gte = june_start, created_at__lte=june_end).values_list('grand_total', flat=True)
        list_june_data = []
        for june in sale_june_month:
            list_june_data.append(float(june))
        total_june = float(sum(list_june_data))
        
        sale_july_month = models.ProductBill.objects.filter(created_at__gte = july_start, created_at__lte=july_end).values_list('grand_total', flat=True)
        list_july_data = []
        for july in sale_july_month:
            list_july_data.append(float(july))
        total_july = float(sum(list_july_data))
        
        sale_august_month = models.ProductBill.objects.filter(created_at__gte = august_start, created_at__lte=august_end).values_list('grand_total', flat=True)
        list_august_data = []
        for august in sale_august_month:
            list_august_data.append(float(august))
        total_august = float(sum(list_august_data))
        
        
        sale_sept_month = models.ProductBill.objects.filter(created_at__gte = sept_start, created_at__lte=sept_end).values_list('grand_total', flat=True)
        list_sept_data = []
        for sept in sale_sept_month:
            list_sept_data.append(float(sept))
        total_sept = float(sum(list_sept_data))
        
        sale_oct_month = models.ProductBill.objects.filter(created_at__gte = oct_start, created_at__lte=oct_end).values_list('grand_total', flat=True)
        list_oct_data = []
        for oct in sale_oct_month:
            list_oct_data.append(float(oct))
        total_oct = float(sum(list_oct_data))
        
        sale_nov_month = models.ProductBill.objects.filter(created_at__gte = nov_start, created_at__lte=nov_end).values_list('grand_total', flat=True)
        list_nov_data = []
        for nov in sale_nov_month:
            list_nov_data.append(float(nov))
        total_nov = float(sum(list_nov_data))
        
        sale_dec_month = models.ProductBill.objects.filter(created_at__gte = dec_start, created_at__lte=dec_end).values_list('grand_total', flat=True)
        list_dec_data = []
        for dec in sale_dec_month:
            list_dec_data.append(float(dec))
        total_dec = float(sum(list_dec_data))
        
        montly_sales = [total_jan, total_feb, total_march, total_april, total_may, total_june, total_july, total_august, total_sept, total_oct, total_nov, total_dec]
        print(montly_sales, 'montly_sales')
        total_sale = float(sum(montly_sales))
        get_data = models.dailyRevenueDate.objects.filter(id = 1).values_list('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')
        
        for data in get_data:
            list_weekly_data = []
            for date in data:
                print(date, 'date')
                list_data = []
                transaction_data = models.ProductBill.objects.filter(date = date).values_list('grand_total', flat = True)
                for transaction in transaction_data:
                    list_data.append(float(transaction))
                addition = float(sum(list_data))
                # print(addition)
                list_weekly_data.append(addition)
        total_weekly_sale = sum(list_weekly_data)
        print(total_weekly_sale, 'total_weekly_sale')       
        res = {
            'statuscode' : 200,
            "status":"true",
            'daily_sales':daily_sales,
            'montly_sales':montly_sales,
            'weekly_sales':list_weekly_data,
            "total_sale":total_sale,
            "total_weekly_sale":total_weekly_sale
            }
        json_data = JSONRenderer().render(res)
        return HttpResponse(json_data, content_type= 'application/json')

# @csrf_exempt
# def price_calculate(request):
            
#     python_data = JSONParser().parse(io.BytesIO(request.body))
#     price = python_data.get('price')
#     quantity = python_data.get('quantity')

#     check_customer = models.Customer.objects.filter(id = customer).count()
#     if check_customer == 1:
#         transaction = models.Transaction.objects.create(
#             customer_id = customer, 
#             receiver_id = receiver,
#             amount = amount,
#             mode_of_payment = mode_of_payment,
#             date = date
#         )
#         transaction.save()

#     response_data = {
#         "statuscode":200,
#         "status":"Success",
#         "message":"Transaction Completed!"
#     }
#     json_data = JSONRenderer().render(response_data)
#     return HttpResponse(json_data, content_type= 'application/json')


@csrf_exempt
def dashboard_count(request):
    total_parties = models.Customer.objects.count()
    total_products = models.Product.objects.count()
    total_sales = models.ProductBill.objects.count()
    daily_sales = models.ProductBill.objects.filter(
        created_at__date=date.today()
    ).count()
    print("Check API ")
    response_data = {
        "statuscode":200,
        "status":"Success",
        "total_parties": total_parties,
        "total_products": total_products,
        "total_sales": total_sales,
        "daily_sales": daily_sales
    }
    json_data = JSONRenderer().render(response_data)
    return HttpResponse(json_data, content_type= 'application/json')



def decimal_value(value):
    if value in [None, '']:
        return Decimal('0')

    try:
        return Decimal(str(value).replace(',', '').strip())
    except (InvalidOperation, ValueError, TypeError):
        return Decimal('0')

@csrf_exempt
def customer_statement(request):

    try:
        python_data = JSONParser().parse(io.BytesIO(request.body))

        customer_id = python_data.get('customer')
        start_date = python_data.get('start_date')
        end_date = python_data.get('end_date')

        # ==========================================
        # VALIDATION
        # ==========================================

        if not customer_id:
            return JsonResponse({
                'status': 'Failed',
                'statuscode': 400,
                'message': 'customer is required'
            }, status=400)

        if not start_date:
            return JsonResponse({
                'status': 'Failed',
                'statuscode': 400,
                'message': 'start_date is required'
            }, status=400)

        if not end_date:
            return JsonResponse({
                'status': 'Failed',
                'statuscode': 400,
                'message': 'end_date is required'
            }, status=400)

        # ==========================================
        # CUSTOMER
        # ==========================================

        customer = models.Customer.objects.get(
            id=customer_id
        )

        # ==========================================
        # DATE FILTERS
        # ==========================================

        bill_filter = {
            'customer': customer,
            'date__gte': start_date,
            'date__lte': end_date,
        }

        transaction_filter = {
            'customer': customer,
            'date__gte': start_date,
            'date__lte': end_date,
        }

        # ==========================================
        # PRODUCT BILLS / INVOICES
        # ==========================================

        bills = models.ProductBill.objects.filter(
            **bill_filter
        ).order_by('created_at')

        bill_data = []

        total_billed = Decimal('0')

        for bill in bills:

            grand_total = decimal_value(
                bill.grand_total
            )

            total_billed += grand_total

            # ==========================================
            # PRODUCTS BELONGING TO THIS INVOICE
            # ==========================================

            sales = models.ProductSale.objects.filter(
                invoice=bill
            ).select_related(
                'product',
                'product__product_category'
            )

            product_data = []

            for sale in sales:
                product = sale.product
                product_data.append({
                    'id': sale.id,
                    'product_id': ( product.id if product else None),
                    'product_name': ( product.product_name if product else None),
                    'product_category': (product.product_category.id if product and product.product_category else None),
                    'HSN': (product.HSN if product else None),
                    'gst_rate': (product.gst_rate if product else None),
                    'unit_of_measure': (product.unit_of_measure if product else None),
                    'quantity': sale.quantity,
                    'selling_price': sale.selling_price,
                    'final_price': sale.final_price,
                    'product_sgst': sale.product_sgst,
                    'product_cgst': sale.product_cgst,
                    'product_igst': sale.product_igst,
                })
            # ==========================================
            # BILL DATA
            # ==========================================

            bill_data.append({
                'id': bill.id,
                'invoice': bill.invoice,
                'date': bill.date,
                'review': bill.review,
                'total_sgst': bill.total_sgst,
                'total_cgst': bill.total_cgst,
                'total_igst': bill.total_igst,
                'amount_before_tax': bill.amount_before_tax,
                'grand_total': bill.grand_total,
                # Uncomment if you want products
                # in the response
                #
                # 'products': product_data,
            })

        # ==========================================
        # TRANSACTIONS / PAYMENTS
        # ==========================================

        transactions = models.Transaction.objects.filter(
            **transaction_filter
        ).select_related(
            'receiver'
        ).order_by('id')
        transaction_data = []
        total_paid = Decimal('0')
        for transaction in transactions:
            amount = decimal_value(
                transaction.amount
            )
            total_paid += amount
            transaction_data.append({
                'id': transaction.id,
                'receiver_id': (
                    transaction.receiver.id
                    if transaction.receiver
                    else None
                ),
                'mode_of_payment': (
                    transaction.mode_of_payment
                ),
                'amount': transaction.amount,
                'date': transaction.date,
            })
        pending_amount = (total_billed - total_paid)
        response = {
            'status': 'Success',
            'statuscode': 200,
            'customer': {
                'id': customer.id,
                'name': customer.name,
                'email': customer.email,
                'mobileNumber': customer.mobileNumber,
                'state': customer.state,
                'city': customer.city,
                'GST': customer.GST,
                'address': customer.address,
                'pincode': customer.pincode,
                'state_code': customer.state_code,
                'delivery_state': customer.delivery_state,
                'delivery_state_code': (customer.delivery_state_code),
                'delivery_city': (customer.delivery_city),
                'delivery_address': (customer.delivery_address),
                'delivery_pincode': (customer.delivery_pincode),
            },
            # ==========================================
            # DATE RANGE
            # ==========================================
            'start_date': start_date,
            'end_date': end_date,
            # ==========================================
            # TOTALS
            # ==========================================
            'total_amount': str(total_billed),
            'transaction_amount': str(total_paid),
            'pending_amount': str(pending_amount),
            # ==========================================
            # STATEMENTS
            # ==========================================
            'bill_statement': bill_data,
            'transaction_statement': transaction_data,
        }
        return JsonResponse(
            response,
            status=200
        )
    # ==========================================
    # CUSTOMER NOT FOUND
    # ==========================================

    except models.Customer.DoesNotExist:
        return JsonResponse({
            'status': 'Failed',
            'statuscode': 404,
            'message': 'Customer not found'
        }, status=404)

    # ==========================================
    # INVALID JSON
    # ==========================================

    except ValueError:

        return JsonResponse({
            'status': 'Failed',
            'statuscode': 400,
            'message': 'Invalid JSON data'
        }, status=400)

    # ==========================================
    # OTHER ERRORS
    # ==========================================

    except Exception as e:

        return JsonResponse({
            'status': 'Failed',
            'statuscode': 500,
            'message': str(e)
        }, status=500)