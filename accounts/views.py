from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from .forms import (
    PatientRegistrationForm,
    DentistRegistrationForm,
    UserLoginForm
)

from .models import UserProfile


def register(request, role):

    if role not in ['patient', 'dentist']:
        return redirect('home')

    if request.user.is_authenticated:
        return redirect('user_dashboard')

    FormClass = (
        PatientRegistrationForm
        if role == 'patient'
        else DentistRegistrationForm
    )

    if request.method == 'POST':

        form = FormClass(request.POST)

        if form.is_valid():

            user = form.save(commit=False)

            user.email = form.cleaned_data['email']
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']

            user.set_password(
                form.cleaned_data['password']
            )

            user.save()

            UserProfile.objects.create(
            user=user,
            role=role,
            phone=form.cleaned_data['phone'],
            is_verified=(role == 'patient')
            )

            messages.success(
                request,
                "Your account has been created successfully."
            )

            return redirect('login')

    else:
        form = FormClass()

    return render(request, 'accounts/register.html', {
        'form': form,
        'role': role
    })


def user_login(request):

    if request.user.is_authenticated:
        return redirect('user_dashboard')

    if request.method == 'POST':

        form = UserLoginForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            if user.is_superuser or user.is_staff:
                messages.error(
                    request,
                    "Please use the administration login."
                )
                return redirect('login')

            if not UserProfile.objects.filter(
                user=user
            ).exists():

                messages.error(
                    request,
                    "Your account profile is not configured."
                )
                return redirect('login')

            login(request, user)

            return redirect('user_dashboard')

    else:
        form = UserLoginForm()

    return render(request, 'accounts/login.html', {
        'form': form
    })


@login_required
def user_dashboard(request):

    try:
        profile = request.user.profile
    except UserProfile.DoesNotExist:
        logout(request)
        messages.error(request, "Account profile not found.")
        return redirect('login')

    if profile.role == 'patient':
        return render(
            request,
            'accounts/patient_dashboard.html',
            {'profile': profile}
        )

    elif profile.role == 'dentist':

        if not profile.is_verified:
            return render(
                request,
                'accounts/dentist_pending.html',
                {'profile': profile}
            )

    return render(
        request,
        'accounts/dentist_dashboard.html',
        {'profile': profile}
    )

    logout(request)
    return redirect('login')


@login_required
def user_logout(request):

    if request.method == 'POST':
        logout(request)

    return redirect('home')