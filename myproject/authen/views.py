from django.shortcuts import render,redirect
# there is no model create so we use this line
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
# authenticate--is a fun responsible for verifying your credentials
# login--asking login and verify
# update_session_auth_hash--ued to once you login in anyapp agin no need of registration and login until click logout
from django.contrib.auth.decorators import login_required
# this aboveline is used for--without signup and login did not directly go to profile
from django.contrib import messages # MESSAGE MODULE--functionaliteis(mesages.debug(),messages.info(),messages.success,messages.warning(),messages.error())
# Create your views here.
def signup(request):
    if request.method=='POST':
        User.objects.create_user(

            first_name =request.POST['first_name'],
            last_name =request.POST['last_name'],
            email =request.POST['email'],
            username =request.POST['username'],
            password =request.POST['password'],
            


        )
        messages.success(request,'Registration successful')
        return redirect('signin')
    return render(request,'signup.html') 

def signin(request):
    if request.method=='POST':
        user =authenticate(request,
                           username =request.POST['username'],
                            password =request.POST['password'],
                           )
        if user:
            login(request,user)
            messages.success(request,'Login success')
            return redirect('profile')
        else:
            messages.warning(request,'Invalid username and password')
    return render(request,'signin.html')


@login_required(login_url='signin')
def profile(request):

    return render(request,'profile.html',{'user':request.user})

@login_required(login_url='signin')
def signout(request):
    logout(request)
    messages.success(request,'logout successfull')
    return redirect('signin')

@login_required(login_url='signin')
def update_profile(request):
    if request.method=='POST':
        user=request.user
        user.first_name =request.POST['first_name']
        user.last_name =request.POST['last_name']
        user.email =request.POST['email']
        user.username =request.POST['username']
        user.save()

        messages.success(request,'updated profile successfully')    
        return redirect('profile')
    else:
        messages.warning(request,'Failed to upload profile')

        
    return render(request,'update_profile.html',{'user':request.user})

@login_required(login_url='signin')
def update_password(request):
    if request.method=='POST':
        user=request.user
        old_password=request.POST['old_password']
        new_password=request.POST['new_password']
        confirm_password=request.POST['confirm_password']

        if not user.check_password(old_password):
            messages.error(request,'old password is invalid')
        elif new_password==confirm_password and new_password != old_password:
            user.set_password(new_password)  
        # set_password is responsible for encrypting the password
            user.save()
            update_session_auth_hash(request,user)  # update_session_auth_hash--keep the user as login until user click logout
            messages.success(request,'password updated successfully')
            return redirect('profile')
        else:
            messages.warning(request,'confirm password and new password not matching')

    else:
        messages.warning(request,'Failed to update password')

    return render(request,'update_password.html',{'user':request.user})



# Create your views here.
