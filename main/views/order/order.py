from rest_framework.decorators import api_view
from django.shortcuts import redirect, render
from rest_framework.response import Response
from django.utils import timezone
from web3 import Web3
from django.conf import settings

from accounts.views.profile.profile import get_user
from main.models.car.car import Car
from main.views.order.crypto import usd_to_eth

web3 = Web3(Web3.HTTPProvider(settings.INFURA_URL))


@api_view(["GET"])
def get_price_view(request, car_id):
    user = get_user(request)
    if not user:
        return redirect('accounts:login')
    
    car = Car.objects.get(id=car_id)
    eth_price = usd_to_eth(car.price)

    return Response({
        "usd_price": str(car.price),
        "eth_price": str(eth_price)
    })


@api_view(["POST"])
def confirm_payment_view(request, car_id):
    user = get_user(request)
    if not user:
        return redirect('accounts:login')
    
    try:
        tx_hash = request.data.get("tx_hash")
        
        if not tx_hash:
            return Response({"error": "tx_hash missing"}, status=400)

        car = Car.objects.get(id=car_id)
        if user.id == car.seller.id or car.is_sold:  
            return redirect('cars:list')
 
        car.is_sold = True
        car.tx_hash = tx_hash
        car.sold_at = timezone.now()
        car.buyer = user
        car.save()

        return Response({"status": "success"})

    except Exception as e:
        print(f"PAYMENT ERROR: {str(e)}") 
        return Response({"error": str(e)}, status=500)