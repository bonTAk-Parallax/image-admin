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



# from django.forms.widgets import ClearableFileInput
# from django.utils.html import format_html
# from django import forms

# class ImagePreviewWidget(ClearableFileInput):
#     def render(self, name, value, attrs=None, renderer=None):
#         input_html = super().render(name, value, attrs, renderer)

#         if value and hasattr(value, "url"):
#             preview = format_html(
#                 '<img src="{}" width="50" height="40" style="display:block; margin-bottom:5px;" />',
#                 value.url
#             )
#             return format_html("{}{}", preview, input_html)

#         return input_html


# class PersonAdminForm(forms.ModelForm):
#     class Meta:
#         model = Person
#         fields = "__all__"
#         widgets = {
#             "photo": ImagePreviewWidget,
#         }

# class PersonAdmin(admin.ModelAdmin):
#     form = PersonAdminForm
#     list_display = ["image_tag", "name", "age", "address"]


# admin.site.register(Person, PersonAdmin)