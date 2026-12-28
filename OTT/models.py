from django.db import models
from django.contrib.auth.models import User
from django.template.defaultfilters import slugify
from datetime import datetime
from OTT import validators
from django.utils import timezone


class Role(models.Model):
    # roleID = models.BigIntegerField(verbose_name="Role id ")
    roleName = models.CharField(max_length=100, verbose_name="Role Name")

    def __str__(self):
        return "%s" % self.roleName



class UserDetail(models.Model):
    # user_ID = models.CharField(max_length=100, verbose_name="User ID",null=True)
    email = models.CharField(max_length=200, verbose_name="User Email",  null=True)
    countryCode = models.CharField(max_length=15, verbose_name="Country Code",  null=True)
    mobileNumber = models.CharField(max_length=35, verbose_name="Mobile Number",  null=True)
    userType = models.ForeignKey(Role, related_name="role", null=True,verbose_name="User Role", on_delete=models.CASCADE, default="2")
    firstName = models.CharField(max_length=200, verbose_name="First Name", null=True)
    lastName = models.CharField(max_length=200, verbose_name="Last Name", null=True)
    birthDate = models.DateField(verbose_name='Birth Date', null=True)
    isActive = models.CharField(max_length=8, verbose_name="is user Active", default='true')
    isDelete = models.CharField(max_length=8, verbose_name="is user Delete", default='no')
    logicType = models.IntegerField(blank=True, null=True, verbose_name='Logic Type')
    userLocation = models.CharField(max_length=200, verbose_name="User Location", null=True)
    FCMToken = models.CharField(max_length=500, verbose_name="FCM Token", null=True)
    
    # user_role = models.CharField(max_length=20, verbose_name="User Role", null=True)
    # googleID = models.CharField(max_length=100, verbose_name="Google ID", null=True)
    # facebookID = models.CharField(max_length=100, verbose_name="Facebook ID", null=True)
    social_token  = models.CharField(max_length=100, verbose_name="Social ID", null=True)
    deviceId  = models.CharField(max_length=100, verbose_name="Device ID", null=True)
    deviceType  = models.CharField(max_length=100, verbose_name="Device Type", null=True)
    socialType  = models.CharField(max_length=100, verbose_name="Social Type", null=True)
    lastLoginDate  = models.CharField(max_length=100, verbose_name='Last Login Date', null=True)
    # lastLoginDate = models.DateTimeField(auto_now_add=True, verbose_name='Last Login Date')
    
    lastRenewedON = models.DateField(verbose_name='Last Renewed On',null=True)
    modificationON = models.DateTimeField(null=True, verbose_name='Modification On')
    OTP = models.CharField(max_length=50, blank=True, null=True, verbose_name='OTP')
    otpVerification = models.CharField(max_length=3, default='no',blank=True, null=True, verbose_name='OTP Verification')
    otpVerificationTime = models.DateTimeField(verbose_name='OTP Verification Time', blank=True, null=True)
    status = models.CharField(max_length=10, verbose_name="is User Active", default='Active', null= True)
    created_at = models.CharField(max_length=100, verbose_name="created at", null= True)
     
    def __str__(self):
        return "%s" % self.email


class Login(models.Model):
    user = models.ForeignKey(UserDetail, related_name="login_users", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    deviceId  = models.CharField(max_length=100, verbose_name="Device ID", null=True)
    deviceType  = models.CharField(max_length=100, verbose_name="Device Type", null=True)
    countryCode = models.CharField(max_length=15, verbose_name="Country Code",  null=True)
    last_used = models.CharField(max_length=70, verbose_name="Last Used", null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return "%s" % self.id




class Category(models.Model):
    # categoryID = models.BigIntegerField(verbose_name="Category id ")
    category_name = models.CharField(max_length=100, verbose_name="Category Name", null = True)
    
    def __str__(self):
        return "%s" % self.category_name

class Unit(models.Model):
    # categoryID = models.BigIntegerField(verbose_name="Category id ")
    unit_name = models.CharField(max_length=100, verbose_name="Unit Name", null = True)
    
    def __str__(self):
        return "%s" % self.unit_name

# class gstRate(models.Model):
#     # categoryID = models.BigIntegerField(verbose_name="Category id ")
#     gst_rate = models.CharField(max_length=100, verbose_name="gst_rate", null = True)
    
#     def __str__(self):
#         return "%s" % self.gst_rate



class Product(models.Model):
    product_name = models.CharField(max_length=100, verbose_name="product_name", null=True, blank=True)
    # product_description = models.TextField(verbose_name="product_description", null=True, blank=True)
    product_category = models.ForeignKey(Category, related_name="product_category", verbose_name="product_category", null=True, on_delete=models.CASCADE, default=None)
    # gst_rate = models.ForeignKey(gstRate, verbose_name="gst_rate", null=True, on_delete=models.CASCADE, default=None)
    image = models.FileField(upload_to='image/product', verbose_name='image', null=True, blank=True, validators=[validators.validate_file_extension_image])
    
    gst_rate = models.CharField(max_length=500, verbose_name="gst_rate", null=True, blank=True)
    HSN = models.CharField(max_length=500, verbose_name="hsn", null=True, blank=True)
    # cost = models.CharField(max_length=500, verbose_name="cost", null=True, blank=True)
    selling_price = models.CharField(max_length=1000, verbose_name="selling_price", null=True, blank=True)
    purchase_price = models.CharField(max_length=50, verbose_name="purchase_price", null=True, blank=True)
    # unit_of_measure = models.ForeignKey(Unit, related_name="unit_of_measure", verbose_name="unit_of_measure", null=True, on_delete=models.CASCADE, default=None)
    unit_of_measure = models.CharField(max_length=100, verbose_name="unit_of_measure", null=True, blank=True)
    status = models.CharField(max_length=10, verbose_name="status", default='Active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  #

 
    def __str__(self):
        return "%s" % self.id


class Customer(models.Model):
    name = models.CharField(max_length=200, verbose_name="customer_name", null=True, blank=True)
    email = models.CharField(max_length=200, verbose_name="email", null=True, blank=True)
    mobileNumber = models.CharField(max_length=20, verbose_name="mobileNumber", null=True, blank=True)
    GST = models.CharField(max_length=200, verbose_name="GST", null=True, blank=True)
    state = models.CharField(max_length=200, verbose_name="state", null=True, blank=True)
    city = models.CharField(max_length=200, verbose_name="city", null=True, blank=True)
    address = models.CharField(max_length=200, verbose_name="address", null=True, blank=True)
    state_code = models.CharField(max_length=200, verbose_name="state_code", null=True, blank=True)
    payment_duration = models.CharField(max_length=200, verbose_name="payment_duration", null=True, blank=True)
    
    pincode = models.CharField(max_length=200, verbose_name="pincode", null=True, blank=True)
    delivery_state = models.CharField(max_length=200, verbose_name="delivery_state", null=True, blank=True)
    delivery_state_code = models.CharField(max_length=200, verbose_name="delivery_state_code", null=True, blank=True)
    delivery_city = models.CharField(max_length=200, verbose_name="delivery_city", null=True, blank=True)
    delivery_address = models.CharField(max_length=200, verbose_name="delivery_address", null=True, blank=True)
    delivery_pincode = models.CharField(max_length=200, verbose_name="delivery_pincode", null=True, blank=True)
    created_by = models.ForeignKey(UserDetail, related_name="Create_by", verbose_name="Created By", null=True, on_delete=models.CASCADE, default=None)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.id



class ProductBill(models.Model):
    customer = models.ForeignKey(Customer, related_name="product_customer", verbose_name="Cusotmer", null=True, on_delete=models.CASCADE, default=None)
    invoice = models.CharField(max_length=20,blank=True,null=True,verbose_name="invoice_number")
    date = models.CharField(max_length=50, verbose_name="Created Date", null=True, blank=True)
    review = models.CharField(max_length=500, verbose_name="review", null=True, blank=True)
    
    total_sgst = models.CharField(max_length=200, verbose_name="total_sgst", null=True, blank=True)
    total_cgst = models.CharField(max_length=200, verbose_name="total_cgst", null=True, blank=True)
    total_igst = models.CharField(max_length=200, verbose_name="total_igst", null=True, blank=True)
    amount_before_tax = models.CharField(max_length=200, verbose_name="amount_before_tax", null=True, blank=True)
    grand_total = models.CharField(max_length=200, verbose_name="grand_total", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "%s" % self.id


    def save(self, *args, **kwargs):
        if not self.invoice:
            now = timezone.now()
            month = now.strftime("%b").upper()
            year = now.strftime("%y")

            count = (
                ProductBill.objects.filter(
                    created_at__year=now.year,
                    created_at__month=now.month
                ).count() + 1
            )

            self.invoice = f"{month}{count:02d}-{year}"

        super().save(*args, **kwargs)



class ProductSale(models.Model):
    product = models.ForeignKey(Product, related_name="Product_sale", verbose_name="Product", null=True, on_delete=models.CASCADE, default=None)
    invoice = models.ForeignKey(ProductBill, related_name="ProductBill", verbose_name="ProductBill", null=True, on_delete=models.CASCADE, default=None)
    quantity = models.CharField(max_length=200, verbose_name="Quantity", null=True, blank=True)
    selling_price = models.CharField(max_length=200, verbose_name="Selling Price", null=True, blank=True)
    final_price = models.CharField(max_length=200, verbose_name="final Price", null=True, blank=True)
    
    product_sgst = models.CharField(max_length=50, verbose_name="product_sgst", null=True, blank=True)
    product_cgst = models.CharField(max_length=50, verbose_name="product_cgst_", null=True, blank=True)
    product_igst = models.CharField(max_length=50, verbose_name="product_igst_", null=True, blank=True)
    
    def __str__(self):
        return "%s" % self.id


class Transaction(models.Model):
    customer = models.ForeignKey(Customer, related_name="transaction_customer", verbose_name="Cusotmer", null=True, on_delete=models.CASCADE, default=None)
    receiver = models.ForeignKey(UserDetail, related_name="transaction_receiver", verbose_name="Receiver", null=True, on_delete=models.CASCADE, default=None)
    mode_of_payment = models.CharField(max_length=200, verbose_name="mode_of_payment", null=True, blank=True)
    amount = models.CharField(max_length=200, verbose_name="amount", null=True, blank=True)
    date = models.CharField(max_length=50, verbose_name="Created Date", null=True, blank=True)

    def __str__(self):
        return "%s" % self.id


class dailyRevenueDate(models.Model):
    # user = models.ForeignKey(UserDetail, related_name="watch_history_user", verbose_name="User ID", null=True, on_delete=models.CASCADE, default=None)
    monday = models.CharField(max_length=20, verbose_name="Monday",  null=True)
    tuesday = models.CharField(max_length=20, verbose_name="Tuesday",  null=True)
    wednesday = models.CharField(max_length=20, verbose_name="Wednesday",  null=True)
    thursday = models.CharField(max_length=20, verbose_name="Thursday",  null=True)
    friday = models.CharField(max_length=20, verbose_name="Friday",  null=True)
    saturday = models.CharField(max_length=20, verbose_name="Saturday",  null=True)
    sunday = models.CharField(max_length=20, verbose_name="Sunday",  null=True)
    
    def __str__(self):
        return "%s" % self.id


class RuffBillProduct(models.Model):
    product_name = models.CharField(max_length=100, verbose_name="product_name", null=True, blank=True)
    product_category = models.ForeignKey(Category, related_name="ruff_bill_product_category", verbose_name="product_category", null=True, on_delete=models.CASCADE, default=None)
    image = models.FileField(upload_to='image/ruff_bill_product', verbose_name='image', null=True, blank=True, validators=[validators.validate_file_extension_image])
    gst_rate = models.CharField(max_length=500, verbose_name="gst_rate", null=True, blank=True)
    HSN = models.CharField(max_length=500, verbose_name="hsn", null=True, blank=True)
    selling_price = models.CharField(max_length=1000, verbose_name="selling_price", null=True, blank=True)
    purchase_price = models.CharField(max_length=50, verbose_name="purchase_price", null=True, blank=True)
    unit_of_measure = models.CharField(max_length=100, verbose_name="unit_of_measure", null=True, blank=True)
    status = models.CharField(max_length=10, verbose_name="status", default='Active')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "%s" % self.id


ruffBill_product = RuffBillProduct


class RuffBill(models.Model):
    customer = models.ForeignKey(Customer, related_name='ruff_bills', on_delete=models.CASCADE)
    product = models.ForeignKey(RuffBillProduct, related_name='ruff_bills', null=True, blank=True, on_delete=models.SET_NULL, db_constraint=False)
    invoice_no = models.CharField(max_length=50)
    date = models.DateField()
    sub_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    gst_rate = models.DecimalField(max_digits=5, decimal_places=2, default=18)
    gst_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    grand_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.invoice_no} ({self.id})"


class RuffBillItem(models.Model):
    ruff_bill = models.ForeignKey(RuffBill, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(RuffBillProduct, related_name='ruff_bill_items', on_delete=models.CASCADE, db_constraint=False)
    quantity = models.DecimalField(max_digits=10, decimal_places=2)
    rate = models.DecimalField(max_digits=12, decimal_places=2)
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.ruff_bill_id} - {self.product_id}"
