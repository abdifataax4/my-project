from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.

# Supplier
class Supplier(models.Model):
    Product_name = models.CharField(max_length=100)
    Supplier_name = models.CharField(max_length=100)
    Phone = models.CharField(max_length=20)
    Email = models.EmailField()
    Address = models.TextField()

    def __str__(self):
        return self.Supplier_name

# Product

class Product(models.Model):
    STATUS_CHOICES = (
    ('Clothes', 'Clothes'),
    ('Shoes', 'Shoes'),
    ('Suits', 'Suits'),
    ('Gym Clothes', 'Gym Clothes'),
    )
        
    Item_name = models.CharField(max_length=100)
    Category = models.CharField(max_length=50, choices=STATUS_CHOICES)
    Description = models.TextField(blank=True, null=True)
    Price = models.DecimalField(max_digits=10, decimal_places=2)
    Supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE)
    Created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Item_name
    



# Employee
class Employee(models.Model):
    Emp_Name = models.CharField(max_length=100)
    Emp_Email = models.EmailField()
    Emp_Phone = models.CharField(max_length=20)
    Address = models.CharField(max_length=100)
    Position = models.CharField(max_length=50)
    Hire_date = models.DateField(auto_now_add=True)
    Monthly_Salary = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.Emp_Name


class Salary(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='salaries')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    month = models.PositiveSmallIntegerField()  # 1–12
    year = models.PositiveIntegerField()        # e.g., 2025

    class Meta:
        unique_together = ('employee', 'month', 'year')

    def __str__(self):
        return f"{self.employee.Emp_Name} - {self.amount} ({self.month}/{self.year})"



# Customer
class Customer(models.Model):
    Cust_name = models.CharField(max_length=100)
    Cust_email = models.EmailField()
    Cust_phone = models.CharField(max_length=20)
    Address = models.TextField()
    Join_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.Cust_name

# Inventory
class Inventory(models.Model):
    Product = models.ForeignKey(Product, on_delete=models.CASCADE)
    Stock_qty = models.IntegerField()
    Last_update = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.Product.Item_name} - {self.Stock_qty} in stock"

# Order
class Order(models.Model):
    STATUS_CHOICES = (

        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    )

    Customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True)
    Order_date = models.DateTimeField(auto_now_add=True)
    Status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    Total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Order #{self.id} - {self.Customer.Cust_name, Employee.Emp_Name}"

# Sale
class Sale(models.Model):
    Item_name = models.ForeignKey(Product, on_delete=models.CASCADE)
    Customer = models.ForeignKey(Customer, on_delete=models.SET_NULL, null=True)
    Original_price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)  # ✅ correct
    Quantity = models.PositiveIntegerField()
    Total_price = models.DecimalField(max_digits=10, decimal_places=2, editable=False)
    Sale_date = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.Item_name and self.Quantity:
            self.Original_price = self.Item_name.Price  
            self.Total_price = self.Original_price * self.Quantity

        # Update inventory
        try:
            inventory = Inventory.objects.get(Product=self.Item_name)
            if inventory.Stock_qty >= self.Quantity:
                inventory.Stock_qty -= self.Quantity
                inventory.save()
            else:
                raise ValueError("Not enough stock in inventory")
        except Inventory.DoesNotExist:
            raise ValueError("Inventory record does not exist for this product")

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.Item_name} - {self.Quantity} pcs"


