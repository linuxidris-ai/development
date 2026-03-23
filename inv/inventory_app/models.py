from django.db import models

class WarehouseDepartment(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = "Warehouse Departments"

    def __str__(self):
        return self.name


class Inventory(models.Model):
    name = models.CharField(max_length=50)
    department = models.ForeignKey(WarehouseDepartment, on_delete=models.CASCADE, related_name='inventories')
    quantity = models.PositiveIntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Inventories"

    def __str__(self):
        return f"{self.name} ({self.quantity} in stock)"

    def total_value(self):
        return self.quantity * self.price