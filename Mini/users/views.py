from django.shortcuts import render,redirect
from django.contrib import messages
import users.form as forms
import users.models as models
from users.models import CustomUser

from django.contrib.auth import login, authenticate, logout
# Create your views here.

def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == "POST":
        identifier = request.POST.get('identifier')  # bu username yoki telefon
        password = request.POST.get('password')

        # Avval username sifatida tekshiramiz
        user = authenticate(request, username=identifier, password=password)
        if user is None:
            # Endi telefon raqami sifatida qidiramiz
            try:
                user_obj = CustomUser.objects.get(phone_number=identifier)
                user = authenticate(request, username=user_obj.username, password=password)
            except CustomUser.DoesNotExist:
                user = None

        if user is not None:
            login(request, user)  # ✅ Bu foydalanuvchi ma'lumotlarini sessionga saqlaydi!
            return redirect('/')
        else:
            messages.error(request, "Login yoki parol noto‘g‘ri.")
    
    return render(request, "login.html")

def register_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == "POST":
        form = forms.UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Muvaffaqiyatli ro‘yxatdan o‘tdingiz!")
            return redirect('/')
        else:
            messages.error(request, "Ma'lumotlarni to'g'ri kiriting.")
    else:
        form = forms.UserForm()

    return render(request, "register.html", {"form": form})


def user_ui(request):
    # ✅ Joriy foydalanuvchi — request.user
    current_user = request.user

    # Agar kerak bo'lsa, boshqa foydalanuvchilarni ham olish (faqat admin uchun)
    all_users = []
    if current_user.role == 'admin':
        all_users = models.CustomUser.objects.all()

    return render(request, "admin_ui.html", {
        "current_user": current_user,
        "all_users": all_users,  # faqat admin ko'radi
    })
