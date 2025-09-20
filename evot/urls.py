from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register, name="register"),
    path("verify_otp/<int:student_id>/", views.verify_otp, name="verify_otp"),
    path("approve_requests/", views.approve_requests, name="approve_requests"),
    path("poll/", views.poll_view, name="poll"),
    path("results/", views.results_view, name="results"),
    path("feedback/", views.feedback_view, name="feedback"),
    path("feedback_thanks/", views.feedback_thanks, name="feedback_thanks"),
]
