from django.contrib import admin
from .models import Product, Enquiry, SiteSettings

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_available", "featured", "created_at")
    list_filter = ("category", "is_available", "featured")
    search_fields = ("name", "short_description", "description")
    list_editable = ("is_available", "featured")
    prepopulated_fields = {"slug": ("name",)}

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "phone", "state", "product", "status", "created_at")
    list_filter = ("status", "state", "created_at")
    search_fields = ("name", "company", "phone", "email", "product")
    list_editable = ("status",)
    readonly_fields = ("created_at",)

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Business details", {"fields": ("company_name", "tagline", "business_email", "phone", "whatsapp_number", "address")}),
        ("About section", {"fields": ("about_text",)}),
    )
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()
