from django.urls import path
from general.views import cars, brands, home


app_name = 'cars'

urlpatterns = [
    path('', home.index, name='list'),
    path('car/<int:car_id>/', cars.car_detail, name='detail'), 
    path('load-more-brands/',  brands.load_more_brands, name='load_more_brands'),
    path('load-more-cars/',  cars.load_more_cars, name='load_more_cars'),
] 