# accounts/views/authentication/register.py
import random
import cloudinary
from django.shortcuts import render, redirect
from accounts.models.user.user import User
from accounts.models.user.role import Role
from django.contrib.auth.hashers import make_password
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
from django.core.mail import send_mail
from django.conf import settings


def register_view(request):
    if request.session.get('user_id'):
        return redirect('accounts:profile')

    step_param = request.GET.get('step')
    if step_param:
        request.session['register_step'] = step_param
    step = request.session.get('register_step', 'info')

    errors = {}
    if request.method == 'POST':
        if step == 'info':
            errors = handle_info_step(request)
            if not errors:
                request.session['register_step'] = 'password'
                return redirect('accounts:register')
        elif step == 'password':
            errors = handle_password_step(request)
            if not errors:
                request.session['register_step'] = 'email'   
                send_confirmation_code(request)     
                return redirect('accounts:register')
        elif step == 'email':
            errors = handle_email_confirmation_step(request)
            if not errors:
                return redirect('accounts:profile')

    return render(request, 'accounts/register/index.html', {
        'step': step,
        'errors': errors
    })


def handle_info_step(request):
    first_name = request.POST.get('first_name', '').strip()
    last_name = request.POST.get('last_name', '').strip()
    email = request.POST.get('email', '').strip()
    agree = request.POST.get('agree')

    errors = {}

    if not first_name:
        errors['first_name'] = "Введіть ім'я"
    if not last_name:
        errors['last_name'] = "Введіть прізвище"
    if not email:
        errors['email'] = "Введіть email або телефон"
    elif User.objects.filter(email=email).exists():
        errors['email'] = "Користувач з таким email вже існує"
    if not agree:
        errors['agree'] = "Потрібно прийняти умови"

    if not errors:
        request.session['register_data'] = {
            'first_name': first_name,
            'last_name': last_name,
            'email': email,
        }

    return errors

def handle_password_step(request):
    password = request.POST.get('password', '').strip()
    repeat = request.POST.get('repeat_password', '').strip()

    errors = {}

    if not password:
        errors['password'] = "Введіть пароль"
    if not repeat:
        errors['repeat_password'] = "Повторіть пароль"
    elif password != repeat:
        errors['repeat_password'] = "Паролі не співпадають"

    data = request.session['register_data']
    if not data:
        errors['general'] = "Дані для реєстрації відсутні. Поверніться до першого кроку."

    if not errors:
        data['password'] = make_password(password)
        request.session['register_data'] = data

    return errors

def handle_email_confirmation_step(request):
    numbers = request.POST.get('numbers', '').strip()
    errors = {}

    attempts = request.session.get('register_attempts', 0)
    if attempts >= 3:
        errors['numbers'] = "Занадто багато спроб"

    if not numbers:
        errors['numbers'] = "Введіть код"

    if numbers != request.session.get('verify_code'):
        attempts += 1
        request.session['register_attempts'] = attempts

        errors['numbers'] = f"Код не правильний (залишилось {3 - attempts} спроб)"

    if not errors:    
        data = request.session['register_data']
        if not data:
            errors['numbers'] = "Дані для реєстрації відсутні"

        if not errors:
            try:
                role = Role.objects.get(name="user")
            except Role.DoesNotExist:
                role = None

            initial = data['first_name'][0].upper()
            avatar_file = create_avatar(initial)
            result = cloudinary.uploader.upload(
                avatar_file,
                folder="profile_avatars"
            )

            avatar_url = result["secure_url"]
            user = User.objects.create(
                name=f"{data['first_name']}",
                surname=f"{data['last_name']}",
                email=data['email'],
                password=data['password'],
                role=role,
                image=avatar_url
            )
            

            request.session['user_id'] = user.id
            request.session.pop('register_step', None)
            request.session.pop('register_data', None)
            request.session.pop('register_attempts', None)
            request.session.pop('verify_code', None)

    return errors

def create_avatar(initial):
    img = Image.new("RGB", (200, 200), "#ff6b00")
    draw = ImageDraw.Draw(img)

    font = ImageFont.truetype("arial.ttf", 120)
    draw.text((60, 40), initial, fill="white", font=font)

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    buffer.seek(0)

    return buffer

def send_confirmation_code(request):
    data = request.session.get('register_data')

    if not data:
        return False

    code = str(random.randint(100000, 999999))

    request.session['verify_code'] = code
    request.session['register_attempts'] = 0

    send_mail(
        'Код підтвердження',
        f'Ваш код підтвердження: {code}',
        settings.DEFAULT_FROM_EMAIL,
        [data['email']],
        fail_silently=False,
    )

    return True