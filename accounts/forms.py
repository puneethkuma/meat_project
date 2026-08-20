import re

from django import forms

from .models import User

PHONE_RE = re.compile(r"\D")


class CustomerRegisterForm(forms.Form):
    """New-customer sign-up: full name, phone number, email address and
    password. Rendered on its own page (accounts/register.html) — this
    is the only way a customer account gets created now that phone/OTP
    sign-in has been removed."""

    full_name = forms.CharField(
        label="Full Name",
        max_length=150,
        widget=forms.TextInput(attrs={"class": "field", "placeholder": "Full Name", "autofocus": True}),
    )
    phone = forms.CharField(
        label="Phone Number",
        max_length=10,
        widget=forms.TextInput(
            attrs={
                "class": "field",
                "placeholder": "10-digit mobile number",
                "inputmode": "numeric",
                "maxlength": "10",
            }
        ),
    )
    email = forms.EmailField(
        label="Email Address",
        widget=forms.EmailInput(attrs={"class": "field", "placeholder": "Email Address"}),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"class": "field", "placeholder": "Password"}),
    )
    confirm_password = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={"class": "field", "placeholder": "Confirm Password"}),
    )

    def clean_full_name(self):
        full_name = self.cleaned_data["full_name"].strip()
        if not full_name or len(full_name.split()) < 1:
            raise forms.ValidationError("Please enter your full name.")
        return full_name

    def clean_phone(self):
        phone = PHONE_RE.sub("", self.cleaned_data.get("phone", ""))
        if len(phone) != 10:
            raise forms.ValidationError("Enter a valid 10-digit mobile number.")
        if User.objects.filter(phone=phone).exists():
            raise forms.ValidationError("An account with this phone number already exists.")
        return phone

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email address already exists.")
        return email

    def clean_password(self):
        password = self.cleaned_data.get("password", "")
        if len(password) < 8:
            raise forms.ValidationError("Password must be at least 8 characters long.")
        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            self.add_error("confirm_password", "Passwords do not match.")
        return cleaned_data


class CustomerLoginForm(forms.Form):
    """Password-based sign-in for returning customers, matched on phone
    number rather than a username."""

    phone = forms.CharField(
        label="Phone Number",
        max_length=10,
        widget=forms.TextInput(
            attrs={
                "class": "field",
                "placeholder": "10-digit mobile number",
                "inputmode": "numeric",
                "maxlength": "10",
                "autofocus": True,
            }
        ),
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"class": "field", "placeholder": "Password"}),
    )

    def clean_phone(self):
        return PHONE_RE.sub("", self.cleaned_data.get("phone", ""))


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email", "phone"]
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "field"}),
            "last_name": forms.TextInput(attrs={"class": "field"}),
            "email": forms.EmailInput(attrs={"class": "field"}),
            "phone": forms.TextInput(attrs={"class": "field"}),
        }
