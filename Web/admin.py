from django.contrib import admin
from .models import Destination

class admin_destination(admin.ModelAdmin):
    list_display = ('name', 'description', 'short_detail', 'image_url', 'country')

    @admin.display(description='Detail')
    def short_detail(self, obj):
        return (obj.detail[:50] + '...') if len(obj.detail) > 50 else obj.detail

admin.site.register(Destination, admin_destination)
