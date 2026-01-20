from django.contrib import admin
from django.utils.html import format_html

from .models import *

# Register your models here.

class PersonAdmin(admin.ModelAdmin):

    list_display = ["image_tag", "name", "age", "address"]
    readonly_fields = ["image_tag"]
    # fields = ["image_tag", "photo", "name", "age", "address"]

    def get_fieldsets(self, request, obj):
        if obj and obj.photo is not None:
            return ((None, {'fields': ("image_tag", "photo", "name", "age", "address")}),)
        return ((None, {'fields': ("photo", "name", "age", "address")}),)


admin.site.register(Person, PersonAdmin)
