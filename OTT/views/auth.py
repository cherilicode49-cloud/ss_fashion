import io
import logging
import math
import random
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation

from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework import permissions, status, views
from rest_framework.decorators import api_view, permission_classes
from rest_framework.parsers import JSONParser
from rest_framework.renderers import JSONRenderer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken

from OTT import models, serializer
from OTT.serializer import (
    CategorySerializer,
    CustomerSerializer,
    LoginSerializer,
    ProductProductSaleSerializer,
    ProductSerializer,
    TransactionSerializer,
    UnitSerializer,
    UserDetailsSerializer,
    UserForgotPasswordSerializer,
    UserRegisterSerializer,
    UserRoleSerializer,
    WebLoginSerializer,
    forgotOTPSerializer,
)
from OTT.views.common import (
    _create_named_entity,
    _delete_entity,
    _json_response,
    _list_all_entities,
    _merge_post_and_files,
    _parse_json_body,
    _update_named_entity,
    logger,
)


class LoginView(views.APIView):
    # This view should be accessible also for unauthenticated users.
    permission_classes = (permissions.AllowAny,)

    @csrf_exempt
    def post(self, request, format=None):
        data=self.request.data
        logger.debug("%s %s", data, 'dskjagasjkdg')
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
                    logger.debug("%s %s", response_data, 'True')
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
                    logger.debug("%s %s", user, 'user sdfskdfh')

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
                    logger.debug("%s %s", response_data, 'True1')
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)

                elif check_user == 0:
                    response_data = {
                                "statuscode":404,
                                "status": "Data Not Found.",
                                "message": "Email is not Register."
                            }
                    return Response(response_data, status=status.HTTP_202_ACCEPTED)
        except Exception:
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
            logger.debug("%s %s", response_data, 'True2')
            return Response(response_data, status=status.HTTP_202_ACCEPTED)
            
        except Exception:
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
            logger.debug("%s %s", response_data, 'True2')
            return Response(response_data, status=status.HTTP_202_ACCEPTED)
        except Exception:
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
            logger.debug("%s %s", response_data, 'True3')
            
            return Response(response_data, status=status.HTTP_202_ACCEPTED)
            
        except Exception:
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
            logger.debug("%s %s", response_data, 'True2')
            return Response(response_data, status=status.HTTP_202_ACCEPTED)
            
        except Exception:
            pass



class RegisterAPIView(APIView):
    serializer_class = serializer.UserRegisterSerializer
    serializer_user = serializer.UserSerializer
    # serializer_userRight = serializer.UserRightSerializer

    # @csrf_exempt
    def post(self, request, format=None):
        python_data = _parse_json_body(request)
        logger.debug("%s %s", python_data, '')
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
        except Exception:
            pass

        serializer = self.serializer_class(data = request.data)
        serializer_user = self.serializer_user(data = request.data)
        


        mobile_verify = models.UserDetail.objects.filter(mobileNumber = mobile).count()
        email_verify = models.UserDetail.objects.filter(email = email).count()

        mobile_number = str(countryCode) + ' ' + str(mobile) 

        logger.debug("%s %s %s", mobile_verify, email_verify, 'Cheril Count')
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

                logger.debug("%s %s", True, 'Cheril')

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
                logger.debug("%s", '123')
                res = {
                    "statuscode":406,
                    "status":"Error",
                    'message' : 'This Mobile Number or Email is already Register.'}
                return _json_response(res)
        else:
            res = {
                    "statuscode":406,
                    "status":"Error",
                    'message' : 'This Mobile Number or Email is already Register.'}
            return _json_response(res)



@csrf_exempt
def verify_user(request) :
    python_data = _parse_json_body(request)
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
        
    return _json_response(res)



@csrf_exempt
def resend_otp(request) :
    python_data = _parse_json_body(request)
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
                
            return _json_response(res)



@csrf_exempt
def otp_verification(request) :
    python_data = _parse_json_body(request)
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
                        
                    return _json_response(res)
                res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
                return _json_response(res)

            res = {'message' : 'OTP is not matched.'}
            return _json_response(res)
        
        res = {'message' : 'OTP timeout.'}
        return _json_response(res)
    else:
        res = {'message' : 'Data Not Found.'}
        return _json_response(res)



@csrf_exempt
def forgot_password_send_otp(request) :
    python_data = _parse_json_body(request)
    username = str(python_data.get('username', None))
    digits = "0123456789"
    OTP = ""
    for i in range(4) :
        OTP += digits[math.floor(random.random() * 10)]

    logger.debug("%s", OTP)
    
    try:
        if username.isdigit():
            logger.debug("%s", True)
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
                logger.debug("%s", True)
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'message' : 'OTP send Successfully',
                    'OTP':OTP
                    }
                    
                return _json_response(res)
            
            res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
            return _json_response(res)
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
                logger.debug("%s", True)
                res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'message' : 'OTP send Successfully.',
                    'OTP':OTP
                    }
                    
                return _json_response(res)
            
            res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
            return _json_response(res)

    except models.UserDetail.DoesNotExist:
        msg = {'message': 'Enter Valid User.'}
        return _json_response(msg)



@csrf_exempt
def forgot_password_verify_otp(request) :
    python_data = _parse_json_body(request)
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
                    
            return _json_response(res)   
        else:
            res = {
                    "status":"Failed",
                    'message':"Username or OTP is wrong."
                    }
                    
            return _json_response(res)   
    else:
        verify_username_OTP = models.UserDetail.objects.filter(email= username, OTP = OTP).count()
    
        if verify_username_OTP == 1:
            res = {
                    'statuscode' : 200,
                    "status":"Success",
                    'message':"OTP Verify Successfully."
                    }
                    
            return _json_response(res)   
        else:
            res = {
                    "status":"Failed",
                    'message':"Username or OTP is wrong."
                    }
                    
            return _json_response(res)   



@csrf_exempt
def update_password(request) :
    python_data = _parse_json_body(request)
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
                
            return _json_response(res)   
        else:
            res = {
                    'message':"Password Not"
                    }
                    
            return _json_response(res)
    
        return HttpResponse(serializer.errors, content_type= 'application/json')
    else:
        res = {
                "status":"Failed",
                'message':"User not Found."
                }
                
        return _json_response(res)   



@csrf_exempt
def logout(request):
    python_data = _parse_json_body(request)
    deviceId = python_data.get('deviceId', None)
    user_id = python_data.get('user_id', None)
    logger.debug("%s %s", python_data, 'Cheril Logout')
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

            return _json_response(res)
        
        except models.Login.DoesNotExist:    
            res = {'message' : 'Data is not Valid.'}
            return _json_response(res)
        
    msg = {'message': 'Enter Valid Id.'}
    return _json_response(msg)



class ChangePasswordView(views.APIView):
    # This view should be accessible also for unauthenticated users.
    permission_classes = (permissions.AllowAny,)

    @csrf_exempt
    def post(self, request, format=None):
        data=self.request.data

        
        serializer = ChangePasswordSerializer(data=self.request.data,context={ 'request': self.request })
        serializer.is_valid(raise_exception=True)
        logger.debug("%s", serializer.is_valid(raise_exception=True))
        try:
            user_not = serializer.validated_data['user_not']  
            response_data = {
                    # 'refresh': str(refresh),
                    # 'access': str(refresh.access_token),
                    "statuscode":406,
                    "status": "Error",
                    "message": "Password is not Matched.",
                }
        except Exception:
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
        except Exception:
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
        except Exception:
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
        return _json_response(res)



class WebLoginView(views.APIView):
    # This view should be accessible also for unauthenticated users.
    permission_classes = (permissions.AllowAny,)

    @csrf_exempt
    def post(self, request, format=None):
        data=self.request.data
        
        username = data.get('username')
        now = datetime.now()
        current_time = now.strftime("%Y-%m-%d, %H:%M:%S")
        logger.debug("%s %s", current_time, 'current_time')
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

                    except Exception:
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
                    except Exception:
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
                    except Exception:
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
            logger.debug("%s", 'sdgsdgksh')
            check_user = User.objects.filter(email = username).count()
            logger.debug("%s", check_user)
            if check_user == 1:
                logger.debug("%s", 'dvzdffjfz,bf')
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
                        logger.debug("%s %s", user, 'User Details True conditon')
                        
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
                    except Exception:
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
                    except Exception:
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
                    except Exception:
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

