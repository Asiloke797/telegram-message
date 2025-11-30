from django.shortcuts import render ,redirect
from .forms import UserForm
from .utils import send_telegram

def register(request):
    form = UserForm(request.POST)
    if form.is_valid():
        user = form.save(validated_data=form.cleaned_data)

        send_telegram(
            "New user\n"
            f"{user.username}\n"
            f"{user.email}\n"
            f"{user.first_name}\n"
            f"{user.last_name}\n"
        )
        return redirect('login')

    else:
        form = UserForm()
        return render(request,'register.html',{'form':form})