from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm

def home(request):
    return render(request, 'chopee/home.html')

def product_list(request):
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'chopee/product/list.html', {'products': products})

def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('chopee:product_list')
    else:
        form = ProductForm()
    return render(request, 'chopee/product/create.html', {'form': form})

def product_retrieve(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'chopee/product/retrieve.html', {'product': product})

def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('chopee:retrieve', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    return render(request, 'chopee/product/update.html', {'form': form, 'product': product})

def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('chopee:product_list')
    return render(request, 'chopee/product/delete.html', {'product': product})