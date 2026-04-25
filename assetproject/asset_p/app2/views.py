from django.shortcuts import render,redirect
from .models import Details
from .forms import AssetForm
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def homePage(request):
    return render(request,'home.html')

def homePage2(request):
    return render(request,'home2.html')

@login_required(login_url='login')
def assets(request):
    assets = Details.objects.all()
    return render(request, 'asset.html', {'assets': assets})

def getAssets(request):
    assets=Details.objects.all()
    return render(request, 'asset.html',{'assets':assets})

def getAssets2(request):
    assets=Details.objects.all()
    return render(request, 'asset2.html',{'assets':assets})

@login_required(login_url='login')
def addAsset(request):
    form=AssetForm()
    if request.method=='POST':
        form=AssetForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('assets')
    return render(request, 'assetform.html',{'form':form})

@login_required(login_url='login')
def editAsset(request, id):
    ass = Details.objects.get(id=id)

    if request.method == 'POST':
        form = AssetForm(request.POST, instance=ass)
        if form.is_valid():
            form.save()
            return redirect('assets')
    else:
        form = AssetForm(instance=ass)
    return render(request, 'assetform.html', {'form': form})


@login_required(login_url='login') 
def deleteAsset(request,id):
    ass=Details.objects.get(id=id)
    ass.delete()
    return redirect('assets')

def registerPage(request):
    form = UserCreationForm()
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    return render(request, 'register.html', {'form': form})

def loginPage(request):
    form = AuthenticationForm()
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return render(request,'home2.html')
    return render(request, 'login.html', {'assets':assets})

def logoutPage(request):
    logout(request)
    return render(request,'home.html') 