def user_create_html(request):
    if request.method == "POST":
        UserRegistration.objects.create(
            first_name=request.POST["first_name"],
            last_name=request.POST["last_name"],
            email=request.POST["email"],
            password=request.POST["password"],
            gender=request.POST["gender"],
        )
        return redirect("users_list")

    return render(request, "registration/user_form.html", {
        "title": "Add User",
        "user": {}
    })


def user_update_html(request, pk):
    user = UserRegistration.objects.get(id=pk)

    if request.method == "POST":
        user.first_name = request.POST["first_name"]
        user.last_name = request.POST["last_name"]
        user.email = request.POST["email"]
        user.password = request.POST["password"]
        user.gender = request.POST["gender"]
        user.save()
        return redirect("users_list")

    return render(request, "registration/user_form.html", {
        "title": "Edit User",
        "user": user
    })


def user_delete_html(request, pk):
    user = UserRegistration.objects.get(id=pk)

    if request.method == "POST":
        user.delete()
        return redirect("users_list")

    return render(request, "registration/user_confirm_delete.html", {
        "user": user
    })
