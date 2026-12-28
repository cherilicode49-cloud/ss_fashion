from django.urls import path
from OTT import views
from OTT.views import RegisterAPIView, ChangePasswordView
from rest_framework_simplejwt.views import TokenRefreshView
from django.conf.urls.static import static
from django.conf import settings




urlpatterns = [
    ### Register 
    
    path('api/register/',RegisterAPIView.as_view(), name='register_user'),
    path('api/change_password/',ChangePasswordView.as_view()),
    path('api/otp_verification/',views.otp_verification, name='otp_verification'),
    path('api/resend_otp/',views.resend_otp, name='resend_otp'),
    path('api/update_password/',views.update_password, name='update_password'),
    path('api/forgot_password_send_otp/',views.forgot_password_send_otp, name='forgot_password_send_otp'),
    path('api/forgot_password_verify_otp/',views.forgot_password_verify_otp, name='forgot_password_verify_otp'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/login/', views.LoginView.as_view()),
    path('api/logout/', views.logout, name='logout'),    
    path('api/app_customer_list/', views.app_customer_list, name='app_customer_list'),
    
    path('api/customer_list/', views.customer_list, name='customer_list'),
    path('api/verify_user/',views.verify_user, name='verify_user'),
    path('api/role_list/',views.role_list, name='role_list'),
    

    path('api/web_login/', views.WebLoginView.as_view()),

    path('api/search_product/',views.search_product, name='search_product'),

    ##Category 
    path('api/category_create/',views.category_create, name='category_create'),
    path('api/category_update/',views.category_update, name='category_update'),
    path('api/category_delete/',views.category_delete, name='category_delete'),
    path('api/all_category_list/',views.all_category_list, name='all_category_list'),

    ## unit
    path('api/unit_create/',views.unit_create, name='unit_create'),
    path('api/unit_update/',views.unit_update, name='unit_update'),
    path('api/unit_delete/',views.unit_delete, name='unit_delete'),
    path('api/all_unit_list/',views.all_unit_list, name='all_unit_list'),
    
    
    ## Product
    path('api/product_create/',views.product_create, name='product_create'),
    path('api/product_update/',views.product_update, name='product_update'),
    path('api/all_product_list/',views.all_product_list, name='all_product_list'),
    path('api/product_detail/',views.product_detail, name='product_detail'),
    
    ## Customer
    path('api/customer_create/',views.customer_create, name='customer_create'),
    path('api/customer_delete/', views.customer_delete, name='customer_delete'),
    path('api/customer_update/', views.customer_update, name='customer_update'),
    path('api/customer_details/', views.customer_details, name='customer_details'),
    
    ## Sale
    path('api/product_sale_create/', views.product_sale_create, name='product_sale_create'),
    path('api/all_product_sale_detail/', views.all_product_sale_detail, name='all_product_sale_detail'),
    path('api/product_sale_update/', views.product_sale_update, name='product_sale_update'),
    path('api/product_sale_review/', views.product_sale_review, name='product_sale_review'),
    # path('api/product_bill_detail/', views.product_bill_detail, name='product_bill_detail'),
    

    ## Transaction
    path('api/transaction_create/', views.transaction_create, name='transaction_create'),

    ### Dashboard
    
    path('api/total_user/', views.total_user, name='total_user'),
    path('api/sales_dashboard/', views.sales_dashboard, name='sales_dashboard'),
    path('api/dashboard_count/', views.dashboard_count, name='dashboard_count'),
    path('api/customer_statement/', views.customer_statement, name='customer_statement'),

    ## Ruff Bills
    path('ruff-bills', views.ruff_bill_list_create, name='ruff_bill_list_create_no_slash'),
    path('ruff-bills/', views.ruff_bill_list_create, name='ruff_bill_list_create'),
    path('ruff-bills/customers', views.ruff_bill_customer_dropdown, name='ruff_bill_customer_dropdown_no_slash'),
    path('ruff-bills/customers/', views.ruff_bill_customer_dropdown, name='ruff_bill_customer_dropdown'),
    path('ruff-bills/products', views.ruff_bill_product_dropdown, name='ruff_bill_product_dropdown_no_slash'),
    path('ruff-bills/products/', views.ruff_bill_product_dropdown, name='ruff_bill_product_dropdown'),
    path('ruff-bills/calculate', views.ruff_bill_calculate, name='ruff_bill_calculate_no_slash'),
    path('ruff-bills/calculate/', views.ruff_bill_calculate, name='ruff_bill_calculate'),
    path('ruff-bills/<str:bill_id>', views.ruff_bill_detail_update, name='ruff_bill_detail_update_no_slash'),
    path('ruff-bills/<str:bill_id>/', views.ruff_bill_detail_update, name='ruff_bill_detail_update'),
    path('api/ruff-bills', views.ruff_bill_list_create, name='api_ruff_bill_list_create_no_slash'),
    path('api/ruff-bills/', views.ruff_bill_list_create, name='api_ruff_bill_list_create'),
    path('api/ruff-bills/customers', views.ruff_bill_customer_dropdown, name='api_ruff_bill_customer_dropdown_no_slash'),
    path('api/ruff-bills/customers/', views.ruff_bill_customer_dropdown, name='api_ruff_bill_customer_dropdown'),
    path('api/ruff-bills/products', views.ruff_bill_product_dropdown, name='api_ruff_bill_product_dropdown_no_slash'),
    path('api/ruff-bills/products/', views.ruff_bill_product_dropdown, name='api_ruff_bill_product_dropdown'),
    path('api/ruff-bills/calculate', views.ruff_bill_calculate, name='api_ruff_bill_calculate_no_slash'),
    path('api/ruff-bills/calculate/', views.ruff_bill_calculate, name='api_ruff_bill_calculate'),
    path('api/ruff-bills/<str:bill_id>', views.ruff_bill_detail_update, name='api_ruff_bill_detail_update_no_slash'),
    path('api/ruff-bills/<str:bill_id>/', views.ruff_bill_detail_update, name='api_ruff_bill_detail_update'),

    ## Ruff Bill Products
    path('api/ruff_bill_product_create/', views.ruff_bill_product_create, name='ruff_bill_product_create'),
    path('api/ruff_bill_product_update/', views.ruff_bill_product_update, name='ruff_bill_product_update'),
    path('api/all_ruff_bill_product_list/', views.all_ruff_bill_product_list, name='all_ruff_bill_product_list'),
    path('api/ruff_bill_product_detail/', views.ruff_bill_product_detail, name='ruff_bill_product_detail'),
    path('api/ruff_bill_product_delete/', views.ruff_bill_product_delete, name='ruff_bill_product_delete'),
    path('api/search_ruff_bill_product/', views.search_ruff_bill_product, name='search_ruff_bill_product'),
    



]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
