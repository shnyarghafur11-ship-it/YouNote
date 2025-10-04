from django.shortcuts import render
from .forms import Userform , CustomUserCreationForm ,Noteform
from .models import Note
from django.shortcuts import redirect
from django.contrib.auth import authenticate, login as login11, logout
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import HttpResponse



# Create your views here.
def home(request):
    
    return render(request,'base/home.html')


def login(request):
     page='login'
     if request.method == 'POST':
          username=request.POST.get('username')
          password=request.POST.get('password')

          user= authenticate(request,username=username,password=password)
          

          if user is not None:
               login11(request,user)
               messages.success(request,'you logged in Successfully!')
               return redirect('home')
               
          
          else:
               messages.error(request,'your password or username is wrong!!')
               return redirect('login')
          

     context={'page':page}
     return render(request,'base/login.html',context)
          
def logoutPage(request) :
    logout(request) # # ✅ clears the session for this request
    messages.success(request,'you logged out sucessflly!!')
    return redirect('home')



     


def register(request):
    page = 'signup'
    form = CustomUserCreationForm()

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login11(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Do it again!')

    context = {'form': form, 'page': page}
    return render(request, 'base/login.html', context)


@login_required
def notation(request):
    q=request.GET.get('q','')
    # videos=Note.objects.filter(title__icontains=q)
    # videos=Note.objects.all()
    form=Noteform()
    if q:
        videos = Note.objects.filter(user=request.user, title__icontains=q).order_by('-created_at')
    else:
        videos = Note.objects.filter(user=request.user).order_by('-created_at')
    
    if request.method == 'POST':
        form=Noteform(request.POST,request.FILES)
        if form.is_valid():
            note3=form.save(commit=False)
            note3.user=request.user
            form.save()
            messages.success(request,'created!!')
            return redirect('home') #to reload the page
        

    else:
        form=Noteform()

    context={'form':form,'videos':videos}
    return render(request,'base/home.html', context)


@login_required
def notePage(request):

    
    
    form=Noteform()
    user_vids=Note.objects.filter(user=request.user).order_by('-created_at')
    
    if request.method == 'POST':
        form=Noteform(request.POST,request.FILES)
        if form.is_valid():
            note3=form.save(commit=False)
            note3.user=request.user
            form.save()
            messages.success(request,'created!!')
            return redirect('home') #to reload the page
        

    else:
        form=Noteform()

    context={'user_vids':user_vids,'form':form}
    return render(request,'base/notePage.html', context)




def deletenote(request,pk):
    note = Note.objects.get(pk=pk)

    if request.method == 'POST':
        note.delete()
        return redirect('home')
    
    
    return render(request,'base/deletenote.html',{'objs':note})



def updatenote(request,pk):
    note=Note.objects.get(pk=pk)   #The second pk = (value from URL).
    form=Noteform(instance=note)

    
    
    if request.method == 'POST':

        form=Noteform(request.POST,request.FILES,instance=note)
        
        if form.is_valid():
           
            
            form.save()
            messages.success(request,'saved!')
            return redirect('home')
        
        else:
            messages.error(request,'could not be saved!')
            
            
    

    return render(request,'base/updatenote.html',{'form':form, 'note':note})



