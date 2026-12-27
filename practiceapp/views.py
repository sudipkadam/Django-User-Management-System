
from django.shortcuts import render, redirect
from .models import UserInfo


def GetAddUserPage(request):
    return render(request, 'createuser.html')


def Createuser(request):
    if request.method == "POST":
        username = request.POST.get('uname')
        password = request.POST.get('passwd')
        mobileno = request.POST.get('mobileno')

        UserInfo.objects.create(
            username=username,
            password=password,
            mobileno=mobileno
        )

        return redirect('getshwalluser')

    return redirect('getadduserpage')


def GetShowallUser(request):
    userdb = UserInfo.objects.all()
    return render(request, 'showalluser.html', {'userdb': userdb})


def Searchuser(request):
    username = request.GET.get('uname', '').strip()

    userdb = UserInfo.objects.filter(username__icontains=username)

    return render(request, 'showalluser.html', {
        'userdb': userdb,
        'search': username
    })


def GetUpdateUserPage(request):
    return render(request, 'updateuser.html')


def showuserforupdatepage(request):
    username = request.GET.get('uname')

    userdb = UserInfo.objects.filter(username=username).first()

    return render(request, 'updateuser.html', {
        'userdb': userdb,
        'msg': 'User not found' if userdb is None else ''
    })


def UpdateUser(request):
    if request.method == "POST":
        username = request.POST.get('uname')

        UserInfo.objects.filter(username=username).update(
            password=request.POST.get('passwd'),
            mobileno=request.POST.get('mobileno')
        )

    return redirect('getshwalluser')

def DeleteUser(request, username):
    if request.method == "POST":
        UserInfo.objects.filter(username=username).delete()

    return redirect('getshwalluser')
