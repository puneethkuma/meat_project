"""Product catalogue management for Branch Managers and Super Admin.

- Super Admin can add a product for every branch at once (leave branch
  blank) or target one specific branch, and can see/manage the whole
  catalogue across all outlets.
- Branch Manager can only ever see and manage products pinned to their
  own branch — the branch field is never exposed to them, it's set
  from `request.user.branch` server-side on every write.
"""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from accounts.models import Branch

from .forms import ProductForm, generate_product_id
from .models import Product


def _manageable_products(user):
    """Base queryset each role is allowed to touch."""
    qs = Product.objects.select_related("branch", "created_by")
    if user.is_branch_manager:
        return qs.filter(branch=user.branch)
    return qs  # Super Admin sees everything


def _guard_instance(user, product):
    """A Branch Manager may only act on their own branch's products —
    never a global (all-branches) product or another branch's."""
    if user.is_branch_manager and product.branch_id != user.branch_id:
        return False
    return True


@login_required
def product_list(request):
    if not (request.user.is_branch_manager or request.user.is_super_admin):
        messages.error(request, "You don't have permission to access that page.")
        return redirect(reverse("dashboard"))

    products = _manageable_products(request.user)

    query = (request.GET.get("q") or "").strip()
    if query:
        products = products.filter(name__icontains=query)

    category = request.GET.get("category") or ""
    if category:
        products = products.filter(category=category)

    branch_filter = None
    if request.user.is_super_admin:
        branch_id = request.GET.get("branch") or ""
        if branch_id == "global":
            products = products.filter(branch__isnull=True)
        elif branch_id:
            products = products.filter(branch_id=branch_id)
        branch_filter = branch_id

    context = {
        "products": products,
        "query": query,
        "category": category,
        "categories": Product.Category.choices,
        "branch_filter": branch_filter,
        "branches": Branch.objects.filter(is_active=True) if request.user.is_super_admin else None,
        "total_count": products.count(),
        "active_count": products.filter(is_active=True).count(),
    }
    return render(request, "store/product_list.html", context)


@login_required
def product_create(request):
    if not (request.user.is_branch_manager or request.user.is_super_admin):
        messages.error(request, "You don't have permission to access that page.")
        return redirect(reverse("dashboard"))

    restrict_branch = request.user.branch if request.user.is_branch_manager else None

    if request.user.is_branch_manager and restrict_branch is None:
        messages.error(
            request,
            "No branch is assigned to your account yet. Ask a Super Admin to assign one first.",
        )
        return redirect(reverse("manager_dashboard"))

    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, restrict_branch=restrict_branch)
        if form.is_valid():
            product = form.save(commit=False)
            product.id = generate_product_id(product.name, product.category)
            if restrict_branch is not None:
                product.branch = restrict_branch
            product.created_by = request.user
            product.save()
            messages.success(request, f"“{product.name}” was added to the catalogue.")
            return redirect(reverse("store:product_list"))
    else:
        form = ProductForm(restrict_branch=restrict_branch)

    context = {
        "form": form,
        "mode": "create",
        "restrict_branch": restrict_branch,
    }
    return render(request, "store/product_form.html", context)


@login_required
def product_edit(request, product_id):
    if not (request.user.is_branch_manager or request.user.is_super_admin):
        messages.error(request, "You don't have permission to access that page.")
        return redirect(reverse("dashboard"))

    product = get_object_or_404(Product, id=product_id)
    if not _guard_instance(request.user, product):
        messages.error(request, "You can only manage products for your own branch.")
        return redirect(reverse("store:product_list"))

    restrict_branch = request.user.branch if request.user.is_branch_manager else None

    if request.method == "POST":
        form = ProductForm(
            request.POST, request.FILES, instance=product, restrict_branch=restrict_branch
        )
        if form.is_valid():
            saved = form.save(commit=False)
            if restrict_branch is not None:
                saved.branch = restrict_branch
            saved.save()
            messages.success(request, f"“{saved.name}” was updated.")
            return redirect(reverse("store:product_list"))
    else:
        form = ProductForm(instance=product, restrict_branch=restrict_branch)

    context = {
        "form": form,
        "mode": "edit",
        "product": product,
        "restrict_branch": restrict_branch,
    }
    return render(request, "store/product_form.html", context)


@login_required
@require_POST
def product_toggle_active(request, product_id):
    if not (request.user.is_branch_manager or request.user.is_super_admin):
        messages.error(request, "You don't have permission to do that.")
        return redirect(reverse("dashboard"))

    product = get_object_or_404(Product, id=product_id)
    if not _guard_instance(request.user, product):
        messages.error(request, "You can only manage products for your own branch.")
        return redirect(reverse("store:product_list"))

    product.is_active = not product.is_active
    product.save(update_fields=["is_active"])
    state = "listed for sale" if product.is_active else "hidden from sale"
    messages.success(request, f"“{product.name}” is now {state}.")
    return redirect(reverse("store:product_list"))


@login_required
@require_POST
def product_delete(request, product_id):
    if not (request.user.is_branch_manager or request.user.is_super_admin):
        messages.error(request, "You don't have permission to do that.")
        return redirect(reverse("dashboard"))

    product = get_object_or_404(Product, id=product_id)
    if not _guard_instance(request.user, product):
        messages.error(request, "You can only manage products for your own branch.")
        return redirect(reverse("store:product_list"))

    name = product.name
    product.delete()
    messages.success(request, f"“{name}” was removed from the catalogue.")
    return redirect(reverse("store:product_list"))
