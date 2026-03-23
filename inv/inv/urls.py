from django.contrib import admin
from django.urls import path,include
import inventory_app
import inventory_app.urls


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('inventory_app.urls')),
]
