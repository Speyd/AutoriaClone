from django.urls import path
from accounts.views.authentication import login, register
from accounts.views.car import delete_car, favorite_car, load_car, manage_car, purchased_car
from accounts.views.profile import profile, settings

app_name = 'accounts'

urlpatterns = [
    path("auth/google/", login.google_login, name="google_login"),

    path('login/', login.login_view, name='login'),
    path('register/', register.register_view, name='register'),
    path('logout/', profile.logout_view, name='logout'),
    
    path('profile/', profile.profile_view, name='profile'),
    path("profile/settings/", settings.settings_view, name='profile_settings'),

    
    path("profile/cars/", load_car.profile_cars_view, name='profile_cars'),
    path('profile/cars/create/', manage_car.create_car_view, name='profile_cars_create'),
    path('profile/cars/<int:id>/edit/', manage_car.edit_profile_car_view, name='profile_cars_edit'),
    path('profile/cars/<int:id>/delete/', delete_car.delete_profile_car, name='profile_cars_delete'),

    path("profile/favorite_cars/", favorite_car.favorite_cars_view, name='profile_favorite_cars'),
    path('profile/favorite_cars/<int:id>/create/', favorite_car.create_favorite_car_view, name='profile_favorite_cars_create'),
    path('profile/favorite_cars/<int:id>/delete/', favorite_car.delete_favorite_car_view, name='profile_favorite_cars_delete'),
    path('profile/favorite_cars/load-more/', favorite_car.load_more_favorite_cars, name='profile_load_more_favorite_cars'),
    path('profile/favorite_cars/<int:id>/toggle/', favorite_car.toggle_favorite_car, name='profile_toggle_favorite_car'),

    path("profile/purchased_cars/", purchased_car.purchased_cars_view, name='profile_purchased_cars'),
    path('profile/purchased_cars/load-more/', purchased_car.load_more_purchased_cars, name='profile_load_more_purchased_cars'),

    path("profile/cars/load-more/", load_car.load_profile_more_cars, name="profile_load_more_cars"),
]