"""
URL configuration for healthchainsecure project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include

from myapp import views

urlpatterns = [
    path('index_get/',views.index_get),
    path('login_get/',views.login_get),
    path('add_doctor_get/',views.add_doctor_get),
    path('add_shedule_get/<id>',views.add_shedule_get),
    path('adminhome_get/',views.adminhome_get),
    path('edit_doctor_get/<id>',views.edit_doctor_get),
    path('edit_shdule_get/',views.edit_shedule_get),
    path('view_booking_get/<id>',views.view_booking_get),
    path('view_doctor_get/',views.view_doctor_get),
    path('view_doctorfeedback_get/',views.view_doctorfeedback_get),
    path('send_replay_get/<id>',views.send_replay_get),
    path('send_reply_post/',views.send_reply_post),
path('view_shedule_get/<id>', views.view_shedule_get),
path('view_complaint_get/',views.view_complaint_get),
path('view_users_get/',views.view_users_get),
path('doctorhome_get/',views.doctorhome_get),
path('add_report_get/',views.add_report_get),
path('doctorviewbooking_get/<id>',views.doctorviewbooking_get),
path('view_feedback_get/',views.view_feedback_get),
path('view_profile_get/',views.view_profile_get),
path('view_report_get/',views.view_report_get),
path('Doctor_View_shedule_get/',views.Doctor_View_shedule_get),
path('view_prescription_get/',views.view_prescription_get),

path('login_post/',views.login_post),

path('add_doctor_post/',views.add_doctor_post),
    path('add_shedule_post/<id>',views.add_shedule_post),
    path('delete_doctor_get/<id>',views.delete_doctor_get),
    path('edit_doctor_post/<id>',views.edit_doctor_post),
    path('delete_view_shedule_get/<id>',views.delete_view_shedule_get),

    path('add_prescription_get/<id>', views.add_prescription_get),
    path('save_prescription/', views.save_prescription),
    path('doctor_view_prescriptions/<id>', views.view_prescriptions),
    path('download_prescription/<id>', views.download_prescription),
    ######################################################################



    path('register_patient/', views.register_patient),
    path('userslogin/', views.userslogin),
    path('patient_view_doctors/', views.patient_view_doctors),
    path('patient_view_schedule/', views.patient_view_schedule),
    path('book_schedule/', views.book_schedule),
    path('patient_view_booking_status/', views.patient_view_booking_status),
    path('patient_send_feedback/', views.patient_send_feedback),
    path('patient_view_report/', views.patient_view_report),
    path('download_prescription_pdf/', views.download_prescription_pdf),
    path('user_complaint_view/', views.user_complaint_view),
    path('user_Complaint/', views.user_Complaint),
    path('update_payment_status/', views.update_payment_status),
]
