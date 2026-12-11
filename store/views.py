from django.shortcuts import render
from django.db import DatabaseError
from .models import Product

# Create your views here.
def home(request):
    try:
        products = Product.objects.select_related('category').all()
    except DatabaseError:
        # Keep the storefront available when the configured database is offline.
        products = []
    return render(request, 'home.html', {'products': products})
