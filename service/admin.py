from django.contrib import admin
from service.modles import Service
class ServiceAdmin(admin.ModelAdmin):
    list_display=('service_title','service_desc')
admin.site.register(Service,ServiceAdmin)
