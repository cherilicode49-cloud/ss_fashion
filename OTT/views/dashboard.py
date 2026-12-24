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
        return _json_response(res)



@csrf_exempt
def sales_dashboard(request):
    if (request.method == "POST"):
        year = request.POST['year']
        now = datetime.now()
        logger.debug("%s %s", year, 'year')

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
        logger.debug("%s %s", montly_sales, 'montly_sales')
        total_sale = float(sum(montly_sales))
        get_data = models.dailyRevenueDate.objects.filter(id = 1).values_list('monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday')
        
        for data in get_data:
            list_weekly_data = []
            for date in data:
                logger.debug("%s %s", date, 'date')
                list_data = []
                transaction_data = models.ProductBill.objects.filter(date = date).values_list('grand_total', flat = True)
                for transaction in transaction_data:
                    list_data.append(float(transaction))
                addition = float(sum(list_data))
                # print(addition)
                list_weekly_data.append(addition)
        total_weekly_sale = sum(list_weekly_data)
        logger.debug("%s %s", total_weekly_sale, 'total_weekly_sale')
        res = {
            'statuscode' : 200,
            "status":"true",
            'daily_sales':daily_sales,
            'montly_sales':montly_sales,
            'weekly_sales':list_weekly_data,
            "total_sale":total_sale,
            "total_weekly_sale":total_weekly_sale
            }
        return _json_response(res)



@csrf_exempt
def dashboard_count(request):
    total_parties = models.Customer.objects.count()
    total_products = models.Product.objects.count()
    total_sales = models.ProductBill.objects.count()
    total_ruff_bills = models.RuffBill.objects.count()
    daily_sales = models.ProductBill.objects.filter(
        created_at__date=date.today()
    ).count()
    logger.debug("%s", "Check API ")
    response_data = {
        "statuscode":200,
        "status":"Success",
        "total_parties": total_parties,
        "total_products": total_products,
        "total_sales": total_sales,
        "total_ruff_bills": total_ruff_bills,
        "daily_sales": daily_sales
    }
    return _json_response(response_data)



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
