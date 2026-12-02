from django.contrib import admin
from .models import FoodItem, Administration, Contact

admin.site.register(FoodItem)
admin.site.register(Administration)
admin.site.register(Contact)