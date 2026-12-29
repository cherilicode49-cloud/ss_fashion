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
def product_sale_review(request):
    python_data = _parse_json_body(request)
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
    return _json_response(response_data)



@csrf_exempt
def product_sale_create(request):
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    logger.debug("%s %s", python_data, 'Cjeck Python data')
    customer = python_data.get('customer')
    date = python_data.get('date')
    review = python_data.get('review')
    total_sgst = python_data.get('total_sgst')
    total_cgst = python_data.get('total_cgst')
    total_igst = python_data.get('total_igst', None)
    amount_before_tax = python_data.get('amount_before_tax')
    grand_total = python_data.get('grand_total')
    invoice = str(python_data.get('invoice') or '').strip()

    if invoice and models.ProductBill.objects.filter(invoice__iexact=invoice).exists():
        return JsonResponse({
            'statuscode': 400,
            'status': 'Failed',
            'message': 'This bill number is already generated, try with other.',
        }, status=400)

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
    return _json_response(response_data)



@csrf_exempt
def product_sale_update(request):
    python_data={}
    for i,j in request.FILES.items():
        python_data.update({i:j})
    
    for i,j in request.POST.items():
        python_data.update({i:j})

    logger.debug("%s %s", python_data, 'Cjeck Python data')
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
    new_invoice = python_data.get('invoice', bill_create.invoice)
    new_invoice_clean = str(new_invoice).strip() if new_invoice is not None else None
    if new_invoice_clean and models.ProductBill.objects.filter(invoice__iexact=new_invoice_clean).exclude(id=bill_create.id).exists():
        return JsonResponse({
            'statuscode': 400,
            'status': 'Failed',
            'message': 'This bill number is already generated, try with other.',
        }, status=400)

    bill_create.date = python_data.get('date', bill_create.date)
    bill_create.invoice = new_invoice_clean
    invoice = new_invoice_clean
    
    bill_create.review = python_data.get('review', bill_create.review)
    bill_create.total_sgst = python_data.get('total_sgst', bill_create.total_sgst)
    bill_create.total_cgst = python_data.get('total_cgst', bill_create.total_cgst)
    bill_create.total_igst = python_data.get('total_igst', bill_create.total_igst)
    bill_create.amount_before_tax = python_data.get('amount_before_tax', bill_create.amount_before_tax)
    bill_create.grand_total = python_data.get('grand_total', bill_create.grand_total)
    bill_create.save()
    
    get_invoice_id = models.ProductBill.objects.filter(customer_id = customer, invoice = invoice).values_list('id', flat=True)[0]
    logger.debug("%s %s", get_invoice_id, 'get_invoice_id')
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
    return _json_response(response_data)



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

        logger.debug("%s %s", invoice.customer, 'Check customer')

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

        # print(
        #     igst,
        #     'invoice.total_igst',
        #     sgst,
        #     'invoice.total_sgst',
        #     cgst,
        #     'invoice.total_cgst',
        #     amount_before_tax,
        #     'amount_before_tax'
        # )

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

    logger.debug("%s %s", list_amount, 'list_amount')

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
    return _json_response(response_data)

