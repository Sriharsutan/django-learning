from django.shortcuts import render
from .models import AllProducts

# Create your views here.
def index(request):

    # p1 = AllProducts()
    # p1.category = "Smartphones"
    # p1.model_name = "iPhone 14 Pro"
    # p1.img = "product-4.png"
    # p1.old_price = 119900
    # p1.new_price = 109900
    # p1.sale = True
    # p1.new = False

    # p2 = AllProducts()
    # p2.category = "Laptops"
    # p2.model_name = "MacBook Pro 16-inch"
    # p2.img = "product-5.png"
    # p2.old_price = 249900
    # p2.new_price = 239900
    # p2.sale = False
    # p2.new = True

    # p3 = AllProducts()
    # p3.category = "Tablets"
    # p3.model_name = "iPad Pro"
    # p3.img = "product-6.png"
    # p3.old_price = 99900    
    # p3.new_price = 89900
    # p3.sale = True
    # p3.new = True

    #products = [p1, p2, p3]

    products = AllProducts.objects.all()

    return render(request, 'index.html', {'products': products})