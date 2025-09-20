from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import StudentRequest, VoteRecord, PollStatus, Candidate
from .forms import StudentRequestForm, VoteForm, FeedbackForm, CandidateForm
from .web3utils import poll_contract, feedback_contract, send_tx
from datetime import date
import random

# ---------- Home ----------
def home(request):
    return render(request, 'home.html')

# ---------- Login ----------
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # First try Django's built-in authentication (for superusers)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            # Check if it's a superuser
            if user.is_superuser:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('home')
            else:
                # For regular users, check if they exist in StudentRequest and are approved
                try:
                    student = StudentRequest.objects.get(email=username, is_approved=True, otp_verified=True)
                    login(request, user)
                    messages.success(request, f'Welcome back, {student.full_name}!')
                    return redirect('home')
                except StudentRequest.DoesNotExist:
                    messages.error(request, 'Account not found or not approved by admin!')
        else:
            messages.error(request, 'Invalid username or password!')
    
    return render(request, 'login.html')

# ---------- Logout ----------
def logout_view(request):
    logout(request)
    return redirect('login')

# ---------- Registration ----------
def register(request):
    if request.method == 'POST':
        form = StudentRequestForm(request.POST)
        if not form.is_valid():
            print(f"Registration failed - Form errors: {form.errors}")
            print(f"Form data: {form.data}")
            error_messages = []
            for field, errors in form.errors.items():
                for error in errors:
                    error_messages.append(f"{field}: {error}")
            messages.error(request, f'Please fix the following errors: {", ".join(error_messages)}')
            return render(request, 'register.html', {'form': form})
        if form.is_valid():
            # Hash the password before saving
            student = form.save(commit=False)
            student.password = make_password(form.cleaned_data['password'])
            student.save()
            
            # Generate and send OTP
            otp = random.randint(100000, 999999)
            student.otp = str(otp)
            student.save()
            
            # Send OTP via email
            try:
                subject = 'Your OTP for Voting App Registration'
                message = f'''
Hello {student.first_name} {student.last_name},

Your OTP for registration is: {otp}

Please enter this OTP to verify your email address.

This OTP is valid for 10 minutes.

Best regards,
Voting App Team
                '''
                from_email = settings.EMAIL_HOST_USER
                recipient_list = [student.email]
                
                # Check if email is configured
                if hasattr(settings, 'EMAIL_HOST_USER') and settings.EMAIL_HOST_USER:
                    send_mail(subject, message, from_email, recipient_list, fail_silently=False)
                    messages.success(request, f'Registration successful! OTP sent to {student.email}')
                else:
                    # Fallback: show OTP in console and message
                    print(f"OTP for {student.email}: {otp}")
                    messages.success(request, f'Registration successful! OTP: {otp} (Email not configured - check console)')
                    
            except Exception as e:
                # Fallback: show OTP in console and message
                print(f"Email sending failed: {e}")
                print(f"OTP for {student.email}: {otp}")
                messages.success(request, f'Registration successful! OTP: {otp} (Email failed - check console)')
            
            print(f"Registration successful! Redirecting to OTP verification for student: {student.email}")
            return redirect('verify_otp', student_id=student.id)
    else:
        form = StudentRequestForm()
    return render(request, 'register.html', {'form': form})

# ---------- OTP Verification ----------
def verify_otp(request, student_id):
    try:
        student = StudentRequest.objects.get(id=student_id)
    except StudentRequest.DoesNotExist:
        messages.error(request, 'Invalid student ID!')
        return redirect('register')
    
    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        if str(entered_otp) == str(student.otp):
            student.otp_verified = True
            student.save()
            messages.success(request, f'OTP verified successfully! Welcome {student.full_name}. Your account is pending admin approval.')
            return redirect('login')
        else:
            messages.error(request, 'Invalid OTP! Please try again.')
    
    return render(request, 'verify_otp.html', {'student': student})

# ---------- Superuser Approval ----------
def approve_requests(request):
    if not request.user.is_superuser:
        return redirect("login")
    
    requests = StudentRequest.objects.filter(is_approved=False, otp_verified=True)
    candidates = Candidate.objects.filter(is_active=True)
    
    if request.method == "POST":
        if 'approve_student' in request.POST:
            student_id = request.POST.get("student_id")
            student = StudentRequest.objects.get(id=student_id)
            student.is_approved = True
            student.save()
            # Create Django user with the stored password
            User.objects.create_user(username=student.email, email=student.email, password=student.password)
            messages.success(request, f'Student {student.full_name} approved successfully!')
        
        elif 'add_candidate' in request.POST:
            form = CandidateForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, 'Candidate added successfully!')
            else:
                messages.error(request, 'Please fill all fields correctly!')
    
    candidate_form = CandidateForm()
    return render(request, "evot/approve_requests.html", {
        "requests": requests, 
        "candidates": candidates,
        "candidate_form": candidate_form
    })

# ---------- Poll Voting ----------
def poll_view(request):
    if not request.user.is_authenticated:
        return redirect('login')
    
    today = date.today()
    poll_status = PollStatus.objects.first()
    candidates = Candidate.objects.filter(is_active=True)

    user_voted = VoteRecord.objects.filter(user=request.user).exists() if request.user.is_authenticated else False

    if request.method == "POST" and not user_voted and poll_status and today == poll_status.voting_date:
        try:
            index = int(request.POST.get("candidate_index"))
            # For now, we'll simulate the blockchain transaction
            tx_hash = f"0x{random.randint(100000, 999999):06x}"
            VoteRecord.objects.create(user=request.user, candidate_index=index, tx_hash=tx_hash)
            user_voted = True
            messages.success(request, 'Your vote has been recorded successfully!')
        except Exception as e:
            messages.error(request, f'Error recording vote: {str(e)}')

    return render(request, "evot/poll.html", {"candidates": candidates, "user_voted": user_voted, "poll_status": poll_status})

# ---------- Results ----------
def results_view(request):
    poll_status = PollStatus.objects.first()
    candidates = Candidate.objects.filter(is_active=True)
    
    # Calculate votes for each candidate
    votes = []
    for i, candidate in enumerate(candidates):
        vote_count = VoteRecord.objects.filter(candidate_index=i).count()
        votes.append(vote_count)
    
    # Calculate maximum votes for progress bars
    max_votes = max(votes) if votes else 0
    
    return render(request, "evot/results.html", {
        "poll_status": poll_status, 
        "candidates": candidates, 
        "votes": votes,
        "max_votes": max_votes
    })

# ---------- Anonymous Feedback ----------
def feedback_view(request):
    if request.method == "POST":
        form = FeedbackForm(request.POST)
        if form.is_valid():
            text = form.cleaned_data["feedback_text"]
            # For now, we'll simulate the blockchain transaction
            # In a real implementation, you would interact with the actual smart contract
            try:
                # Simulate blockchain transaction
                tx_hash = f"0x{random.randint(100000, 999999):06x}"
                messages.success(request, f'Feedback submitted successfully! Transaction: {tx_hash}')
                return redirect("feedback_thanks")
            except Exception as e:
                messages.error(request, f'Error submitting feedback: {str(e)}')
    else:
        form = FeedbackForm()
    return render(request, "evot/feedback.html", {"form": form})

# ---------- Feedback Thanks ----------
def feedback_thanks(request):
    return render(request, "feedback_thanks.html")
