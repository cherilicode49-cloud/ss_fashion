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


@csrf_exempt
def category_create(request):
    return _create_named_entity(request, models.Category, CategorySerializer, 'category_name', 'Category')



@csrf_exempt
def category_update(request):
    return _update_named_entity(
        request,
        models.Category,
        'category_name',
        'Category is Updated Successfully',
        'Category Alreaty Exist!',
    )



@csrf_exempt
def category_delete(request):
    return _delete_entity(request, models.Category, 'Category is Deleted Successfully.')



@api_view(['POST'])
def all_category_list(request):
    if request.method == "POST":
        return _list_all_entities(models.Category, CategorySerializer)



@csrf_exempt
def unit_create(request):
    return _create_named_entity(request, models.Unit, UnitSerializer, 'unit_name', 'Unit')



@csrf_exempt
def unit_update(request):
    return _update_named_entity(
        request,
        models.Unit,
        'unit_name',
        'unit is Updated Successfully',
        'unit Alreaty Exist!',
    )



@csrf_exempt
def unit_delete(request):
    return _delete_entity(request, models.Unit, 'unit is Deleted Successfully.')



@api_view(['POST'])
def all_unit_list(request):
    if request.method == "POST":
        return _list_all_entities(models.Unit, UnitSerializer)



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
            logger.debug("%s %s", python_data, 'python data')
            serializer = ProductSerializer(data= python_data)
            if serializer.is_valid():
                logger.debug("%s", True)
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
            logger.debug("%s %s", serializer.errors, 'Check Error')
            res = {'message' : 'Data is not Valid.', 'Error': serializer.errors }
            return _json_response(res)

        res = {'message' : 'Product with this name is Already Exist.'}
        return _json_response(res)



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
        logger.debug("%s %s", python_data, 'python_datapython_data')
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
            return _json_response(res)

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
                return _json_response(res)
            if check_product_name == 1:
                res = {
                    'message' : 'Product with this name is Already Exist.',
                    'statuscode' : 406, 
                    'status' : "Error", 
                    }
                return _json_response(res)

        else:      
            res = {'message' : 'Product with this name is Already Exist.'}
            return _json_response(res)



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



@csrf_exempt
def search_product(request):
    python_data = _parse_json_body(request)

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
    return _json_response(response_data)



@csrf_exempt
def product_detail(request):
    python_data = _parse_json_body(request)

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
        return _json_response(response_data)
    else:
        response_data = {
            "statuscode":406,
            "status":"Error",
            'message': "Something Went Wrong!"
            # 'series': serializer_series.data
        }
        return _json_response(response_data)

