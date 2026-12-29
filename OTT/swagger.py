import re
from django.urls import URLPattern, URLResolver, get_resolver
from drf_yasg import openapi
from drf_yasg.generators import OpenAPISchemaGenerator
from drf_yasg.views import get_schema_view
from rest_framework import permissions


def _json_body_param(properties, required=None, description='JSON request body'):
    """Build an OpenAPI body parameter from a dict of field_name -> (type, example_or_desc)."""
    schema_props = {}
    for field, spec in properties.items():
        if isinstance(spec, openapi.Schema):
            schema_props[field] = spec
        elif isinstance(spec, tuple):
            ftype, desc = spec
            schema_props[field] = openapi.Schema(type=ftype, description=desc)
        else:
            schema_props[field] = openapi.Schema(type=spec)
    return openapi.Parameter(
        name='body',
        in_=openapi.IN_BODY,
        required=True,
        description=description,
        schema=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties=schema_props,
            required=required or [],
        ),
    )


def _form_params(fields):
    """Build OpenAPI formData parameters from a list of (name, type, required, description)."""
    return [
        openapi.Parameter(
            name=name,
            in_=openapi.IN_FORM,
            type=ftype,
            required=req,
            description=desc,
        )
        for name, ftype, req, desc in fields
    ]


_RUFF_BILL_BODY = _json_body_param(
    {
        'customerId': (openapi.TYPE_STRING, 'Customer ID (e.g. "1")'),
        'productId': (openapi.TYPE_STRING, 'Optional RuffBillProduct ID (defaults to first item product)'),
        'invoiceNo': (openapi.TYPE_STRING, 'Invoice number (e.g. "RB-001")'),
        'date': (openapi.TYPE_STRING, 'Date in YYYY-MM-DD format'),
        'gstAmount': (openapi.TYPE_NUMBER, 'Optional custom GST amount (>= 0). Defaults to 18% of subTotal when omitted.'),
        'items': openapi.Schema(
            type=openapi.TYPE_ARRAY,
            description='1 to 40 line items',
            items=openapi.Schema(
                type=openapi.TYPE_OBJECT,
                properties={
                    'productId': openapi.Schema(type=openapi.TYPE_STRING, description='Product ID'),
                    'quantity': openapi.Schema(type=openapi.TYPE_NUMBER, description='Quantity (> 0)'),
                    'rate': openapi.Schema(type=openapi.TYPE_NUMBER, description='Rate (> 0)'),
                },
                required=['productId', 'quantity', 'rate'],
            ),
        ),
    },
    required=['customerId', 'invoiceNo', 'date', 'items'],
)

_RUFF_BILL_QUERY = [
    openapi.Parameter('search', openapi.IN_QUERY, type=openapi.TYPE_STRING, description='Matches invoiceNo, customerName, or customerMobile'),
    openapi.Parameter('fromDate', openapi.IN_QUERY, type=openapi.TYPE_STRING, description='YYYY-MM-DD (bills on or after)'),
    openapi.Parameter('toDate', openapi.IN_QUERY, type=openapi.TYPE_STRING, description='YYYY-MM-DD (bills on or before)'),
]

# Parameter & method metadata keyed by view function/class name
VIEW_SWAGGER_SPECS = {
    # Auth
    'LoginView': {
        'post_params': [_json_body_param({
            'username': (openapi.TYPE_STRING, 'Email or mobile number'),
            'password': (openapi.TYPE_STRING, 'User password'),
            'FCMToken': (openapi.TYPE_STRING, 'Optional Firebase token'),
        }, required=['username', 'password'])],
    },
    'WebLoginView': {
        'post_params': [_json_body_param({
            'username': (openapi.TYPE_STRING, 'Email or mobile number'),
            'password': (openapi.TYPE_STRING, 'User password'),
        }, required=['username', 'password'])],
    },
    'RegisterAPIView': {
        'post_params': [_json_body_param({
            'firstName': (openapi.TYPE_STRING, 'First name'),
            'lastName': (openapi.TYPE_STRING, 'Last name'),
            'email': (openapi.TYPE_STRING, 'Email address'),
            'mobileNumber': (openapi.TYPE_STRING, 'Mobile number'),
            'password': (openapi.TYPE_STRING, 'Password'),
            'countryCode': (openapi.TYPE_STRING, 'Country code'),
            'userType': (openapi.TYPE_STRING, 'Role ID'),
            'company_name': (openapi.TYPE_STRING, 'Company name'),
            'location': (openapi.TYPE_STRING, 'Location'),
            'deviceId': (openapi.TYPE_STRING, 'Device ID'),
            'deviceType': (openapi.TYPE_STRING, 'Device type'),
            'FCMToken': (openapi.TYPE_STRING, 'Firebase token'),
        }, required=['email', 'mobileNumber', 'password'])],
    },
    'verify_user': {
        'methods': ['post'],
        'post_params': [_json_body_param({
            'mobileNumber': (openapi.TYPE_STRING, 'Mobile number'),
            'email': (openapi.TYPE_STRING, 'Email address'),
        })],
    },
    'resend_otp': {
        'methods': ['post'],
        'post_params': [_json_body_param({
            'mobileNumber': (openapi.TYPE_STRING, 'Mobile number'),
            'email': (openapi.TYPE_STRING, 'Email address'),
        })],
    },
    'otp_verification': {
        'methods': ['post'],
        'post_params': [_json_body_param({
            'mobileNumber': (openapi.TYPE_STRING, 'Mobile number'),
            'email': (openapi.TYPE_STRING, 'Email address'),
            'OTP': (openapi.TYPE_STRING, 'OTP code'),
        }, required=['OTP'])],
    },
    'forgot_password_send_otp': {
        'methods': ['post'],
        'post_params': [_json_body_param({
            'username': (openapi.TYPE_STRING, 'Email or mobile number'),
        }, required=['username'])],
    },
    'forgot_password_verify_otp': {
        'methods': ['post'],
        'post_params': [_json_body_param({
            'username': (openapi.TYPE_STRING, 'Email or mobile number'),
            'OTP': (openapi.TYPE_STRING, 'OTP code'),
        }, required=['username', 'OTP'])],
    },
    'update_password': {
        'methods': ['post'],
        'post_params': [_json_body_param({
            'username': (openapi.TYPE_STRING, 'Email or mobile number'),
            'password': (openapi.TYPE_STRING, 'New password'),
        }, required=['username', 'password'])],
    },
    'ChangePasswordView': {
        'post_params': [_json_body_param({
            'username': (openapi.TYPE_STRING, 'Username / email / mobile'),
            'old_password': (openapi.TYPE_STRING, 'Current password'),
            'new_password': (openapi.TYPE_STRING, 'New password'),
        }, required=['username', 'old_password', 'new_password'])],
    },
    'logout': {
        'post_params': [_json_body_param({
            'user_id': (openapi.TYPE_STRING, 'UserDetail ID'),
            'deviceId': (openapi.TYPE_STRING, 'Device ID'),
        })],
    },

    # Catalog
    'category_create': {
        'methods': ['post'],
        'post_params': _form_params([('category_name', openapi.TYPE_STRING, True, 'Category name')]),
    },
    'category_update': {
        'methods': ['post'],
        'post_params': _form_params([
            ('id', openapi.TYPE_STRING, True, 'Category ID'),
            ('category_name', openapi.TYPE_STRING, True, 'Updated category name'),
        ]),
    },
    'category_delete': {
        'methods': ['post'],
        'post_params': _form_params([('id', openapi.TYPE_STRING, True, 'Category ID')]),
    },
    'unit_create': {
        'methods': ['post'],
        'post_params': _form_params([('unit_name', openapi.TYPE_STRING, True, 'Unit name')]),
    },
    'unit_update': {
        'methods': ['post'],
        'post_params': _form_params([
            ('id', openapi.TYPE_STRING, True, 'Unit ID'),
            ('unit_name', openapi.TYPE_STRING, True, 'Updated unit name'),
        ]),
    },
    'unit_delete': {
        'methods': ['post'],
        'post_params': _form_params([('id', openapi.TYPE_STRING, True, 'Unit ID')]),
    },
    'product_create': {
        'methods': ['post'],
        'post_params': _form_params([
            ('product_name', openapi.TYPE_STRING, True, 'Product name'),
            ('HSN', openapi.TYPE_STRING, False, 'HSN code'),
            ('gst_rate', openapi.TYPE_STRING, False, 'GST rate'),
            ('selling_price', openapi.TYPE_STRING, False, 'Selling price'),
            ('purchase_price', openapi.TYPE_STRING, False, 'Purchase price'),
            ('unit_of_measure', openapi.TYPE_STRING, False, 'Unit of measure'),
            ('status', openapi.TYPE_STRING, False, 'Active / Inactive'),
            ('image', openapi.TYPE_FILE, False, 'Product image'),
        ]),
    },
    'product_update': {
        'methods': ['post'],
        'post_params': _form_params([
            ('id', openapi.TYPE_STRING, True, 'Product ID'),
            ('product_name', openapi.TYPE_STRING, False, 'Product name'),
            ('HSN', openapi.TYPE_STRING, False, 'HSN code'),
            ('gst_rate', openapi.TYPE_STRING, False, 'GST rate'),
            ('selling_price', openapi.TYPE_STRING, False, 'Selling price'),
            ('purchase_price', openapi.TYPE_STRING, False, 'Purchase price'),
            ('unit_of_measure', openapi.TYPE_STRING, False, 'Unit of measure'),
            ('status', openapi.TYPE_STRING, False, 'Status'),
            ('image', openapi.TYPE_FILE, False, 'Product image'),
        ]),
    },
    'search_product': {
        'methods': ['post'],
        'post_params': [_json_body_param({'search': (openapi.TYPE_STRING, 'Product name search query')})],
    },
    'product_detail': {
        'methods': ['post'],
        'post_params': [_json_body_param({'id': (openapi.TYPE_STRING, 'Product ID')}, required=['id'])],
    },

    # Customers
    'app_customer_list': {
        'methods': ['post'],
        'post_params': [
            openapi.Parameter(
                'search',
                openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                description='Optional search by name, mobileNumber, email, GST, or city',
            ),
            _json_body_param({
                'search': (openapi.TYPE_STRING, 'Optional search by name, mobileNumber, email, GST, or city'),
            }),
        ],
    },
    'customer_list': {
        'methods': ['post'],
        'post_params': _form_params([('id', openapi.TYPE_STRING, True, 'Creator UserDetail ID')]),
    },
    'customer_create': {
        'methods': ['post'],
        'post_params': _form_params([
            ('name', openapi.TYPE_STRING, True, 'Customer name'),
            ('email', openapi.TYPE_STRING, False, 'Email'),
            ('mobileNumber', openapi.TYPE_STRING, False, 'Mobile number'),
            ('GST', openapi.TYPE_STRING, False, 'GST number'),
            ('state', openapi.TYPE_STRING, False, 'State'),
            ('city', openapi.TYPE_STRING, False, 'City'),
            ('address', openapi.TYPE_STRING, False, 'Address'),
            ('pincode', openapi.TYPE_STRING, False, 'Pincode'),
            ('created_by', openapi.TYPE_STRING, False, 'Creator UserDetail ID'),
        ]),
    },
    'customer_update': {
        'methods': ['post'],
        'post_params': _form_params([
            ('id', openapi.TYPE_STRING, True, 'Customer ID'),
            ('name', openapi.TYPE_STRING, False, 'Customer name'),
            ('email', openapi.TYPE_STRING, False, 'Email'),
            ('mobileNumber', openapi.TYPE_STRING, False, 'Mobile number'),
            ('GST', openapi.TYPE_STRING, False, 'GST number'),
            ('state', openapi.TYPE_STRING, False, 'State'),
            ('city', openapi.TYPE_STRING, False, 'City'),
            ('address', openapi.TYPE_STRING, False, 'Address'),
            ('pincode', openapi.TYPE_STRING, False, 'Pincode'),
        ]),
    },
    'customer_delete': {
        'methods': ['post'],
        'post_params': _form_params([('id', openapi.TYPE_STRING, True, 'Customer ID')]),
    },
    'customer_details': {
        'methods': ['post'],
        'post_params': [_json_body_param({'id': (openapi.TYPE_STRING, 'Customer ID')}, required=['id'])],
    },

    # Sales & Transactions
    'product_sale_review': {
        'methods': ['post'],
        'post_params': [_json_body_param({
            'customer': (openapi.TYPE_STRING, 'Customer ID'),
            'product_list': openapi.Schema(
                type=openapi.TYPE_ARRAY,
                items=openapi.Schema(type=openapi.TYPE_OBJECT),
                description='List of products with quantity and price',
            ),
        }, required=['customer', 'product_list'])],
    },
    'product_sale_create': {
        'methods': ['post'],
        'post_params': _form_params([
            ('customer', openapi.TYPE_STRING, True, 'Customer ID'),
            ('invoice', openapi.TYPE_STRING, False, 'Invoice number'),
            ('date', openapi.TYPE_STRING, False, 'Invoice date'),
            ('amount_before_tax', openapi.TYPE_STRING, False, 'Amount before tax'),
            ('total_sgst', openapi.TYPE_STRING, False, 'Total SGST'),
            ('total_cgst', openapi.TYPE_STRING, False, 'Total CGST'),
            ('total_igst', openapi.TYPE_STRING, False, 'Total IGST'),
            ('grand_total', openapi.TYPE_STRING, False, 'Grand total'),
            ('review', openapi.TYPE_STRING, False, 'Review / notes'),
        ]),
    },
    'product_sale_update': {
        'methods': ['post'],
        'post_params': _form_params([
            ('id', openapi.TYPE_STRING, True, 'ProductBill ID'),
            ('customer', openapi.TYPE_STRING, False, 'Customer ID'),
            ('invoice', openapi.TYPE_STRING, False, 'Invoice number'),
            ('date', openapi.TYPE_STRING, False, 'Invoice date'),
            ('grand_total', openapi.TYPE_STRING, False, 'Grand total'),
        ]),
    },
    'transaction_create': {
        'methods': ['post'],
        'post_params': _form_params([
            ('customer', openapi.TYPE_STRING, True, 'Customer ID'),
            ('receiver', openapi.TYPE_STRING, True, 'Receiver UserDetail ID'),
            ('mode_of_payment', openapi.TYPE_STRING, True, 'Payment mode'),
            ('amount', openapi.TYPE_STRING, True, 'Amount'),
            ('date', openapi.TYPE_STRING, True, 'Transaction date'),
        ]),
    },

    # Dashboard
    'total_user': {
        'methods': ['post'],
        'post_params': _form_params([('year', openapi.TYPE_STRING, False, 'Year (e.g. 2026)')]),
    },
    'sales_dashboard': {
        'methods': ['post'],
        'post_params': _form_params([('year', openapi.TYPE_STRING, False, 'Year (e.g. 2026)')]),
    },
    'customer_statement': {
        'methods': ['post'],
        'post_params': [_json_body_param({
            'customer': (openapi.TYPE_STRING, 'Customer ID'),
            'start_date': (openapi.TYPE_STRING, 'Start date (YYYY-MM-DD)'),
            'end_date': (openapi.TYPE_STRING, 'End date (YYYY-MM-DD)'),
        }, required=['customer'])],
    },

    # Ruff Bills
    'ruff_bill_list_create': {
        'methods': ['get', 'post'],
        'tags': ['Ruff Bills'],
        'get_params': _RUFF_BILL_QUERY,
        'post_params': [_RUFF_BILL_BODY],
    },
    'ruff_bill_detail_update': {
        'methods': ['get', 'put', 'patch'],
        'tags': ['Ruff Bills'],
        'put_params': [_RUFF_BILL_BODY],
        'patch_params': [_RUFF_BILL_BODY],
    },
    'ruff_bill_customer_dropdown': {
        'methods': ['get'],
        'tags': ['Ruff Bills'],
    },
    'ruff_bill_product_dropdown': {
        'methods': ['get'],
        'tags': ['Ruff Bills'],
        'get_params': [
            openapi.Parameter(
                'search',
                openapi.IN_QUERY,
                type=openapi.TYPE_STRING,
                description='Filter products by product_name',
            ),
        ],
    },
    'ruff_bill_calculate': {
        'methods': ['post'],
        'tags': ['Ruff Bills'],
        'post_params': [_json_body_param({
            'items': _RUFF_BILL_BODY.schema.properties['items'],
            'gstAmount': (openapi.TYPE_NUMBER, 'Optional custom GST amount (>= 0). Defaults to 18% of subTotal when omitted.'),
        }, required=['items'])],
    },
    'ruff_bill_product_create': {
        'methods': ['post'],
        'tags': ['Ruff Bills'],
        'post_params': _form_params([
            ('product_name', openapi.TYPE_STRING, True, 'Ruff bill product name'),
            ('product_category', openapi.TYPE_STRING, False, 'Category ID'),
            ('HSN', openapi.TYPE_STRING, False, 'HSN code'),
            ('gst_rate', openapi.TYPE_STRING, False, 'GST rate'),
            ('selling_price', openapi.TYPE_STRING, False, 'Selling price'),
            ('purchase_price', openapi.TYPE_STRING, False, 'Purchase price'),
            ('unit_of_measure', openapi.TYPE_STRING, False, 'Unit of measure'),
            ('status', openapi.TYPE_STRING, False, 'Status'),
            ('image', openapi.TYPE_FILE, False, 'Product image'),
        ]),
    },
    'ruff_bill_product_update': {
        'methods': ['post'],
        'tags': ['Ruff Bills'],
        'post_params': _form_params([
            ('id', openapi.TYPE_STRING, True, 'Ruff bill product ID'),
            ('product_name', openapi.TYPE_STRING, False, 'Ruff bill product name'),
            ('product_category', openapi.TYPE_STRING, False, 'Category ID'),
            ('HSN', openapi.TYPE_STRING, False, 'HSN code'),
            ('gst_rate', openapi.TYPE_STRING, False, 'GST rate'),
            ('selling_price', openapi.TYPE_STRING, False, 'Selling price'),
            ('purchase_price', openapi.TYPE_STRING, False, 'Purchase price'),
            ('unit_of_measure', openapi.TYPE_STRING, False, 'Unit of measure'),
            ('status', openapi.TYPE_STRING, False, 'Status'),
            ('image', openapi.TYPE_FILE, False, 'Product image'),
        ]),
    },
    'all_ruff_bill_product_list': {
        'methods': ['get', 'post'],
        'tags': ['Ruff Bills'],
        'get_params': [
            openapi.Parameter('search', openapi.IN_QUERY, type=openapi.TYPE_STRING, description='Filter by product_name'),
        ],
        'post_params': [_json_body_param({'search': (openapi.TYPE_STRING, 'Filter by product_name')})],
    },
    'ruff_bill_product_detail': {
        'methods': ['get', 'post'],
        'tags': ['Ruff Bills'],
        'get_params': [
            openapi.Parameter('id', openapi.IN_QUERY, type=openapi.TYPE_STRING, required=True, description='Ruff bill product ID'),
        ],
        'post_params': [_json_body_param({'id': (openapi.TYPE_STRING, 'Ruff bill product ID')}, required=['id'])],
    },
    'ruff_bill_product_delete': {
        'methods': ['post', 'delete'],
        'tags': ['Ruff Bills'],
        'post_params': [_json_body_param({'id': (openapi.TYPE_STRING, 'Ruff bill product ID')}, required=['id'])],
        'delete_params': [
            openapi.Parameter('id', openapi.IN_QUERY, type=openapi.TYPE_STRING, required=True, description='Ruff bill product ID'),
        ],
    },
    'search_ruff_bill_product': {
        'methods': ['get', 'post'],
        'tags': ['Ruff Bills'],
        'get_params': [
            openapi.Parameter('search', openapi.IN_QUERY, type=openapi.TYPE_STRING, description='Product name search query'),
        ],
        'post_params': [_json_body_param({'search': (openapi.TYPE_STRING, 'Product name search query')})],
    },
}


def _infer_tag(path):
    """Group API endpoints into readable Swagger tags by URL path."""
    lower = path.lower()
    if 'ruff-bills' in lower or 'ruff_bill' in lower:
        return 'Ruff Bills'
    if any(k in lower for k in ('login', 'register', 'otp', 'password', 'logout', 'token', 'verify_user', 'role_list')):
        return 'Auth'
    if any(k in lower for k in ('category', 'unit', 'product_create', 'product_update', 'all_product_list', 'search_product', 'product_detail')):
        return 'Catalog'
    if 'customer' in lower:
        return 'Customers'
    if any(k in lower for k in ('sale', 'transaction')):
        return 'Sales & Transactions'
    if any(k in lower for k in ('dashboard', 'total_user', 'statement')):
        return 'Dashboard'
    return 'API'


def _params_for_method(spec, method):
    return spec.get(f'{method}_params', [])


class AllEndpointsSchemaGenerator(OpenAPISchemaGenerator):
    """Include both DRF views and plain Django function-based API views with parameters in Swagger."""

    def get_paths(self, endpoints, components, request, public):
        paths, prefix = super().get_paths(endpoints, components, request, public)
        resolver = get_resolver(getattr(self, 'urlconf', None))

        def iter_patterns(patterns, base=''):
            for p in patterns:
                if isinstance(p, URLPattern):
                    yield base + str(p.pattern), p.callback, p.name
                elif isinstance(p, URLResolver):
                    yield from iter_patterns(p.url_patterns, base + str(p.pattern))

        for raw_path, callback, _name in iter_patterns(resolver.url_patterns):
            if not raw_path or raw_path.startswith(('admin/', 'swagger', 'redoc', 'static/')):
                continue

            norm_path = '/' + raw_path.lstrip('/')
            norm_path = re.sub(r'<(?:\w+:)?(\w+)>', r'{\1}', norm_path)
            if norm_path == '/' or '(?P<' in norm_path:
                continue

            func_name = getattr(callback, '__name__', '')
            view_cls = getattr(callback, 'view_class', None) or getattr(callback, 'cls', None)
            spec_key = view_cls.__name__ if view_cls else func_name
            spec = VIEW_SWAGGER_SPECS.get(spec_key, {})

            # If DRF already generated this path, enrich its operations with custom parameters if present
            if norm_path in paths:
                path_item = paths[norm_path]
                for method in ('get', 'post', 'put', 'patch', 'delete'):
                    op = getattr(path_item, method, None)
                    extra_params = _params_for_method(spec, method)
                    if op is not None and extra_params:
                        op.parameters = list(extra_params)
                continue

            methods = spec.get('methods', ['post'])
            tags = spec.get('tags', [_infer_tag(norm_path)])
            doc = (getattr(callback, '__doc__', None) or func_name.replace('_', ' ').title()).strip()

            path_params = [
                openapi.Parameter(param_name, openapi.IN_PATH, type=openapi.TYPE_STRING, required=True)
                for param_name in re.findall(r'\{(\w+)\}', norm_path)
            ]

            operations = {}
            for method in methods:
                params = list(path_params) + list(_params_for_method(spec, method))
                operations[method] = openapi.Operation(
                    operation_id=f'{func_name}_{method}_{norm_path.strip("/").replace("/", "_")}',
                    summary=doc,
                    tags=tags,
                    parameters=params or None,
                    responses={200: openapi.Response('Success')},
                )

            paths[norm_path] = openapi.PathItem(**operations)

        return paths, prefix


schema_view = get_schema_view(
    openapi.Info(
        title='SS Fashion / MyOTT API',
        default_version='v1',
        description='Swagger documentation for all SS Fashion / MyOTT APIs',
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
    generator_class=AllEndpointsSchemaGenerator,
)
