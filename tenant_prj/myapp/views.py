from django.http import HttpResponse
from .models import Product

def home(request):
    products = Product.objects.all()
    return HttpResponse("<br>".join([p.title for p in products]))
