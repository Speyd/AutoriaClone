from django.shortcuts import redirect, render
from django.contrib.auth.hashers import check_password
from accounts.models.user.user import User

import urllib.parse


def login_view(request):
    if request.session.get('user_id'):
        return redirect('accounts:profile')
    
    request.session.pop('register_step', None)
    request.session.pop('register_data', None)

    errors = {}

    if request.method == 'POST':
        email, password, errors = validate_login_data(request)
        remember = request.POST.get('remember')

        if not errors:
            user, auth_error = authenticate_user(email, password)
            if user:
                set_session(request, user, remember)
                return redirect('accounts:profile')
            else:
                errors['general'] = auth_error

    return render(request, 'accounts/login/index.html', {'errors': errors})


def validate_login_data(request):
    errors = {}
    email = request.POST.get('email', '').strip()
    password = request.POST.get('password', '').strip()

    if not email:
        errors['email'] = "Введіть email або телефон"
    if not password:
        errors['password'] = "Введіть пароль"

    return email, password, errors


def authenticate_user(email, password):
    try:
        user = User.objects.get(email=email)
        if check_password(password, user.password):
            return user, None
        return None, "Невірний email або пароль"
    except User.DoesNotExist:
        return None, "Невірний email або пароль"


def set_session(request, user, remember):
    request.session['user_id'] = user.id
    if not remember:
        request.session.set_expiry(0)
    else:
        request.session.set_expiry(60 * 60 * 24 * 14)




def google_login(request):
    params = {
        "client_id": "955118630833-437aah0mo9oa25gpohqvv5v9qso8661s.apps.googleusercontent.com",
        "redirect_uri": "http://127.0.0.1:8000/auth/google/login/callback/",
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "offline",
        "prompt": "consent",
    }

    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(params)
    return redirect(url)


import requests
from django.shortcuts import redirect
from accounts.models.user.user import User

def google_callback(request):
    code = request.GET.get("code")
    if not code:
        return redirect("accounts:login")

    token_response = requests.post(
        "https://oauth2.googleapis.com/token",
        data={
            "code": code,
            "client_id": "955118630833-437aah0mo9oa25gpohqvv5v9qso8661s.apps.googleusercontent.com",
            "client_secret": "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",
            "redirect_uri": "http://127.0.0.1:8000/auth/google/login/callback/",
            "grant_type": "authorization_code",
        }
    ).json()

    access_token = token_response.get("access_token")
    if not access_token:
        return redirect("accounts:login")

    user_info = requests.get(
        "https://openidconnect.googleapis.com/v1/userinfo",
        headers={"Authorization": f"Bearer {access_token}"}
    ).json()

    email = user_info.get("email")
    if not email:
        return redirect("accounts:login")

    name = (
        user_info.get("given_name")
        or user_info.get("name")     
        or email.split("@")[0]
    )

    surname = (
        user_info.get("family_name")
        or ""
    )

    user, created = User.objects.get_or_create(
        email=email,
        defaults={
            "name": name,
            "surname": surname,
            "image": user_info.get("picture") or "",
        }
    )

    request.session["user_id"] = user.id

    return redirect("accounts:profile")