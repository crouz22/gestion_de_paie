from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Employee, Payment
from .forms import EmployeeForm, PaymentForm


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('employee_list')
        else:
            return render(request, 'payroll/login.html', {'error': 'Identifiants invalides'})
    return render(request, 'payroll/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')


@login_required
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'payroll/employee_list.html', {'employees': employees})


@login_required
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'payroll/add_employee.html', {'form': form})


@login_required
def edit_employee(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=emp)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=emp)
    return render(request, 'payroll/add_employee.html', {'form': form, 'editing': True})


@login_required
def delete_employee(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        emp.delete()
        return redirect('employee_list')
    return render(request, 'payroll/confirm_delete.html', {'employee': emp})


@login_required
def manage_payments(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    payments = emp.payments.all()
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            pay = form.save(commit=False)
            pay.employee = emp
            pay.save()
            return redirect('manage_payments', pk=pk)
    else:
        form = PaymentForm()
    return render(request, 'payroll/manage_payments.html', {'employee': emp, 'payments': payments, 'form': form})
