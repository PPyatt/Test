#Entire file added for image password use.

import hashlib
from cryptography.fernet import Fernet
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth import get_user_model
from .forms import ImageLoginForm
from .forms import RegistrationForm
from .models import HashedImage  # Adjust import paths as needed

# retreives the Django user model for use.
User = get_user_model()

def register_view(request):
    error=""
    if request.method =='POST':
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            username = form.cleaned_data['username']
            uploaded_image = form.cleaned_data['image']
            #contents = uploaded_image.read()
            #image_hash = hashlib.sha256(contents).hexdigest()

            if User.objects.filter(username=username).exists():
                error = "Username already taken."
            else:
                user = User.objects.create_user(username=username)
                hashed_image = HashedImage(user=user, image=uploaded_image)
                hashed_image.save()
                login(request, user)
                return redirect('login')
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form':form, 'error':error})

def image_login_view(request):
    error = ""
    if request.method == 'POST':
        form = ImageLoginForm(request.POST, request.FILES)
        if form.is_valid():
            username = form.cleaned_data['username']
            uploaded_image = form.cleaned_data['image']
            contents = uploaded_image.read()
            #f = Fernet(FERNET_KEY)
            image_hash = hashlib.sha256(contents).hexdigest()

            # Try to retrieve user by hash value
            try:
                user = User.objects.get(username=username)  # Assuming HashedImage has OneToOne to User
            except User.DoesNotExist:
                return render(request,'login.html',{'form': form, 'error': error})
            try:    
                #hashed_image = HashedImage.objects.get(image_hash=image_hash)
                hashed_image = HashedImage.objects.get(user=user)
            except HashedImage.DoesNotExist:
                error = "No image password is set for this user."
                return render(request, 'login.html', {'form': form, 'error':error})    
            if hashed_image.image_hash == image_hash:
                login(request, user)
                return redirect('home')  # Or your desired landing page
            else:
                error = "Invalid image password."
            
    else:
        form = ImageLoginForm()
    return render(request, 'login.html', {'form': form, 'error': error})


def home(request):
    return render(request, 'home.html') #{'form': form, 'error': error})