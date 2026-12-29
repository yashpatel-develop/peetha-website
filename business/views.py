from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from .models import Product, Enquiry, SiteSettings
from .forms import EnquiryForm
from django.conf import settings
from django.core.mail import send_mail

def common_context():
    return {"site": SiteSettings.get_settings()}

def home(request):
    products = Product.objects.filter(is_available=True)
    featured = products.filter(featured=True)[:3]
    if not featured:
        featured = products[:3]
    context = common_context()
    context.update({"products": featured, "product_count": products.count()})
    return render(request, "business/home.html", context)

def product_list(request):
    qs = Product.objects.filter(is_available=True)
    category = request.GET.get("category", "")
    if category:
        qs = qs.filter(category=category)
    page_obj = Paginator(qs, 9).get_page(request.GET.get("page"))
    context = common_context()
    context.update({"page_obj": page_obj, "selected_category": category, "categories": Product.CATEGORY_CHOICES})
    return render(request, "business/products.html", context)

def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    context = common_context()
    context["product"] = product
    return render(request, "business/product_detail.html", context)

@require_http_methods(["GET", "POST"])
def contact(request):
    form = EnquiryForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        enquiry = form.save()

        subject = f"New PEETHA Enquiry - {enquiry.name}"

        message = f"""
New customer enquiry received.

Name: {enquiry.name}
Company: {enquiry.company}
Phone: {enquiry.phone}
Email: {enquiry.email}
State: {enquiry.state}
City: {enquiry.city}
Product: {enquiry.product}
Quantity: {enquiry.quantity}

Details:
{enquiry.details}
"""

        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.ENQUIRY_RECEIVER_EMAIL],
            fail_silently=False,
        )

        messages.success(request, "Thank you! Your enquiry has been submitted.")
        return redirect("contact")

    context = common_context()
    context["form"] = form
    return render(request, "business/contact.html", context)

def about(request):
    return render(request, "business/about.html", common_context())
