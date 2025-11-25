from django.shortcuts import render, redirect
from .models import UserRegistration

def login_view(request):
    if request.method == "GET":
        return render(request, "login.html")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = UserRegistration.objects.get(email=username, password=password)
            request.session["logged_in"] = True
            return redirect("user_list")
        except UserRegistration.DoesNotExist:
            return render(request, "login.html", {"error": "Invalid username or password"})
        

def user_list_view(request):
    if not request.session.get("logged_in"):
        return redirect("login")

    users = UserRegistration.objects.all()
    return render(request, "user_list.html", {"users": users})
