from django.shortcuts import render, redirect

from account.forms import CustomerRegistrationForm


# Create your views here.

def create_registration(request):
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST or None)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = CustomerRegistrationForm()
    return render(request, 'registration/registration_form.html', {'form': form})
