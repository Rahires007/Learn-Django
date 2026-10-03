from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Employee


# =====================================
# Admin Check
# =====================================

def is_admin(user):
    return user.is_authenticated and user.is_staff


# =====================================
# Dashboard
# Everyone who is logged in can view
# =====================================

@login_required(login_url='Login')
def Dashboard(request):

    Employees_List = Employee.objects.all()

    return render(
        request,
        'Employees/Dashboard.html',
        {
            'Employees': Employees_List
        }
    )


# =====================================
# Add Employee
# Admin only
# =====================================

@login_required(login_url='Login')
@user_passes_test(is_admin, login_url='Login')
def Form(request):

    if request.method == "POST":

        Name = request.POST.get("Name")
        City = request.POST.get("City")
        Salary = request.POST.get("Salary")

        Employee.objects.create(
            Name=Name,
            City=City,
            Salary=Salary
        )

        return redirect('Dashboard')

    return render(
        request,
        'Employees/Form.html'
    )


# =====================================
# Edit Employee
# Admin only
# =====================================

@login_required(login_url='Login')
@user_passes_test(is_admin, login_url='Login')
def Edit(request, pk):

    Emp = get_object_or_404(
        Employee,
        pk=pk
    )

    if request.method == "POST":

        Emp.Name = request.POST.get("Name")
        Emp.City = request.POST.get("City")
        Emp.Salary = request.POST.get("Salary")

        Emp.save()

        return redirect('Dashboard')

    return render(
        request,
        'Employees/Edit.html',
        {
            'Emp': Emp
        }
    )


# =====================================
# Delete Employee
# Admin only
# =====================================

@login_required(login_url='Login')
@user_passes_test(is_admin, login_url='Login')
def Delete(request, pk):

    Emp = get_object_or_404(
        Employee,
        pk=pk
    )

    if request.method == "POST":

        Emp.delete()

        return redirect('Dashboard')

    return redirect('Dashboard')


# =====================================
# Login
# =====================================

def Login(request):

    if request.user.is_authenticated:
        return redirect('Dashboard')

    if request.method == "POST":

        username = request.POST.get("Username")
        password = request.POST.get("Password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('Dashboard')

        return render(
            request,
            'Employees/Login.html',
            {
                'error': 'Invalid username or password.'
            }
        )

    return render(
        request,
        'Employees/Login.html'
    )


# =====================================
# Logout
# =====================================

@login_required(login_url='Login')
def Logout(request):

    logout(request)

    return redirect('Login')
