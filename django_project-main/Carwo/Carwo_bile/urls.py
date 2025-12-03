# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('login/', views.login_view, name='login'),
    path('sign-up/', views.sign_up, name='sign_up'),

    path('logout/', views.logout_view, name='logout'),

    path('products/', views.product_list, name='products'),
    path('products/add/', views.add_product, name='add_product'),

    path('sales/', views.sale_list, name='sales'),
    path('sales/add/', views.add_sales, name='sale'),

    path('employees/', views.employee_list, name='employees'),
    path('employees/add/', views.employee, name='register_employee'),

    path('customers/', views.customer_list, name='customers'),
    path('customers/add/', views.add_customer, name='add_customer'),


    path('inventory/', views.inventory_list, name='inventorys'),
    path('inventory/add/', views.add_inventory, name='add_inventory'),

    path('suppliers/', views.supplier_list, name='suppliers'),
    path('suppliers/add/', views.add_supplier, name='add_supplier'),


    path('orderss/', views.orders_list, name='orders'),
    path('order/add', views.add_orders, name='add_orders'),


    path('salaries/', views.salary_list, name='salary_list'),
    path('salary/add/', views.add_salary, name='add_salary'),
    path('salary/<int:pk>/', views.view_salary, name='view_salary'),
    path('salary/<int:pk>/edit/', views.update_salary, name='update_salary'),
    path('salary/<int:pk>/delete/', views.delete_salary, name='delete_salary'),



     # ✅ Actions
    path('sales/<int:pk>/', views.view_sale, name='view_sale'),
    path('sales/<int:pk>/edit/', views.update_sale, name='update_sale'),
    path('sales/<int:pk>/delete/', views.delete_sale, name='delete_sale'),


     # ✅ Actions
    path('employees/<int:pk>/', views.view_employee, name='view_employee'),
    path('employees/<int:pk>/edit/', views.update_employee, name='update_employee'),
    path('employees/<int:pk>/delete/', views.delete_employee, name='delete_employee'),


     # ✅ Actions
    path('customers/<int:pk>/', views.view_customer, name='view_customer'),
    path('customers/<int:pk>/edit/', views.update_customer, name='update_customer'),
    path('customers/<int:pk>/delete/', views.delete_customer, name='delete_customer'),


     # ✅ Actions
    path('inventory/<int:pk>/', views.view_inventory, name='view_inventory'),
    path('inventory/<int:pk>/edit/', views.update_inventory, name='update_inventory'),
    path('inventory/<int:pk>/delete/', views.delete_inventory, name='delete_inventory'),


     # ✅ Actions
    path('suppliers/<int:pk>/', views.view_supplier, name='view_supplier'),
    path('suppliers/<int:pk>/edit/', views.update_supplier, name='update_supplier'),
    path('suppliers/<int:pk>/delete/', views.delete_supplier, name='delete_supplier'),


     # ✅ Actions
    path('orderss/<int:pk>/', views.view_order, name='view_order'),
    path('orderss/<int:pk>/edit/', views.update_order, name='update_order'),
    path('orderss/<int:pk>/delete/', views.delete_order, name='delete_order'),


     # ✅ Actions
    path('products/<int:pk>/', views.view_product, name='view_product'),
    path('products/<int:pk>/edit/', views.update_product, name='update_product'),
    path('products/<int:pk>/delete/', views.delete_product, name='delete_product'),



]
