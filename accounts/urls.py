from django.urls import path
from accounts.views.admin import admin, brand, city, fuel, model, region, transmission, type_transport, user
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

    path('admin/', admin.admin_view, name='admin'),

    path('admin/users', user.users_view, name='admin_users'),
    path('admin/users/<int:user_id>/edit/', user.user_edit, name='admin_users_edit'),
    path('admin/users/load-more/', user.load_more_users, name='admin_load_more_users'),

    path('admin/cars/', load_car.admin_cars_view, name='admin_cars'),
    path('admin/cars/<int:id>/edit/', manage_car.edit_admin_car_view, name='admin_cars_edit'),
    path('admin/cars/<int:id>/delete/', delete_car.delete_admin_car, name='admin_cars_delete'),
    path("admin/cars/load-more/", load_car.load_admin_more_cars, name="admin_load_more_cars"),

    path('admin/brands/', brand.brands_view, name='admin_brands'),
    path('admin/brands/create/', brand.create_brand_view, name='admin_brands_create'),
    path('admin/brands/<int:id>/edit/', brand.edit_brand_view, name='admin_brands_edit'),
    path('admin/brands/<int:id>/delete/', brand.delete_brand_view, name='admin_brands_delete'),
    path("admin/brands/load-more/", brand.load_more_brands, name="admin_load_more_brands"),

    path('admin/models/', model.models_view, name='admin_models'),
    path('admin/models/create/', model.create_model_view, name='admin_models_create'),
    path('admin/models/<int:id>/edit/', model.edit_model_view, name='admin_models_edit'),
    path('admin/models/<int:id>/delete/', model.delete_model_view, name='admin_models_delete'),
    path("admin/models/load-more/", model.load_more_models, name="admin_load_more_models"),

    path('admin/fuels/', fuel.fuels_view, name='admin_fuels'),
    path('admin/fuels/create/', fuel.create_fuel_view, name='admin_fuels_create'),
    path('admin/fuels/<int:id>/edit/', fuel.edit_fuel_view, name='admin_fuels_edit'),
    path('admin/fuels/<int:id>/delete/', fuel.delete_fuel_view, name='admin_fuels_delete'),
    path("admin/fuels/load-more/", fuel.load_more_fuels, name="admin_load_more_fuels"),

    path('admin/transmissions/', transmission.transmissions_view, name='admin_transmissions'),
    path('admin/transmissions/create/', transmission.create_transmission_view, name='admin_transmissions_create'),
    path('admin/transmissions/<int:id>/edit/', transmission.edit_transmission_view, name='admin_transmissions_edit'),
    path('admin/transmissions/<int:id>/delete/', transmission.delete_transmission_view, name='admin_transmissions_delete'),
    path("admin/transmissions/load-more/", transmission.load_more_transmissions, name="admin_load_more_transmissions"),

    path('admin/type_transports/', type_transport.type_transports_view, name='admin_type_transports'),
    path('admin/type_transports/create/', type_transport.create_type_transport_view, name='admin_type_transports_create'),
    path('admin/type_transports/<int:id>/edit/', type_transport.edit_type_transport_view, name='admin_type_transports_edit'),
    path('admin/type_transports/<int:id>/delete/', type_transport.delete_type_transport_view, name='admin_type_transports_delete'),
    path("admin/type_transports/load-more/", type_transport.load_more_type_transports, name="admin_load_more_type_transports"),


    path('admin/regions/', region.regions_view, name='admin_regions'),
    path('admin/regions/create/', region.create_region_view, name='admin_regions_create'),
    path('admin/regions/<int:id>/edit/', region.edit_region_view, name='admin_regions_edit'),
    path('admin/regions/<int:id>/delete/', region.delete_region_view, name='admin_regions_delete'),
    path("admin/regions/load-more/", region.load_more_regions, name="admin_load_more_regions"),

    path('admin/cities/', city.cities_view, name='admin_cities'),
    path('admin/cities/create/', city.create_city_view, name='admin_cities_create'),
    path('admin/cities/<int:id>/edit/', city.edit_city_view, name='admin_cities_edit'),
    path('admin/cities/<int:id>/delete/', city.delete_city_view, name='admin_cities_delete'),
    path("admin/cities/load-more/", city.load_more_cities, name="admin_load_more_cities"),
    
    path('api/brands/', brand.brand_search, name='api_brands'),
    path('api/models/', model.model_search, name='api_models'),
    path('api/cities/', city.city_search, name='api_cities'),


]