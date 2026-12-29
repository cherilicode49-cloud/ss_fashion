import json
from types import SimpleNamespace
from django.core.exceptions import ValidationError
from django.test import SimpleTestCase, TestCase
from django.urls import resolve

from OTT import models, validators, views


class ValidatorTests(SimpleTestCase):
    def test_validate_file_extension_image_accepts_valid_file(self):
        file_obj = SimpleNamespace(name='photo.jpg', size=1024)
        self.assertIs(validators.validate_file_extension_image(file_obj), file_obj)

    def test_validate_file_extension_image_rejects_invalid_extension(self):
        file_obj = SimpleNamespace(name='doc.txt', size=1024)
        with self.assertRaises(ValidationError):
            validators.validate_file_extension_image(file_obj)

    def test_validate_file_extension_image_rejects_oversized_file(self):
        file_obj = SimpleNamespace(name='photo.png', size=2 * 1024 * 1024)
        with self.assertRaises(ValidationError):
            validators.validate_file_extension_image(file_obj)

    def test_validate_file_extension_video_accepts_valid_file(self):
        file_obj = SimpleNamespace(name='clip.mp4', size=1024)
        self.assertIs(validators.validate_file_extension_video(file_obj), file_obj)

    def test_validate_file_extension_subtitle_accepts_valid_file(self):
        file_obj = SimpleNamespace(name='captions.srt', size=512)
        self.assertIs(validators.validate_file_extension_subtitle(file_obj), file_obj)

    def test_validate_file_extension_pdf_accepts_valid_file(self):
        file_obj = SimpleNamespace(name='invoice.PDF', size=2048)
        self.assertIs(validators.validate_file_extension_pdf(file_obj), file_obj)


class UrlResolutionTests(SimpleTestCase):
    def test_auth_urls_resolve(self):
        self.assertIs(resolve('/api/register/').func.view_class, views.RegisterAPIView)
        self.assertIs(resolve('/api/login/').func.view_class, views.LoginView)
        self.assertIs(resolve('/api/web_login/').func.view_class, views.WebLoginView)
        self.assertIs(resolve('/api/logout/').func, views.logout)

    def test_catalog_urls_resolve(self):
        self.assertIs(resolve('/api/category_create/').func, views.category_create)
        self.assertIs(resolve('/api/unit_create/').func, views.unit_create)
        self.assertIs(resolve('/api/product_create/').func, views.product_create)
        self.assertIs(resolve('/api/all_product_list/').func, views.all_product_list)

    def test_customer_sales_and_dashboard_urls_resolve(self):
        self.assertIs(resolve('/api/customer_details/').func, views.customer_details)
        self.assertIs(resolve('/api/product_sale_create/').func, views.product_sale_create)
        self.assertIs(resolve('/api/transaction_create/').func, views.transaction_create)
        self.assertIs(resolve('/api/sales_dashboard/').func, views.sales_dashboard)
        self.assertIs(resolve('/api/customer_statement/').func, views.customer_statement)

    def test_ruff_bill_urls_resolve(self):
        self.assertIs(resolve('/ruff-bills').func, views.ruff_bill_list_create)
        self.assertIs(resolve('/ruff-bills/').func, views.ruff_bill_list_create)
        self.assertIs(resolve('/ruff-bills/customers').func, views.ruff_bill_customer_dropdown)
        self.assertIs(resolve('/ruff-bills/products').func, views.ruff_bill_product_dropdown)
        self.assertIs(resolve('/ruff-bills/calculate').func, views.ruff_bill_calculate)
        self.assertIs(resolve('/ruff-bills/12').func, views.ruff_bill_detail_update)
        self.assertIs(resolve('/api/ruff-bills/').func, views.ruff_bill_list_create)


class RuffBillApiTests(TestCase):
    def setUp(self):
        self.customer = models.Customer.objects.create(
            name='Patel Garments',
            mobileNumber='9825012345',
            email='patel.garments@example.com',
            address='12, CG Road, Navrangpura, Ahmedabad - 380009',
        )
        self.product = models.RuffBillProduct.objects.create(
            product_name='Cotton Kurti Set (L)',
            selling_price='450',
        )

    def test_dropdowns_return_expected_shape(self):
        cust_resp = self.client.get('/ruff-bills/customers')
        self.assertEqual(cust_resp.status_code, 200)
        self.assertEqual(cust_resp.json(), [{
            'id': str(self.customer.id),
            'name': 'Patel Garments',
            'mobile': '9825012345',
            'email': 'patel.garments@example.com',
            'address': '12, CG Road, Navrangpura, Ahmedabad - 380009',
        }])

        prod_resp = self.client.get('/ruff-bills/products')
        self.assertEqual(prod_resp.status_code, 200)
        self.assertEqual(prod_resp.json(), [{
            'id': str(self.product.id),
            'name': 'Cotton Kurti Set (L)',
            'rate': 450,
        }])

    def test_ruff_bill_product_dropdown_search_filter(self):
        second_product = models.RuffBillProduct.objects.create(
            product_name='Silk Saree',
            selling_price='1200',
        )

        resp_match = self.client.get('/ruff-bills/products', {'search': 'silk'})
        self.assertEqual(resp_match.status_code, 200)
        self.assertEqual(resp_match.json(), [{
            'id': str(second_product.id),
            'name': 'Silk Saree',
            'rate': 1200,
        }])

        resp_empty = self.client.get('/ruff-bills/products', {'search': '   '})
        self.assertEqual(resp_empty.status_code, 200)
        self.assertEqual(len(resp_empty.json()), 2)

        resp_none = self.client.get('/ruff-bills/products', {'search': 'nonexistent'})
        self.assertEqual(resp_none.status_code, 200)
        self.assertEqual(resp_none.json(), [])

    def test_app_customer_list_search_filter(self):
        second_customer = models.Customer.objects.create(
            name='Mehta Textiles',
            mobileNumber='9988776655',
            email='mehta@example.com',
            GST='24AABCM1234F1Z5',
            city='Surat',
        )

        # No filter returns all customers
        resp_all = self.client.post('/api/app_customer_list/')
        self.assertEqual(resp_all.status_code, 200)
        self.assertEqual(len(resp_all.json()['data']), 2)

        # Search via JSON body (name)
        resp_json = self.client.post(
            '/api/app_customer_list/',
            data=json.dumps({'search': 'mehta'}),
            content_type='application/json',
        )
        self.assertEqual(resp_json.status_code, 200)
        self.assertEqual([c['id'] for c in resp_json.json()['data']], [second_customer.id])

        # Search via form-data (mobileNumber)
        resp_form = self.client.post('/api/app_customer_list/', {'search': '982501'})
        self.assertEqual(resp_form.status_code, 200)
        self.assertEqual([c['id'] for c in resp_form.json()['data']], [self.customer.id])

        # Search via query param (city)
        resp_qs = self.client.post('/api/app_customer_list/?search=surat')
        self.assertEqual(resp_qs.status_code, 200)
        self.assertEqual([c['id'] for c in resp_qs.json()['data']], [second_customer.id])

    def test_create_list_filter_detail_and_update_ruff_bill(self):
        create_payload = {
            'customerId': str(self.customer.id),
            'invoiceNo': 'RB-001',
            'date': '2026-12-20',
            'items': [
                {'productId': str(self.product.id), 'quantity': 20, 'rate': 450},
            ],
        }
        create_resp = self.client.post(
            '/ruff-bills',
            data=json.dumps(create_payload),
            content_type='application/json',
        )
        self.assertEqual(create_resp.status_code, 201)
        created = create_resp.json()
        bill_id = created['id']
        self.assertEqual(created['productId'], str(self.product.id))
        self.assertEqual(created['productName'], 'Cotton Kurti Set (L)')
        self.assertEqual(created['subTotal'], 9000)
        self.assertEqual(created['gstRate'], 18)
        self.assertEqual(created['gstAmount'], 1620)
        self.assertEqual(created['grandTotal'], 10620)

        list_resp = self.client.get('/ruff-bills?search=patel&fromDate=2026-12-01&toDate=2026-12-31')
        self.assertEqual(list_resp.status_code, 200)
        self.assertEqual(len(list_resp.json()), 1)
        self.assertEqual(list_resp.json()[0]['itemCount'], 1)

        detail_resp = self.client.get(f'/ruff-bills/{bill_id}')
        self.assertEqual(detail_resp.status_code, 200)
        self.assertEqual(detail_resp.json()['customer']['name'], 'Patel Garments')

        update_payload = {
            'customerId': str(self.customer.id),
            'invoiceNo': 'RB-001',
            'date': '2026-12-20',
            'items': [
                {'productId': str(self.product.id), 'quantity': 25, 'rate': 440},
            ],
        }
        update_resp = self.client.put(
            f'/ruff-bills/{bill_id}',
            data=json.dumps(update_payload),
            content_type='application/json',
        )
        self.assertEqual(update_resp.status_code, 200)
        updated = update_resp.json()
        self.assertEqual(updated['subTotal'], 11000)
        self.assertEqual(updated['gstAmount'], 1980)
        self.assertEqual(updated['grandTotal'], 12980)

    def test_create_edit_detail_and_list_ruff_bill_with_custom_gst_amount(self):
        create_payload = {
            'customerId': str(self.customer.id),
            'invoiceNo': 'RB-CUSTOM-1',
            'date': '2026-12-20',
            'gstAmount': 500,
            'items': [
                {'productId': str(self.product.id), 'quantity': 10, 'rate': 200},
            ],
        }
        create_resp = self.client.post(
            '/ruff-bills/',
            data=json.dumps(create_payload),
            content_type='application/json',
        )
        self.assertEqual(create_resp.status_code, 201)
        created = create_resp.json()
        bill_id = created['id']
        self.assertEqual(created['subTotal'], 2000)
        self.assertEqual(created['gstRate'], 25)
        self.assertEqual(created['gstAmount'], 500)
        self.assertEqual(created['grandTotal'], 2500)

        list_resp = self.client.get('/ruff-bills/?search=RB-CUSTOM-1')
        self.assertEqual(list_resp.status_code, 200)
        self.assertEqual(len(list_resp.json()), 1)
        self.assertEqual(list_resp.json()[0]['gstAmount'], 500)
        self.assertEqual(list_resp.json()[0]['gstRate'], 25)
        self.assertEqual(list_resp.json()[0]['grandTotal'], 2500)

        detail_resp = self.client.get(f'/ruff-bills/{bill_id}/')
        self.assertEqual(detail_resp.status_code, 200)
        self.assertEqual(detail_resp.json()['gstAmount'], 500)
        self.assertEqual(detail_resp.json()['grandTotal'], 2500)

        edit_payload = {
            'customerId': str(self.customer.id),
            'invoiceNo': 'RB-CUSTOM-1',
            'date': '2026-12-20',
            'gstAmount': 0,
            'items': [
                {'productId': str(self.product.id), 'quantity': 10, 'rate': 200},
            ],
        }
        edit_resp = self.client.put(
            f'/api/ruff-bills/{bill_id}',
            data=json.dumps(edit_payload),
            content_type='application/json',
        )
        self.assertEqual(edit_resp.status_code, 200)
        edited = edit_resp.json()
        self.assertEqual(edited['subTotal'], 2000)
        self.assertEqual(edited['gstRate'], 0)
        self.assertEqual(edited['gstAmount'], 0)
        self.assertEqual(edited['grandTotal'], 2000)

        bad_resp = self.client.put(
            f'/api/ruff-bills/{bill_id}',
            data=json.dumps({**edit_payload, 'gstAmount': -10}),
            content_type='application/json',
        )
        self.assertEqual(bad_resp.status_code, 400)

    def test_validation_rejects_empty_items_and_non_positive_values(self):
        bad_empty = {
            'customerId': str(self.customer.id),
            'invoiceNo': 'RB-002',
            'date': '2026-12-20',
            'items': [],
        }
        resp1 = self.client.post('/ruff-bills', data=json.dumps(bad_empty), content_type='application/json')
        self.assertEqual(resp1.status_code, 400)

        bad_qty = {
            'customerId': str(self.customer.id),
            'invoiceNo': 'RB-002',
            'date': '2026-12-20',
            'items': [{'productId': str(self.product.id), 'quantity': 0, 'rate': 450}],
        }
        resp2 = self.client.post('/ruff-bills', data=json.dumps(bad_qty), content_type='application/json')
        self.assertEqual(resp2.status_code, 400)

    def test_dashboard_count_includes_total_ruff_bills(self):
        models.RuffBill.objects.create(
            customer=self.customer,
            invoice_no='RB-010',
            date='2026-12-23',
        )
        resp = self.client.post('/api/dashboard_count/')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()['total_ruff_bills'], 1)

    def test_calculate_ruff_bill_totals_without_saving(self):
        payload = {
            'items': [
                {'productId': 'prod-1', 'quantity': 10, 'rate': 450},
                {'productId': 'prod-2', 'quantity': 5, 'rate': 280},
            ]
        }
        resp = self.client.post('/ruff-bills/calculate', data=json.dumps(payload), content_type='application/json')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json(), {
            'items': [
                {'productId': 'prod-1', 'quantity': 10, 'rate': 450, 'amount': 4500},
                {'productId': 'prod-2', 'quantity': 5, 'rate': 280, 'amount': 1400},
            ],
            'subTotal': 5900,
            'gstRate': 18,
            'gstAmount': 1062,
            'grandTotal': 6962,
        })

    def test_calculate_ruff_bill_totals_with_custom_gst_amount(self):
        payload = {
            'items': [
                {'productId': 'prod-1', 'quantity': 10, 'rate': 450},
                {'productId': 'prod-2', 'quantity': 5, 'rate': 280},
            ],
            'gstAmount': 590,
        }
        resp = self.client.post('/ruff-bills/calculate', data=json.dumps(payload), content_type='application/json')
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json(), {
            'items': [
                {'productId': 'prod-1', 'quantity': 10, 'rate': 450, 'amount': 4500},
                {'productId': 'prod-2', 'quantity': 5, 'rate': 280, 'amount': 1400},
            ],
            'subTotal': 5900,
            'gstRate': 10,
            'gstAmount': 590,
            'grandTotal': 6490,
        })

        zero_gst_resp = self.client.post(
            '/ruff-bills/calculate',
            data=json.dumps({
                'items': [{'productId': 'prod-1', 'quantity': 2, 'rate': 100}],
                'gstAmount': 0,
            }),
            content_type='application/json',
        )
        self.assertEqual(zero_gst_resp.status_code, 200)
        self.assertEqual(zero_gst_resp.json()['gstRate'], 0)
        self.assertEqual(zero_gst_resp.json()['gstAmount'], 0)
        self.assertEqual(zero_gst_resp.json()['grandTotal'], 200)

    def test_calculate_ruff_bill_validation(self):
        for bad_items in (
            [],
            [{'productId': '', 'quantity': 1, 'rate': 10}],
            [{'productId': 'prod-1', 'quantity': 0, 'rate': 10}],
            [{'productId': 'prod-1', 'quantity': 1, 'rate': -5}],
        ):
            resp = self.client.post(
                '/ruff-bills/calculate',
                data=json.dumps({'items': bad_items}),
                content_type='application/json',
            )
            self.assertEqual(resp.status_code, 400)

        for bad_gst in (-1, 'abc', True):
            resp = self.client.post(
                '/ruff-bills/calculate',
                data=json.dumps({
                    'items': [{'productId': 'prod-1', 'quantity': 1, 'rate': 100}],
                    'gstAmount': bad_gst,
                }),
                content_type='application/json',
            )
            self.assertEqual(resp.status_code, 400)

    def test_duplicate_bill_number_rejected_for_ruff_bill(self):
        first_payload = {
            'customerId': str(self.customer.id),
            'invoiceNo': 'RB-101',
            'date': '2026-12-24',
            'items': [{'productId': str(self.product.id), 'quantity': 1, 'rate': 450}],
        }
        first_resp = self.client.post('/ruff-bills', data=json.dumps(first_payload), content_type='application/json')
        self.assertEqual(first_resp.status_code, 201)
        first_id = first_resp.json()['id']

        dup_resp = self.client.post('/ruff-bills', data=json.dumps(first_payload), content_type='application/json')
        self.assertEqual(dup_resp.status_code, 400)
        self.assertEqual(dup_resp.json()['message'], 'This bill number is already generated, try with other.')

        # Create a second bill with a different number, then try updating it to RB-101
        second_payload = dict(first_payload, invoiceNo='RB-102')
        second_resp = self.client.post('/ruff-bills', data=json.dumps(second_payload), content_type='application/json')
        self.assertEqual(second_resp.status_code, 201)
        second_id = second_resp.json()['id']

        dup_update_resp = self.client.put(
            f'/ruff-bills/{second_id}',
            data=json.dumps(first_payload),
            content_type='application/json',
        )
        self.assertEqual(dup_update_resp.status_code, 400)
        self.assertEqual(dup_update_resp.json()['message'], 'This bill number is already generated, try with other.')

        # Updating the first bill with its own invoiceNo still succeeds
        own_update_resp = self.client.put(
            f'/ruff-bills/{first_id}',
            data=json.dumps(first_payload),
            content_type='application/json',
        )
        self.assertEqual(own_update_resp.status_code, 200)

    def test_ruff_bill_product_crud_apis(self):
        create_resp = self.client.post('/api/ruff_bill_product_create/', {
            'product_name': 'Ruff Linen Shirt',
            'selling_price': '750',
            'purchase_price': '500',
            'gst_rate': '12',
            'HSN': '6205',
            'unit_of_measure': 'Pcs',
        })
        self.assertEqual(create_resp.status_code, 200)
        created_data = create_resp.json()
        self.assertEqual(created_data['statuscode'], 200)
        prod_id = created_data['data']['id']

        dup_resp = self.client.post('/api/ruff_bill_product_create/', {
            'product_name': 'ruff linen shirt',
            'selling_price': '750',
        })
        self.assertEqual(dup_resp.json()['statuscode'], 406)

        list_resp = self.client.get('/api/all_ruff_bill_product_list/', {'search': 'linen'})
        self.assertEqual(list_resp.status_code, 200)
        self.assertEqual(len(list_resp.json()['data']), 1)

        search_resp = self.client.post(
            '/api/search_ruff_bill_product/',
            data=json.dumps({'search': 'linen'}),
            content_type='application/json',
        )
        self.assertEqual(search_resp.status_code, 200)
        self.assertEqual(len(search_resp.json()['data']), 1)

        detail_resp = self.client.post(
            '/api/ruff_bill_product_detail/',
            data=json.dumps({'id': prod_id}),
            content_type='application/json',
        )
        self.assertEqual(detail_resp.status_code, 200)
        self.assertEqual(detail_resp.json()['data']['product_name'], 'Ruff Linen Shirt')

        cat = models.Category.objects.create(category_name='BRICKS')
        update_resp = self.client.post('/api/ruff_bill_product_update/', {
            'id': str(prod_id),
            'product_name': 'Ruff Linen Shirt Updated',
            'product_category': 'BRICKS',
            'selling_price': '820',
        })
        self.assertEqual(update_resp.status_code, 200)
        self.assertEqual(update_resp.json()['statuscode'], 200)
        self.assertEqual(update_resp.json()['data']['selling_price'], '820')
        self.assertEqual(update_resp.json()['data']['product_category']['id'], cat.id)

        delete_resp = self.client.post(
            '/api/ruff_bill_product_delete/',
            data=json.dumps({'id': prod_id}),
            content_type='application/json',
        )
        self.assertEqual(delete_resp.status_code, 200)
        self.assertFalse(models.RuffBillProduct.objects.filter(id=prod_id).exists())

    def test_customer_allows_duplicate_mobile_number(self):
        create_resp = self.client.post('/api/customer_create/', {
            'name': 'Duplicate Phone Customer',
            'mobileNumber': self.customer.mobileNumber,
        })
        self.assertEqual(create_resp.status_code, 200)
        self.assertEqual(create_resp.json()['statuscode'], 200)

        second_customer = models.Customer.objects.get(name='Duplicate Phone Customer')
        update_resp = self.client.post('/api/customer_update/', {
            'id': str(second_customer.id),
            'mobileNumber': self.customer.mobileNumber,
        })
        self.assertEqual(update_resp.status_code, 200)
        self.assertEqual(update_resp.json()['statuscode'], 200)

    def test_duplicate_bill_number_rejected_for_sales_bill(self):
        first_resp = self.client.post('/api/product_sale_create/', {
            'customer': str(self.customer.id),
            'invoice': 'INV-501',
            'date': '2026-12-24',
            'amount_before_tax': '450',
            'grand_total': '450',
        })
        self.assertEqual(first_resp.status_code, 200)

        dup_resp = self.client.post('/api/product_sale_create/', {
            'customer': str(self.customer.id),
            'invoice': 'inv-501',
            'date': '2026-12-24',
            'amount_before_tax': '450',
            'grand_total': '450',
        })
        self.assertEqual(dup_resp.status_code, 400)
        self.assertEqual(dup_resp.json()['message'], 'This bill number is already generated, try with other.')

        second_resp = self.client.post('/api/product_sale_create/', {
            'customer': str(self.customer.id),
            'invoice': 'INV-502',
            'date': '2026-12-24',
            'amount_before_tax': '450',
            'grand_total': '450',
        })
        self.assertEqual(second_resp.status_code, 200)

        second_bill = models.ProductBill.objects.get(invoice='INV-502')
        dup_update_resp = self.client.post('/api/product_sale_update/', {
            'id': str(second_bill.id),
            'customer': str(self.customer.id),
            'invoice': 'INV-501',
            'date': '2026-12-24',
            'amount_before_tax': '450',
            'grand_total': '450',
        })
        self.assertEqual(dup_update_resp.status_code, 400)
        self.assertEqual(dup_update_resp.json()['message'], 'This bill number is already generated, try with other.')

        own_update_resp = self.client.post('/api/product_sale_update/', {
            'id': str(second_bill.id),
            'customer': str(self.customer.id),
            'invoice': 'INV-502',
            'date': '2026-12-24',
            'amount_before_tax': '450',
            'grand_total': '450',
        })
        self.assertEqual(own_update_resp.status_code, 200)

    def test_ruff_bill_product_crud_apis(self):
        create_resp = self.client.post('/api/ruff_bill_product_create/', {
            'product_name': 'Ruff Linen Shirt',
            'selling_price': '750',
            'purchase_price': '500',
            'gst_rate': '12',
            'HSN': '6205',
            'unit_of_measure': 'Pcs',
        })
        self.assertEqual(create_resp.status_code, 200)
        created_data = create_resp.json()
        self.assertEqual(created_data['statuscode'], 200)
        prod_id = created_data['data']['id']

        dup_resp = self.client.post('/api/ruff_bill_product_create/', {
            'product_name': 'ruff linen shirt',
            'selling_price': '750',
        })
        self.assertEqual(dup_resp.json()['statuscode'], 406)

        list_resp = self.client.get('/api/all_ruff_bill_product_list/', {'search': 'linen'})
        self.assertEqual(list_resp.status_code, 200)
        self.assertEqual(len(list_resp.json()['data']), 1)

        search_resp = self.client.post(
            '/api/search_ruff_bill_product/',
            data=json.dumps({'search': 'linen'}),
            content_type='application/json',
        )
        self.assertEqual(search_resp.status_code, 200)
        self.assertEqual(len(search_resp.json()['data']), 1)

        detail_resp = self.client.post(
            '/api/ruff_bill_product_detail/',
            data=json.dumps({'id': prod_id}),
            content_type='application/json',
        )
        self.assertEqual(detail_resp.status_code, 200)
        self.assertEqual(detail_resp.json()['data']['product_name'], 'Ruff Linen Shirt')

        cat = models.Category.objects.create(category_name='BRICKS')
        update_resp = self.client.post('/api/ruff_bill_product_update/', {
            'id': str(prod_id),
            'product_name': 'Ruff Linen Shirt Updated',
            'product_category': 'BRICKS',
            'selling_price': '820',
        })
        self.assertEqual(update_resp.status_code, 200)
        self.assertEqual(update_resp.json()['statuscode'], 200)
        self.assertEqual(update_resp.json()['data']['selling_price'], '820')
        self.assertEqual(update_resp.json()['data']['product_category']['id'], cat.id)

        delete_resp = self.client.post(
            '/api/ruff_bill_product_delete/',
            data=json.dumps({'id': prod_id}),
            content_type='application/json',
        )
        self.assertEqual(delete_resp.status_code, 200)
        self.assertFalse(models.RuffBillProduct.objects.filter(id=prod_id).exists())

    def test_customer_allows_duplicate_mobile_number(self):
        create_resp = self.client.post('/api/customer_create/', {
            'name': 'Duplicate Phone Customer',
            'mobileNumber': self.customer.mobileNumber,
        })
        self.assertEqual(create_resp.status_code, 200)
        self.assertEqual(create_resp.json()['statuscode'], 200)

        second_customer = models.Customer.objects.get(name='Duplicate Phone Customer')
        update_resp = self.client.post('/api/customer_update/', {
            'id': str(second_customer.id),
            'mobileNumber': self.customer.mobileNumber,
        })
        self.assertEqual(update_resp.status_code, 200)
        self.assertEqual(update_resp.json()['statuscode'], 200)


class SwaggerTests(SimpleTestCase):
    def test_swagger_ui_and_json_schema_include_all_apis(self):
        ui_resp = self.client.get('/swagger/')
        self.assertEqual(ui_resp.status_code, 200)

        schema_resp = self.client.get('/swagger.json')
        self.assertEqual(schema_resp.status_code, 200)
        schema = schema_resp.json()
        paths = schema.get('paths', {})
        self.assertIn('/api/login/', paths)
        self.assertIn('/api/category_create/', paths)
        self.assertIn('/api/ruff-bills/', paths)
        self.assertIn('/ruff-bills', paths)

        self.assertTrue(paths['/api/login/']['post'].get('parameters'))
        self.assertTrue(paths['/api/category_create/']['post'].get('parameters'))
        self.assertTrue(paths['/ruff-bills']['get'].get('parameters'))
        self.assertTrue(paths['/ruff-bills']['post'].get('parameters'))
        self.assertIn('/ruff-bills/calculate', paths)
        self.assertTrue(paths['/ruff-bills/calculate']['post'].get('parameters'))
        self.assertIn('/api/app_customer_list/', paths)
        self.assertTrue(paths['/api/app_customer_list/']['post'].get('parameters'))
        self.assertIn('/ruff-bills/products', paths)
        self.assertTrue(paths['/ruff-bills/products']['get'].get('parameters'))
