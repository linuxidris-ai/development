from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import WarehouseDepartment, Inventory


def home(request):
    """Home page with summary statistics"""
    total_items = Inventory.objects.count()
    total_departments = WarehouseDepartment.objects.count()
    low_stock = Inventory.objects.filter(quantity__lt=10).count()
    
    context = {
        'total_items': total_items,
        'total_departments': total_departments,
        'low_stock': low_stock,
    }
    return render(request, 'inventory/home.html', context)


def inventory_list(request):
    """Show all inventory items"""
    items = Inventory.objects.all().select_related('department')
    return render(request, 'inventory/inventory_list.html', {'items': items})


def department_list(request):
    """Show all departments"""
    departments = WarehouseDepartment.objects.prefetch_related('inventories')
    return render(request, 'inventory/department_list.html', {'departments': departments})


def add_item(request):
    """Add new inventory item (simple version)"""
    if request.method == 'POST':
        name = request.POST.get('name')
        department_id = request.POST.get('department')
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')
        category = request.POST.get('category')
        
        department = get_object_or_404(WarehouseDepartment, id=department_id)
        
        Inventory.objects.create(
            name=name,
            department=department,
            quantity=quantity,
            price=price,
            category=category
        )
        messages.success(request, f'{name} added successfully!')
        return redirect('inventory_list')
    
    departments = WarehouseDepartment.objects.all()
    return render(request, 'inventory/add_item.html', {'departments': departments})


def delete_item(request, item_id):
    """Delete an item"""
    item = get_object_or_404(Inventory, id=item_id)
    item_name = item.name
    item.delete()
    messages.success(request, f'{item_name} deleted!')
    return redirect('inventory_list')

def low_stock_items(request):
    """Show all items with low stock (less than 10)"""
    low_stock = Inventory.objects.filter(quantity__lt=10).order_by('quantity')
    return render(request, 'inventory/low_stock.html', {'items': low_stock})