from types import SimpleNamespace
from django.core.exceptions import ValidationError
from django.test import SimpleTestCase
from django.urls import resolve

from OTT import validators, views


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
