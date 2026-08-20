import re
import secrets

from django import forms

from accounts.models import Branch

from .models import Product


def generate_product_id(name, category):
    """Builds a short, readable, unique primary key for a new product
    from its category + name, e.g. 'chicken-boneless-thigh-4f2a' —
    since Product.id is a plain CharField, not an auto-increment field."""
    prefix = (category or "item")[:3].lower()
    slug_source = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    slug = (slug_source[:22] or "product")
    candidate = f"{prefix}-{slug}"
    while Product.objects.filter(id=candidate).exists():
        candidate = f"{prefix}-{slug}-{secrets.token_hex(2)}"
    return candidate


class ProductForm(forms.ModelForm):
    """Shared add/edit form for both roles. `branch` is only ever shown
    to a Super Admin — a Branch Manager's products are pinned to their
    own branch in the view, never exposed as a choice."""

    branch = forms.ModelChoiceField(
        queryset=Branch.objects.filter(is_active=True),
        required=False,
        empty_label="All Branches (every outlet carries this)",
        widget=forms.Select(attrs={"class": "db-input"}),
        help_text="Leave as “All Branches” to publish this product everywhere at once.",
    )

    class Meta:
        model = Product
        fields = [
            "name",
            "category",
            "description",
            "meta",
            "photo",
            "price",
            "was_price",
            "is_active",
            "branch",
        ]
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "db-input", "placeholder": "e.g. Boneless Chicken Breast"}
            ),
            "category": forms.Select(attrs={"class": "db-input"}),
            "description": forms.Textarea(
                attrs={
                    "class": "db-input db-textarea",
                    "rows": 4,
                    "placeholder": "Cut, freshness, sourcing, how it's best cooked…",
                }
            ),
            "meta": forms.TextInput(
                attrs={"class": "db-input", "placeholder": "e.g. Skinless · 450g"}
            ),
            "photo": forms.ClearableFileInput(attrs={"class": "db-file", "accept": "image/*"}),
            "price": forms.NumberInput(
                attrs={"class": "db-input", "step": "0.01", "min": "0", "placeholder": "0.00"}
            ),
            "was_price": forms.NumberInput(
                attrs={
                    "class": "db-input",
                    "step": "0.01",
                    "min": "0",
                    "placeholder": "Optional — shown struck through",
                }
            ),
        }
        labels = {
            "meta": "Short tagline",
            "was_price": "Original price (optional)",
            "is_active": "Visible for sale",
        }

    def __init__(self, *args, restrict_branch=None, **kwargs):
        """`restrict_branch`: pass a Branch instance for a Branch
        Manager so the branch field is removed entirely from the form
        (it's fixed server-side), or leave None for a Super Admin, who
        gets the free-choice dropdown above."""
        super().__init__(*args, **kwargs)
        if restrict_branch is not None:
            del self.fields["branch"]
        self.fields["price"].widget.attrs.setdefault("required", "required")

    def clean(self):
        cleaned = super().clean()
        price = cleaned.get("price")
        was_price = cleaned.get("was_price")
        if price is not None and was_price is not None and was_price <= price:
            self.add_error(
                "was_price",
                "The original price should be higher than the current price, "
                "otherwise there's nothing to show as a discount.",
            )
        return cleaned
