import io
import logging
import math
import random
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation

from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.db.models import Q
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


@csrf_exempt
def app_customer_list(request):
    if (request.method == "POST"):
        search = (request.GET.get('search') or '').strip()
        if not search:
            if request.content_type == 'application/json':
                try:
                    payload = _parse_json_body(request)
                    if isinstance(payload, dict):
                        search = str(payload.get('search') or '').strip()
                except Exception:
                    search = ''
            else:
                search = (request.POST.get('search') or '').strip()

        user_list = models.Customer.objects.all().order_by('-id')
        if search:
            user_list = user_list.filter(
                Q(name__icontains=search)
                | Q(mobileNumber__icontains=search)
                | Q(email__icontains=search)
                | Q(GST__icontains=search)
                | Q(city__icontains=search)
            )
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
                final_price = invoice.grand_total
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
        return _json_response(res)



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
        return _json_response(res)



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

        return _json_response(res)
    else:
        res = {
            'statuscode' : 406,
            "status":"Error",
            'message' : 'Something Went Wrong!'
            }
            
        return _json_response(res)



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
def customer_details(request):
    # id = request.POST['id']
    python_data = _parse_json_body(request)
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
            final_price = invoice.grand_total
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

        list_amount = [float(transaction.amount) for transaction in all_transaction]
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
    return _json_response(response_data)

