from django.shortcuts import render, redirect, get_object_or_404
from .models import Asset
from .forms import AssetForm
from django.contrib.auth.decorators import login_required, user_passes_test

# ✅ Check if the user belongs to the "IT Staff" group
def is_it_staff(user):
    return user.groups.filter(name='IT Staff').exists()

# ✅ View: List all assets (any logged-in user can see)
@login_required
def asset_list(request):
    assets = Asset.objects.all()
    return render(request, 'assets/asset_list.html', {'assets': assets})


# ✅ View: Add asset (only IT Staff can access)
@user_passes_test(is_it_staff, login_url='login')  # Redirect to login if not authorized
def add_asset(request):
    if request.method == 'POST':
        form = AssetForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('asset_list')
    else:
        form = AssetForm()
    return render(request, 'assets/add_asset.html', {'form': form})


# ✅ View: Update asset (only IT Staff can access)
@user_passes_test(is_it_staff, login_url='login')
def update_asset(request, pk):
    asset = get_object_or_404(Asset, pk=pk)
    if request.method == 'POST':
        form = AssetForm(request.POST, instance=asset)
        if form.is_valid():  # ✅ fixed typo: was `is_vaild()`
            form.save()
            return redirect('asset_list')
    else:
        form = AssetForm(instance=asset)
    
    return render(request, 'assets/update_asset.html', {'form': form})  # ✅ fixed 'from' → 'form', added .html
