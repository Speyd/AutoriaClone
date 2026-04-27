from django.urls import path
from main.views import cars, brands, home
from main.views.order.order import confirm_payment_view, get_price_view


app_name = 'cars'

urlpatterns = [
    path('', home.index, name='list'),
    path('car/<int:car_id>/', cars.car_detail, name='detail'), 
    path('load-more-brands/',  brands.load_more_brands, name='load_more_brands'),
    path('load-more-cars/',  cars.load_more_cars, name='load_more_cars'),
    path('car/order/<int:car_id>/price/', get_price_view, name='price'),
    path('car/order/<int:car_id>/confirm/', confirm_payment_view, name='confirm'),
] 