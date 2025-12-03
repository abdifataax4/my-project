from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator 
from .models import Product, Sale, Employee, Customer, Inventory, Supplier, Order, Salary
from .forms import productForm, saleForm, EmployeeForm, customerForm, inventoryForm, supplierForm, orderForm , RegisterForm , SalaryForm

from django.contrib.auth import login , logout , authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages



def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')  # Replace with your dashboard URL name
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {"form": form})

def sign_up(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # ✅ log the user in
            return redirect('dashboard')  # ✅ redirect to dashboard
    else:
        form = RegisterForm()

    return render(request, 'sign_up.html', {"form": form})
    

# def sign_up(request):
    # if request.method == "POST":
    #     form = UserCreationForm(request.POST)
    #     if form.is_valid():
    #         user = form.save()
    #         # Now create Employee profile linked to this user
    #         Employee.objects.create(
    #             user=user,
    #             Emp_Name=user.username,
    #             Emp_Email=user.email if user.email else '',
    #             Emp_Phone='',
    #             Address='',
    #             Position='Employee',  # default role
    #         )
    #         return redirect('login')
    # else:
    #     form = UserCreationForm()
    # return render(request, 'sign_up.html', {"form": form})




def logout_view(request):
    logout(request)
    return redirect('login')



# ====================== PRODUCT ======================
# def dashboard(request):
#     products = Product.objects.all()
#     sales = Sale.objects.all()
#     employees = Employee.objects.all()

#     context = {
#         'products': products,
#         'sales': sales,
#         'employees': employees,
#         'username': request.user.username,
#     }
#     return render(request, 'dashboard.html', context)





# ====================== ORDERS ======================

@login_required
def orders_list(request):
    orders = Order.objects.all()
    return render(request, 'orders.html', {'orders': orders})


@login_required
def add_orders(request):
    if request.method == 'POST':
        form = orderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('orders')
    else:
        form = orderForm()
    return render(request, 'add_orders.html', {'form': form})


@login_required
def view_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    return render(request, 'view_order.html', {'order': order})

@login_required
def update_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    if request.method == 'POST':
        form = orderForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            return redirect('orders')
    else:
        form = orderForm(instance=order)
    return render(request, 'update_order.html', {'form': form})


@login_required
def delete_order(request, pk):
    order = get_object_or_404(Order, pk=pk)
    order.delete()
    return redirect('orders')





@login_required
def view_salary(request, pk):
    salary = get_object_or_404(Salary, pk=pk)
    return render(request, 'view_salary.html', {'salary': salary})

@login_required
def add_salary(request):
    if request.method == 'POST':
        form = SalaryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('salary_list')
    else:
        form = SalaryForm()
    return render(request, 'add_salary.html', {'form': form})

@login_required
def update_salary(request, pk):
    salary = get_object_or_404(Salary, pk=pk)
    if request.method == 'POST':
        form = SalaryForm(request.POST, instance=salary)
        if form.is_valid():
            form.save()
            return redirect('salary_list')
    else:
        form = SalaryForm(instance=salary)
    return render(request, 'update_salary.html', {'form': form})

@login_required
def delete_salary(request, pk):
    salary = get_object_or_404(Salary, pk=pk)
    salary.delete()
    return redirect('salary_list')





@login_required
def dashboard(request):
    user = request.user

    # Default empty data
    products = Product.objects.none()
    sales = Sale.objects.none()
    employees = Employee.objects.none()

    if user.is_superuser:
        products = Product.objects.all()
        sales = Sale.objects.all()
        employees = Employee.objects.all()

    context = {
        'username': user.username,
        'products': products,
        'sales': sales,
        'employees': employees,
    }

    return render(request, 'dashboard.html', context)



@login_required
def add_product(request):
    if request.method == 'POST':
        form = productForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('products')
    else:
        form = productForm()
    return render(request, 'add_product.html', {'form': form})

@login_required
def product_list(request):
    query = request.GET.get('q', '')
    product_list = Product.objects.all()
    
    if query:
        product_list = product_list.filter(
            Q(Item_name__icontains=query) |
            Q(Category__icontains=query) |
            Q(Supplier__Product_name__icontains=query)
        )
    
    paginator = Paginator(product_list, 5)  # Show 5 products per page
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    return render(request, 'products.html', {'products': products, 'query': query})



@login_required
def view_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'view_product.html', {'product': product})

@login_required
def update_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = productForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('products')
    else:
        form = productForm(instance=product)
    return render(request, 'update_product.html', {'form': form})

@login_required
def delete_product(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return redirect('products')

# ====================== SALES ======================

@login_required
def add_sales(request):
    if request.method == 'POST':
        form = saleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('sales')
    else:
        form = saleForm()
    return render(request, 'add_sales.html', {'form': form})


@login_required
def sale_list(request):
    query = request.GET.get('q', '')
    sales_qs = Sale.objects.select_related('Item_name', 'Customer')
    
    if query:
        sales_qs = sales_qs.filter(
            Q(Item_name__Item_name__icontains=query) |
            Q(Customer__Cust_name__icontains=query)
        )

    paginator = Paginator(sales_qs, 5)  # 10 per page
    page = request.GET.get('page')
    sales = paginator.get_page(page)

    return render(request, 'sales.html', {'sales': sales, 'query': query})


@login_required
def view_sale(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    return render(request, 'view_sale.html', {'sale': sale})


@login_required
def update_sale(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    if request.method == 'POST':
        form = saleForm(request.POST, instance=sale)
        if form.is_valid():
            form.save()
            return redirect('sales')
    else:
        form = saleForm(instance=sale)
    return render(request, 'update_sale.html', {'form': form})


@login_required
def delete_sale(request, pk):
    sale = get_object_or_404(Sale, pk=pk)
    sale.delete()
    return redirect('sales')

# ====================== EMPLOYEES ======================


@login_required
def employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            employee = form.save(commit=False)
            employee.save()
            return redirect('employees')
    else:
        form = EmployeeForm()
    return render(request, 'add_employee.html', {'form': form})




@login_required
def employee_list(request):
    query = request.GET.get('q', '')
    employee_list = Employee.objects.all()

    if query:
        employee_list = employee_list.filter(
            Q(Emp_Name__icontains=query) |
            Q(Emp_Email__icontains=query) |
            Q(Emp_Phone__icontains=query) |
            Q(Position__icontains=query)
        )

    paginator = Paginator(employee_list, 5)  # Show 5 employees per page
    page_number = request.GET.get('page')
    employees = paginator.get_page(page_number)

    return render(request, 'employees.html', {
        'employees': employees,
        'query': query
    })


@login_required
def view_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'view_employee.html', {'employee': employee})

@login_required
def update_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employees')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'update_employee.html', {'form': form})

@login_required
def delete_employee(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    return redirect('employees')

# ====================== CUSTOMERS ======================

@login_required
def add_customer(request):
    if request.method == 'POST':
        form = customerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customers')
    else:
        form = customerForm()
    return render(request, 'add_customer.html', {'form': form})


from django.db.models import Q

@login_required
def customer_list(request):
    query = request.GET.get('q', '')
    if query:
        customers = Customer.objects.filter(
            Q(Cust_name__icontains=query) |
            Q(Cust_email__icontains=query) |
            Q(Cust_phone__icontains=query) |
            Q(Address__icontains=query)
        )
    else:
        customers = Customer.objects.all()
    return render(request, 'customers.html', {'customers': customers})

@login_required
def view_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    return render(request, 'view_customer.html', {'customer': customer})

@login_required
def update_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        form = customerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect('customers')
    else:
        form = customerForm(instance=customer)
    return render(request, 'update_customer.html', {'form': form})

@login_required
def delete_customer(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    customer.delete()
    return redirect('customers')

# ====================== INVENTORY ======================

@login_required
def add_inventory(request):
    if request.method == 'POST':
        form = inventoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inventorys')
    else:
        form = inventoryForm()
    return render(request, 'add_inventory.html', {'form': form})

@login_required
def inventory_list(request):
    query = request.GET.get('q', '')
    inventory_list = Inventory.objects.all()

    if query:
        inventory_list = inventory_list.filter(
            Q(Product__Item_name__icontains=query)
        )

    paginator = Paginator(inventory_list, 5)  # Show 5 items per page
    page_number = request.GET.get('page')
    inventorys = paginator.get_page(page_number)

    return render(request, 'inventory.html', {
        'inventorys': inventorys,
        'query': query
    })


@login_required
def view_inventory(request, pk):
    inventory = get_object_or_404(Inventory, pk=pk)
    return render(request, 'view_inventory.html', {'inventory': inventory})

@login_required
def update_inventory(request, pk):
    inventory = get_object_or_404(Inventory, pk=pk)
    if request.method == 'POST':
        form = inventoryForm(request.POST, instance=inventory)
        if form.is_valid():
            form.save()
            return redirect('inventorys')
    else:
        form = inventoryForm(instance=inventory)
    return render(request, 'update_inventory.html', {'form': form})

@login_required
def delete_inventory(request, pk):
    inventory = get_object_or_404(Inventory, pk=pk)
    inventory.delete()
    return redirect('inventorys')

# ====================== SUPPLIERS ======================

@login_required
def add_supplier(request):
    if request.method == 'POST':
        form = supplierForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('suppliers')
    else:
        form = supplierForm()
    return render(request, 'add_supplier.html', {'form': form})

@login_required
def supplier_list(request):
    query = request.GET.get('q', '')
    supplier_list = Supplier.objects.all()

    if query:
        supplier_list = supplier_list.filter(
            Q(Supplier_name__icontains=query) |
            Q(Supplier_email__icontains=query) |
            Q(Supplier_phone__icontains=query) |
            Q(Supplier_address__icontains=query)
        )

    paginator = Paginator(supplier_list, 5)  # 5 per page
    page_number = request.GET.get('page')
    suppliers = paginator.get_page(page_number)

    return render(request, 'suppliers.html', {
        'suppliers': suppliers,
        'query': query
    })



@login_required
def view_supplier(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    return render(request, 'view_supplier.html', {'supplier': supplier})


@login_required
def update_supplier(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    if request.method == 'POST':
        form = supplierForm(request.POST, instance=supplier)
        if form.is_valid():
            form.save()
            return redirect('suppliers')
    else:
        form = supplierForm(instance=supplier)
    return render(request, 'update_supplier.html', {'form': form})


@login_required
def delete_supplier(request, pk):
    supplier = get_object_or_404(Supplier, pk=pk)
    supplier.delete()
    return redirect('suppliers')

# ====================== DEPARTMENTS ======================




@login_required
def salary_list(request):
    query = request.GET.get('q', '')
    salaries = Salary.objects.select_related('employee').all()

    if query:
        salaries = salaries.filter(
            Q(employee__Emp_Name__icontains=query) |
            Q(amount__icontains=query) |
            Q(payment_date__icontains=query) |
            Q(month__icontains=query) |
            Q(year__icontains=query)
        )

    paginator = Paginator(salaries, 5)  # Show 5 salaries per page
    page_number = request.GET.get('page')
    salaries = paginator.get_page(page_number)

    return render(request, 'salary_list.html', {
        'salaries': salaries,
        'query': query,
    })

