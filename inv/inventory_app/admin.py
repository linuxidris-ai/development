from django.contrib import admin
from .models import WarehouseDepartment, Inventory

@admin.register(WarehouseDepartment)
class WarehouseDepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'description']
    search_fields = ['name']


@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'department', 'quantity', 'price', 'total_value', 'category']
    list_filter = ['department', 'category', 'created_at']
    search_fields = ['name', 'category']
    
    def total_value(self, obj):
        return f"${obj.total_value():.2f}"
    total_value.short_description = 'Total Value'