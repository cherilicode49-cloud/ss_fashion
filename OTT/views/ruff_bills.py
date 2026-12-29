from datetime import datetime
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from django.db import transaction
from django.db.models import Count, Q
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from OTT import models
from OTT.serializer import RuffBillProductSerializer
from OTT.views.common import _json_response, _merge_post_and_files, _parse_json_body

GST_RATE = Decimal('18.00')
TWO_PLACES = Decimal('0.01')


def _format_number(value):
    """Return int when value has no fractional part, otherwise float rounded to 2 decimals."""
    num = float(Decimal(value).quantize(TWO_PLACES, rounding=ROUND_HALF_UP))
    return int(num) if num.is_integer() else num


def _parse_rate_or_zero(value):
    """Safely parse a string price from Product.selling_price."""
    if value in (None, ''):
        return 0
    try:
        return _format_number(Decimal(str(value).strip()))
    except (InvalidOperation, ValueError):
        return 0


def _parse_positive_decimal(value, field_name):
    """Parse a positive Decimal value or raise ValueError."""
    if value is None or value == '':
        raise ValueError(f'{field_name} is required.')
    try:
        parsed = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError(f'{field_name} must be a valid number.')
    if parsed <= 0:
        raise ValueError(f'{field_name} must be greater than 0.')
    return parsed


def _parse_non_negative_decimal(value, field_name):
    """Parse a non-negative Decimal value (>= 0) or raise ValueError."""
    try:
        parsed = Decimal(str(value).strip())
    except (InvalidOperation, ValueError):
        raise ValueError(f'{field_name} must be a valid number.')
    if parsed < 0:
        raise ValueError(f'{field_name} must be 0 or greater.')
    return parsed


def _parse_date_str(value, field_name):
    """Parse a YYYY-MM-DD date string or raise ValueError."""
    if not value or not isinstance(value, str):
        raise ValueError(f'{field_name} is required in YYYY-MM-DD format.')
    try:
        return datetime.strptime(value.strip(), '%Y-%m-%d').date()
    except ValueError:
        raise ValueError(f'{field_name} must be in YYYY-MM-DD format.')


def _serialize_customer(customer):
    return {
        'id': str(customer.id),
        'name': customer.name or '',
        'mobile': customer.mobileNumber or '',
        'email': customer.email or '',
        'address': customer.address or '',
    }


def _serialize_product(product):
    return {
        'id': str(product.id),
        'name': product.product_name or '',
        'rate': _parse_rate_or_zero(product.selling_price),
    }


def _serialize_ruff_bill_summary(bill):
    item_count = getattr(bill, 'item_count', None)
    if item_count is None:
        item_count = bill.items.count()
    return {
        'id': str(bill.id),
        'invoiceNo': bill.invoice_no,
        'date': bill.date.isoformat(),
        'customerName': bill.customer.name or '',
        'customerMobile': bill.customer.mobileNumber or '',
        'productId': str(bill.product_id) if bill.product_id else None,
        'productName': bill.product.product_name or '' if bill.product else '',
        'itemCount': item_count,
        'gstRate': _format_number(bill.gst_rate),
        'gstAmount': _format_number(bill.gst_amount),
        'grandTotal': _format_number(bill.grand_total),
    }


def _serialize_ruff_bill_detail(bill):
    items = [
        {
            'productId': str(item.product_id),
            'productName': item.product.product_name or '',
            'quantity': _format_number(item.quantity),
            'rate': _format_number(item.rate),
            'amount': _format_number(item.amount),
        }
        for item in bill.items.select_related('product').all().order_by('id')
    ]
    return {
        'id': str(bill.id),
        'invoiceNo': bill.invoice_no,
        'date': bill.date.isoformat(),
        'customer': _serialize_customer(bill.customer),
        'productId': str(bill.product_id) if bill.product_id else None,
        'productName': bill.product.product_name or '' if bill.product else '',
        'product': _serialize_product(bill.product) if bill.product else None,
        'items': items,
        'subTotal': _format_number(bill.sub_total),
        'gstRate': _format_number(bill.gst_rate),
        'gstAmount': _format_number(bill.gst_amount),
        'grandTotal': _format_number(bill.grand_total),
    }


def _calculate_items_and_totals(raw_items, custom_gst_amount=None):
    """Validate items list (1..40) and compute line amounts, subTotal, gstAmount, and grandTotal."""
    if not isinstance(raw_items, list) or not (1 <= len(raw_items) <= 40):
        return None, ('items must contain between 1 and 40 entries.', 400)

    parsed_custom_gst = None
    if custom_gst_amount not in (None, ''):
        try:
            parsed_custom_gst = _parse_non_negative_decimal(custom_gst_amount, 'gstAmount')
        except ValueError as exc:
            return None, (str(exc), 400)

    computed_items = []
    sub_total = Decimal('0.00')
    for idx, entry in enumerate(raw_items):
        if not isinstance(entry, dict):
            return None, (f'items[{idx}] must be an object.', 400)
        pid = entry.get('productId')
        if pid in (None, ''):
            return None, (f'items[{idx}].productId is required.', 400)
        try:
            quantity = _parse_positive_decimal(entry.get('quantity'), f'items[{idx}].quantity')
            rate = _parse_positive_decimal(entry.get('rate'), f'items[{idx}].rate')
        except ValueError as exc:
            return None, (str(exc), 400)

        amount = (quantity * rate).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
        sub_total += amount
        computed_items.append({
            'productId': str(pid),
            'quantity': quantity,
            'rate': rate,
            'amount': amount,
        })

    sub_total = sub_total.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
    if parsed_custom_gst is not None:
        gst_amount = parsed_custom_gst.quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
        gst_rate = (
            (gst_amount * Decimal('100') / sub_total).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
            if sub_total > 0
            else Decimal('0.00')
        )
    else:
        gst_rate = GST_RATE
        gst_amount = (sub_total * GST_RATE / Decimal('100')).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
    grand_total = (sub_total + gst_amount).quantize(TWO_PLACES, rounding=ROUND_HALF_UP)
    return {
        'items': computed_items,
        'sub_total': sub_total,
        'gst_rate': gst_rate,
        'gst_amount': gst_amount,
        'grand_total': grand_total,
    }, None


def _validate_and_save_ruff_bill(data, bill=None):
    """Validate payload, compute totals server-side, and save RuffBill + items atomically."""
    if not isinstance(data, dict):
        return None, ('Invalid JSON payload.', 400)

    customer_id = data.get('customerId')
    if customer_id in (None, ''):
        return None, ('customerId is required.', 400)
    try:
        customer = models.Customer.objects.get(id=customer_id)
    except (models.Customer.DoesNotExist, ValueError, TypeError):
        return None, ('Customer not found.', 404)

    invoice_no = str(data.get('invoiceNo') or '').strip()
    if not invoice_no:
        return None, ('invoiceNo is required.', 400)
    duplicate_qs = models.RuffBill.objects.filter(invoice_no__iexact=invoice_no)
    if bill is not None:
        duplicate_qs = duplicate_qs.exclude(id=bill.id)
    if duplicate_qs.exists():
        return None, ('This bill number is already generated, try with other.', 400)

    try:
        bill_date = _parse_date_str(data.get('date'), 'date')
    except ValueError as exc:
        return None, (str(exc), 400)

    calc, error = _calculate_items_and_totals(
        data.get('items'),
        custom_gst_amount=data.get('gstAmount'),
    )
    if error:
        return None, error

    product_ids = [item['productId'] for item in calc['items']]
    products_by_id = {}
    try:
        for product in models.RuffBillProduct.objects.filter(id__in=product_ids):
            products_by_id[str(product.id)] = product
    except (ValueError, TypeError):
        return None, ('Invalid productId in items.', 400)

    prepared_items = []
    for idx, item in enumerate(calc['items']):
        product = products_by_id.get(item['productId'])
        if product is None:
            return None, (f'Product not found for items[{idx}].productId.', 404)
        prepared_items.append((product, item['quantity'], item['rate'], item['amount']))

    header_product = None
    header_product_id = data.get('productId')
    if header_product_id not in (None, ''):
        try:
            header_product = models.RuffBillProduct.objects.get(id=header_product_id)
        except (models.RuffBillProduct.DoesNotExist, ValueError, TypeError):
            return None, ('Product not found for productId.', 404)
    elif prepared_items:
        header_product = prepared_items[0][0]

    sub_total = calc['sub_total']
    gst_rate = calc['gst_rate']
    gst_amount = calc['gst_amount']
    grand_total = calc['grand_total']

    with transaction.atomic():
        if bill is None:
            bill = models.RuffBill.objects.create(
                customer=customer,
                product=header_product,
                invoice_no=invoice_no,
                date=bill_date,
                sub_total=sub_total,
                gst_rate=gst_rate,
                gst_amount=gst_amount,
                grand_total=grand_total,
            )
        else:
            bill.customer = customer
            bill.product = header_product
            bill.invoice_no = invoice_no
            bill.date = bill_date
            bill.sub_total = sub_total
            bill.gst_rate = gst_rate
            bill.gst_amount = gst_amount
            bill.grand_total = grand_total
            bill.save()
            bill.items.all().delete()

        models.RuffBillItem.objects.bulk_create([
            models.RuffBillItem(
                ruff_bill=bill,
                product=product,
                quantity=quantity,
                rate=rate,
                amount=amount,
            )
            for product, quantity, rate, amount in prepared_items
        ])

    return bill, None


@csrf_exempt
def ruff_bill_list_create(request):
    """GET: list & filter ruff bills. POST: create a new ruff bill."""
    if request.method == 'GET':
        queryset = (
            models.RuffBill.objects
            .select_related('customer', 'product')
            .annotate(item_count=Count('items'))
            .order_by('-date', '-id')
        )

        search = (request.GET.get('search') or '').strip()
        if search:
            queryset = queryset.filter(
                Q(invoice_no__icontains=search)
                | Q(customer__name__icontains=search)
                | Q(customer__mobileNumber__icontains=search)
                | Q(product__product_name__icontains=search)
            )

        from_date_raw = (request.GET.get('fromDate') or '').strip()
        if from_date_raw:
            try:
                from_date = _parse_date_str(from_date_raw, 'fromDate')
            except ValueError as exc:
                return JsonResponse({'message': str(exc)}, status=400)
            queryset = queryset.filter(date__gte=from_date)

        to_date_raw = (request.GET.get('toDate') or '').strip()
        if to_date_raw:
            try:
                to_date = _parse_date_str(to_date_raw, 'toDate')
            except ValueError as exc:
                return JsonResponse({'message': str(exc)}, status=400)
            queryset = queryset.filter(date__lte=to_date)

        data = [_serialize_ruff_bill_summary(bill) for bill in queryset]
        return JsonResponse(data, safe=False)

    if request.method == 'POST':
        try:
            payload = _parse_json_body(request)
        except Exception:
            return JsonResponse({'message': 'Invalid JSON body.'}, status=400)

        bill, error = _validate_and_save_ruff_bill(payload)
        if error:
            msg, status_code = error
            return JsonResponse({'message': msg}, status=status_code)
        return JsonResponse(_serialize_ruff_bill_detail(bill), status=201)

    return JsonResponse({'message': 'Method not allowed.'}, status=405)


@csrf_exempt
def ruff_bill_detail_update(request, bill_id):
    """GET: retrieve ruff bill detail. PUT/PATCH: update ruff bill and its items."""
    try:
        bill = models.RuffBill.objects.select_related('customer', 'product').get(id=bill_id)
    except (models.RuffBill.DoesNotExist, ValueError, TypeError):
        return JsonResponse({'message': 'Ruff bill not found.'}, status=404)

    if request.method == 'GET':
        return JsonResponse(_serialize_ruff_bill_detail(bill))

    if request.method in ('PUT', 'PATCH'):
        try:
            payload = _parse_json_body(request)
        except Exception:
            return JsonResponse({'message': 'Invalid JSON body.'}, status=400)

        bill, error = _validate_and_save_ruff_bill(payload, bill=bill)
        if error:
            msg, status_code = error
            return JsonResponse({'message': msg}, status=status_code)
        return JsonResponse(_serialize_ruff_bill_detail(bill))

    return JsonResponse({'message': 'Method not allowed.'}, status=405)


@csrf_exempt
def ruff_bill_customer_dropdown(request):
    """GET: return customer dropdown options for Add/Edit Ruff Bill forms."""
    if request.method != 'GET':
        return JsonResponse({'message': 'Method not allowed.'}, status=405)
    customers = models.Customer.objects.all().order_by('name', 'id')
    return JsonResponse([_serialize_customer(c) for c in customers], safe=False)


@csrf_exempt
def ruff_bill_product_dropdown(request):
    """GET: return product dropdown options for Add/Edit Ruff Bill forms."""
    if request.method != 'GET':
        return JsonResponse({'message': 'Method not allowed.'}, status=405)
    products = models.RuffBillProduct.objects.all().order_by('product_name', 'id')
    search = (request.GET.get('search') or '').strip()
    if search:
        products = products.filter(product_name__icontains=search)
    return JsonResponse([_serialize_product(p) for p in products], safe=False)


def _extract_request_data(request):
    """Extract dict payload from JSON body or multipart/form POST + FILES."""
    if request.content_type == 'application/json':
        try:
            payload = _parse_json_body(request)
            return payload if isinstance(payload, dict) else {}
        except Exception:
            return {}
    return _merge_post_and_files(request)


def _resolve_category(value):
    """Resolve Category by numeric ID or case-insensitive category_name, returning None if empty/unmatched."""
    if value in (None, ''):
        return None
    raw = str(value).strip()
    if not raw:
        return None
    if raw.isdigit():
        return models.Category.objects.filter(id=int(raw)).first()
    return models.Category.objects.filter(category_name__iexact=raw).first()


@csrf_exempt
def ruff_bill_product_create(request):
    """POST: create a RuffBillProduct."""
    if request.method != 'POST':
        return JsonResponse({'statuscode': 405, 'status': 'Failed', 'message': 'Method not allowed.'}, status=405)

    data = _extract_request_data(request)
    product_name = str(data.get('product_name') or '').strip()
    if not product_name:
        return _json_response({'statuscode': 400, 'status': 'Error', 'message': 'product_name is required.'})

    if models.RuffBillProduct.objects.filter(product_name__iexact=product_name).exists():
        return _json_response({'statuscode': 406, 'status': 'Error', 'message': 'Product with this name is Already Exist.'})

    category = _resolve_category(data.get('product_category'))

    product = models.RuffBillProduct.objects.create(
        product_name=product_name,
        product_category=category,
        image=data.get('image') if not isinstance(data.get('image'), str) else None,
        gst_rate=data.get('gst_rate'),
        HSN=data.get('HSN'),
        selling_price=data.get('selling_price'),
        purchase_price=data.get('purchase_price'),
        unit_of_measure=data.get('unit_of_measure'),
        status=data.get('status') or 'Active',
    )
    return _json_response({
        'message': 'Ruff bill product is created Successfully',
        'statuscode': 200,
        'status': 'Success',
        'data': RuffBillProductSerializer(product).data,
    })


@csrf_exempt
def ruff_bill_product_update(request):
    """POST: update a RuffBillProduct by id."""
    if request.method != 'POST':
        return JsonResponse({'statuscode': 405, 'status': 'Failed', 'message': 'Method not allowed.'}, status=405)

    data = _extract_request_data(request)
    product_id = data.get('id')
    if product_id in (None, ''):
        return _json_response({'statuscode': 400, 'status': 'Error', 'message': 'id is required.'})

    try:
        product = models.RuffBillProduct.objects.get(id=product_id)
    except (models.RuffBillProduct.DoesNotExist, ValueError, TypeError):
        return _json_response({'statuscode': 404, 'status': 'Error', 'message': 'Ruff bill product not found.'})

    new_name = data.get('product_name')
    if new_name is not None:
        new_name_clean = str(new_name).strip()
        if new_name_clean and models.RuffBillProduct.objects.filter(product_name__iexact=new_name_clean).exclude(id=product.id).exists():
            return _json_response({'statuscode': 406, 'status': 'Error', 'message': 'Product with this name is Already Exist.'})
        if new_name_clean:
            product.product_name = new_name_clean

    if 'product_category' in data:
        cat_val = data.get('product_category')
        if cat_val in (None, ''):
            product.product_category = None
        else:
            resolved = _resolve_category(cat_val)
            if resolved is not None:
                product.product_category = resolved

    for field in ('HSN', 'gst_rate', 'selling_price', 'purchase_price', 'unit_of_measure', 'status'):
        if field in data:
            setattr(product, field, data.get(field))

    if 'image' in data and not isinstance(data.get('image'), str):
        product.image = data.get('image')

    product.save()
    return _json_response({
        'message': 'Ruff bill product is Update Successfully',
        'statuscode': 200,
        'status': 'Success',
        'data': RuffBillProductSerializer(product).data,
    })


@csrf_exempt
def all_ruff_bill_product_list(request):
    """GET/POST: list all RuffBillProduct entries (with optional search)."""
    if request.method not in ('GET', 'POST'):
        return JsonResponse({'statuscode': 405, 'status': 'Failed', 'message': 'Method not allowed.'}, status=405)

    data = _extract_request_data(request) if request.method == 'POST' else {}
    search = (request.GET.get('search') or str(data.get('search') or '')).strip()
    products = models.RuffBillProduct.objects.all().order_by('-id')
    if search:
        products = products.filter(product_name__icontains=search)
    serializer = RuffBillProductSerializer(products, many=True)
    return _json_response({
        'statuscode': 200,
        'status': 'Success',
        'data': serializer.data,
    })


@csrf_exempt
def ruff_bill_product_detail(request):
    """GET/POST: retrieve a single RuffBillProduct by id."""
    if request.method not in ('GET', 'POST'):
        return JsonResponse({'statuscode': 405, 'status': 'Failed', 'message': 'Method not allowed.'}, status=405)

    data = _extract_request_data(request) if request.method == 'POST' else {}
    product_id = request.GET.get('id') or data.get('id')
    try:
        product = models.RuffBillProduct.objects.get(id=product_id)
    except (models.RuffBillProduct.DoesNotExist, ValueError, TypeError):
        return _json_response({'statuscode': 406, 'status': 'Error', 'message': 'Something Went Wrong!'})

    return _json_response({
        'statuscode': 200,
        'status': 'Success',
        'data': RuffBillProductSerializer(product).data,
    })


@csrf_exempt
def ruff_bill_product_delete(request):
    """POST/DELETE: delete a RuffBillProduct by id."""
    if request.method not in ('POST', 'DELETE'):
        return JsonResponse({'statuscode': 405, 'status': 'Failed', 'message': 'Method not allowed.'}, status=405)

    data = _extract_request_data(request)
    product_id = request.GET.get('id') or data.get('id')
    try:
        product = models.RuffBillProduct.objects.get(id=product_id)
    except (models.RuffBillProduct.DoesNotExist, ValueError, TypeError):
        return _json_response({'statuscode': 404, 'status': 'Error', 'message': 'Ruff bill product not found.'})

    product.delete()
    return _json_response({
        'statuscode': 200,
        'status': 'Success',
        'message': 'Ruff bill product deleted Successfully',
    })


@csrf_exempt
def search_ruff_bill_product(request):
    """POST/GET: search RuffBillProduct by product_name."""
    if request.method not in ('GET', 'POST'):
        return JsonResponse({'statuscode': 405, 'status': 'Failed', 'message': 'Method not allowed.'}, status=405)

    data = _extract_request_data(request) if request.method == 'POST' else {}
    search = (request.GET.get('search') or str(data.get('search') or '')).strip()
    products = models.RuffBillProduct.objects.filter(product_name__icontains=search).order_by('product_name', 'id')
    list_data = [{'id': p.id, 'product_name': p.product_name} for p in products]
    return _json_response({
        'statuscode': 200,
        'status': 'Success',
        'data': list_data,
    })


@csrf_exempt
def ruff_bill_calculate(request):
    """POST: calculate line amounts, subTotal, GST (18% default or custom gstAmount), and grandTotal without saving."""
    if request.method != 'POST':
        return JsonResponse({'message': 'Method not allowed.'}, status=405)

    try:
        payload = _parse_json_body(request)
    except Exception:
        return JsonResponse({'message': 'Invalid JSON body.'}, status=400)

    if not isinstance(payload, dict):
        return JsonResponse({'message': 'Invalid JSON payload.'}, status=400)

    calc, error = _calculate_items_and_totals(
        payload.get('items'),
        custom_gst_amount=payload.get('gstAmount'),
    )
    if error:
        msg, status_code = error
        return JsonResponse({'message': msg}, status=status_code)

    return JsonResponse({
        'items': [
            {
                'productId': item['productId'],
                'quantity': _format_number(item['quantity']),
                'rate': _format_number(item['rate']),
                'amount': _format_number(item['amount']),
            }
            for item in calc['items']
        ],
        'subTotal': _format_number(calc['sub_total']),
        'gstRate': _format_number(calc['gst_rate']),
        'gstAmount': _format_number(calc['gst_amount']),
        'grandTotal': _format_number(calc['grand_total']),
    })
