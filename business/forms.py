from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ["name", "company", "phone", "email", "state", "city", "product", "quantity", "details"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your full name"}),
            "company": forms.TextInput(attrs={"placeholder": "Business / company name"}),
            "phone": forms.TextInput(attrs={"placeholder": "+91 phone number"}),
            "email": forms.EmailInput(attrs={"placeholder": "name@company.com"}),
            "state": forms.Select(choices=[("", "Select state"), ("Gujarat", "Gujarat"), ("Rajasthan", "Rajasthan"), ("Uttar Pradesh", "Uttar Pradesh"), ("Other", "Other")]),
            "city": forms.TextInput(attrs={"placeholder": "Delivery city"}),
            "product": forms.TextInput(attrs={"placeholder": "Wood type / product"}),
            "quantity": forms.TextInput(attrs={"placeholder": "Approx. quantity and unit"}),
            "details": forms.Textarea(attrs={"rows": 4, "placeholder": "Dimensions, grade, delivery timeline or other specifications"}),
        }

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        digits = "".join(ch for ch in phone if ch.isdigit())
        if len(digits) < 8 or len(digits) > 15:
            raise forms.ValidationError("Enter a valid phone number (8–15 digits).")
        return phone
