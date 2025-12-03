from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from.models import Supplier , Product, Employee, Customer, Inventory, Order, Sale, Salary


class RegisterForm(UserCreationForm):
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput,
        help_text=None  # Remove password rules help text
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput,
        help_text=None
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        help_texts = {
            'username': None,  # Remove help text under Username
        }



class supplierForm(forms.ModelForm):
    class Meta:
        model = Supplier
        fields = '__all__'


class productForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'





class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'







class customerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = '__all__'


class inventoryForm(forms.ModelForm):
    class Meta:
        model = Inventory
        fields = '__all__'


class orderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = '__all__'


class saleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = '__all__'


class SalaryForm(forms.ModelForm):
    class Meta:
        model = Salary
        fields = ['employee', 'amount', 'payment_date', 'month', 'year']
        widgets = {
            'payment_date': forms.DateInput(attrs={'type': 'date'}),
        }
