from django.contrib import admin
from django.utils.html import format_html
from .models import Employee, Payment


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('photo_tag','first_name', 'last_name', 'position', 'salary')
    readonly_fields = ('photo_tag',)

    def photo_tag(self, obj):
        if obj.photo:
            return format_html('<img src="{}" style="height:50px;width:50px;object-fit:cover;"/>', obj.photo.url)
        return ''
    photo_tag.short_description = 'Photo'


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('employee', 'amount', 'date', 'paid')
