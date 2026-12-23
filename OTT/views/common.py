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

logger = logging.getLogger(__name__)


def _json_response(data):
    """Render a Python mapping as a JSON HttpResponse."""
    return HttpResponse(JSONRenderer().render(data), content_type='application/json')



def _parse_json_body(request):
    """Parse raw JSON request body into a Python dict."""
    return JSONParser().parse(io.BytesIO(request.body))



def _merge_post_and_files(request):
    """Combine uploaded files and POST fields into a single dictionary."""
    data = {}
    for key, value in request.FILES.items():
        data[key] = value
    for key, value in request.POST.items():
        data[key] = value
    return data



def _create_named_entity(request, model_cls, serializer_cls, field_name, entity_label):
    """Shared create handler for simple unique-name lookup entities (Category, Unit)."""
    if request.method == 'POST':
        name_value = request.POST[field_name]
        if model_cls.objects.filter(**{f'{field_name}__iexact': name_value}).count() == 0:
            serializer = serializer_cls(data={field_name: name_value})
            if serializer.is_valid():
                serializer.save()
                return _json_response({
                    'message': f'{entity_label} is created Successfully',
                    'statuscode': 200,
                    'status': "Success",
                })
            return _json_response({'message': 'Data is not Valid.', 'Error': serializer.errors})
        return _json_response({'message': f'{entity_label} with this name is Already Exist.'})



def _update_named_entity(request, model_cls, field_name, success_msg, exists_msg):
    """Shared update handler for simple unique-name lookup entities (Category, Unit)."""
    entity_id = request.POST['id']
    python_data = _merge_post_and_files(request)
    name_value = python_data.get(field_name)

    if model_cls.objects.filter(id=entity_id, **{field_name: name_value}).count() == 0:
        if model_cls.objects.filter(**{field_name: name_value}).count() == 0:
            instance = model_cls.objects.get(id=entity_id)
            instance.id = python_data.get('id', instance.id)
            setattr(instance, field_name, python_data.get(field_name, getattr(instance, field_name)))
            instance.save()
            return _json_response({
                'statuscode': 200,
                "status": "Success",
                'message': success_msg,
            })
    return _json_response({
        'statuscode': 406,
        "status": "Error",
        'message': exists_msg,
    })



def _delete_entity(request, model_cls, success_msg):
    """Shared delete handler by POST id."""
    entity_id = request.POST['id']
    if model_cls.objects.filter(id=entity_id).count() == 1:
        model_cls.objects.get(id=entity_id).delete()
        return _json_response({
            'statuscode': 200,
            "status": "Success",
            'message': success_msg,
        })
    return _json_response({
        'statuscode': 406,
        "status": "Error",
        'message': 'Something Went Wrong!',
    })



def _list_all_entities(model_cls, serializer_cls):
    """Shared list handler returning all records ordered by descending id."""
    queryset = model_cls.objects.all().order_by('-id')
    serializer = serializer_cls(queryset, many=True)
    return Response({
        'statuscode': 200,
        "status": "Success",
        'data': serializer.data,
    })

