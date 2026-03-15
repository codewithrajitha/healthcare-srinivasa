import os
from datetime import datetime

from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import Group
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect
from django.contrib.auth.models import User

# Create your views here.
from reportlab.pdfgen import canvas

from healthchainsecure import settings
from myapp.models import *


def index_get(request):
    return render(request,'index.html')
def login_get(request):
    return render(request,'login.html')
def add_doctor_get(request):
    return render(request,'Admin/add_doctor.html')
def add_shedule_get(request,id):
    return render(request,'Admin/add_shedule.html',{"id":id})

def add_shedule_post(request,id):
    date=request.POST['date']
    fromtime=request.POST['fromtime']
    totime=request.POST['totime']
    i = Schedule()
    i.Date=date
    i.Fromtime=fromtime
    i.Totime=totime
    i.Doctor_id=id
    i.status='pending'
    i.save()
    return redirect('/myapp/view_doctor_get/#ab')

def adminhome_get(request):
    return render(request,'Admin/adminhome.html')

def edit_doctor_get(request,id):
    s=Doctor.objects.get(id=id)
    return render(request,'Admin/edit_doctor.html',{"data":s})

def edit_shedule_get(request):
    u=Schedule.objects.all()
    return render(request,'Admin/edit_shedule.html',{"data":u})

def view_booking_get(request,id):
    i = Booking.objects.filter(Schedule=id)
    return render(request,'admin/view_booking.html',{"data":i})

def view_doctorfeedback_get(request):
    j=Doctor_fedback.objects.all()
    return render(request,'Admin/view_doctorfeedback.html',{"data":j})

def view_doctor_get(request):
    sajjad=Doctor.objects.all()
    return render(request,'Admin/view_doctor.html',{'akshay':sajjad})

def view_shedule_get(request,id):
    k=Schedule.objects.filter(Doctor_id=id)
    return render(request,'Admin/view_shedule.html',{"data":k})

def view_complaint_get(request):
    l=Complaint.objects.all()
    return render(request,'Admin/view_complaint.html',{"data":l})

def view_users_get(request):
    sajjad=Patient.objects.all()
    return render(request,'Admin/view_users.html',{'akshay':sajjad})

def doctorhome_get(request):
    return render(request,'Doctor/doctorhome.html')

def add_report_get(request):
    return render(request,'Doctor/add_report.html')

def doctorviewbooking_get(request, id):
    schedule = Schedule.objects.get(id=id)
    bookings = Booking.objects.filter(Schedule=schedule)

    booking_list = []
    for b in bookings:
        has_prescription = Prescriptionn.objects.filter(BookingDoctor=b).exists()
        booking_list.append({
            'booking': b,
            'has_prescription': has_prescription
        })

    return render(request,"Doctor/view_booking.html",{"data": booking_list})


def view_feedback_get(request):
    n=Doctor_fedback.objects.all()
    return render(request,'Doctor/view_feedback.html',{"data":n})

def view_profile_get(request):
    d=Doctor.objects.get(LOGIN_id=request.user.id)
    return render(request,'Doctor/view_profile.html',{"i":d})

def view_report_get(request):
    o=Prescriptionn.objects.all()
    return render(request,'Doctor/view_report.html',{"data":o})

def Doctor_View_shedule_get(request):
    p=Schedule.objects.filter(Doctor__LOGIN_id=request.user.id)
    return render(request,'Doctor/view_shedule.html',{"data":p})

def View_users_get(request):
    q=Patient.objects.all()
    return request(request,'Admin/view_users.html',{"data":q})

def send_replay_get(request,id):
    request.session['id']=id
    return render(request,'Admin/send_replay.html')


def send_reply_post(request):
    rp = request.POST['reply']
    cid = request.session['id']
    c=Complaint.objects.get(id=cid)
    c.Reply=rp
    c.save()
    return redirect('/myapp/view_complaint_get/')


def view_prescription_get(request):
    r=Prescriptionn.objects.all()
    return render(request,'Doctor/view_prescription.html',{"data":r})

def delete_doctor_get(request,id):
    Doctor.objects.get(id=id).delete()
    return redirect('/myapp/view_doctor_get/')

def delete_view_shedule_get(request,id):
    Schedule.objects.get(id=id).delete()
    return redirect('/myapp/view_doctor_get/')

def edit_doctor_post(request,id):
    firstname=request.POST['fname']
    lastname=request.POST['Lname']
    gender=request.POST['gender']
    dateofbirth=request.POST['dob']
    emailaddress=request.POST['email']
    phonenumber=request.POST['phono']
    place=request.POST['place']
    department=request.POST['department']
    qualification=request.POST['qualification']
    experiance=request.POST['experiance']

    i = Doctor.objects.get(id=id)
    i.Firstname =firstname
    i.Lastname =lastname
    i.place =place
    i.Department =department
    i.Qualification =qualification
    i.Email =emailaddress
    i.Phoneno =phonenumber
    i.Gender =gender
    i.Dob =dateofbirth
    i.Exprience =experiance
    i.save()
    return redirect('/myapp/view_doctor_get/')

def login_post(request):
    mail=request.POST['username']
    pwd=request.POST['password']
    user=authenticate(request,username=mail,password=pwd)
    if user is not None:
        login(request,user)
        if user.groups.filter(name="Admin").exists():
            messages.success(request,'Welcome admin....!!!')
            return redirect('/myapp/adminhome_get/')
        elif user.groups.filter(name="Doctor").exists():
            messages.success(request,'Welcome Doctor....!!!')
            return redirect('/myapp/doctorhome_get/')
        else:
            messages.error(request,'wrong username and password....!!!')
            return redirect('/myapp/login_get/#ab')
    else:
        messages.error(request, 'wrong username and password....!!!')
        return redirect('/myapp/login_get/#ab')

def add_doctor_post(request):
    firstname=request.POST['fname']
    lastname=request.POST['Lname']
    gender=request.POST['gender']
    dateofbirth=request.POST['dob']
    emailaddress=request.POST['email']
    phonenumber=request.POST['phono']
    place=request.POST['place']
    department=request.POST['department']
    qualification=request.POST['qualification']
    experiance=request.POST['experiance']
    uploadphoto=request.FILES['photos']
    uploadidproof=request.FILES['idproof']
    password=request.POST['password']
    confirmpassword=request.POST['confirm']

    fs=FileSystemStorage()
    filename=fs.save(uploadphoto.name,uploadphoto)
    filenameid = fs.save(uploadidproof.name, uploadidproof)

    if User.objects.filter(username=emailaddress).exists():
        messages.error(request, 'Email id already existed....!!!')
        return redirect('/myapp/add_doctor_get/')

    user=User.objects.create(username=emailaddress,password=make_password(password))
    user.groups.add(Group.objects.get(name='Doctor'))

    i=Doctor()
    i.LOGIN_id=user.id
    i.Firstname=firstname
    i.Lastname=lastname
    i.place=place
    i.Department=department
    i.Qualification=qualification
    i.Exprience=experiance
    i.Email=emailaddress
    i.Phoneno=phonenumber
    i.Gender=gender
    i.Dob=dateofbirth
    i.idproof=filenameid
    i.photo = filename
    i.save()
    messages.success(request, 'successfully added....!!!')
    return redirect('/myapp/add_doctor_get/')



def add_prescription_get(request,id):
    request.session['id']=id
    return render(request,'DOCTOR/add_prescription.html')


def save_prescription(request):
    if request.method == "POST":
        booking_id = request.session['id']
        prescription = request.POST.get("prescription")
        report = request.POST.get("report")
        amount = request.POST.get("amount")

        # Get booking object to fetch patient & doctor details
        booking = Booking.objects.get(id=booking_id)
        booking.TotalAmount=amount
        booking.save()

        patient_name = f"{booking.Patient.Firstname} {booking.Patient.Lastname}"
        doctor_name = f"{booking.Schedule.Doctor.Firstname} {booking.Schedule.Doctor.Lastname}"

        # ❗ Convert everything exactly as required by blockchain
        safe_contract_transact(
            "addPrescription",
            int(booking_id),
            str(prescription),
            str(report),
            str(datetime.now().date()),
            str(patient_name),
            str(doctor_name)
        )

        Prescriptionn.objects.create(
            BookingDoctor_id=booking_id,
            Prescription=prescription,
            Report=report,
            Date=datetime.now().date()
        )

        messages.success(request, "Prescription saved in DB + Blockchain")
        return redirect("/myapp/doctorviewbooking_get/")

from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .blockchain import safe_contract_call, safe_contract_transact  # adjust path

def view_prescriptions(request, id):
    booking_id = int(id)

    # 1️⃣ Get all prescription IDs for this booking
    prescription_ids = safe_contract_call(
        "getPrescriptionByBooking",
        booking_id
    )

    prescriptions = []

    for pid in prescription_ids:
        p = safe_contract_call("getPrescription", pid)

        prescriptions.append({
            "prescription_id": p[0],
            "booking_id": p[1],
            "prescription": p[2],
            "report": p[3],
            "date": p[4],
            "doctor_name": p[5],
            "patient_name": p[6],
        })

    return render(
        request,
        'DOCTOR/view_prescription.html',
        {'data': prescriptions}
    )

from django.http import HttpResponse
from reportlab.pdfgen import canvas
from io import BytesIO
from .models import Prescriptionn

def download_prescription(request, id):
    prescription = Prescriptionn.objects.get(id=id)

    buffer = BytesIO()
    p = canvas.Canvas(buffer)

    p.drawString(100, 800, "Prescription Report")
    p.drawString(100, 770,
                 f"Doctor Name: {prescription.BookingDoctor.Schedule.Doctor.Firstname} {prescription.BookingDoctor.Schedule.Doctor.Lastname}")
    p.drawString(100, 740, f"Date: {prescription.Date}")
    p.drawString(100, 710, f"Prescription: {prescription.Prescription}")
    p.drawString(100, 680, f"Report: {prescription.Report}")

    p.showPage()
    p.save()

    buffer.seek(0)
    return HttpResponse(buffer, content_type='application/pdf')


#####################################################################################3





def register_patient(request):
    fname = request.POST['Firstname']
    lname = request.POST['Lastname']
    gender = request.POST['Gender']
    phoneno = request.POST['Phoneno']
    dob = request.POST['Dob']
    email = request.POST['Email']

    uname = request.POST['username']
    pswd = request.POST['password']

    photo_file = request.FILES.get('photo')
    fs_photo = FileSystemStorage()
    photo_path = fs_photo.save(photo_file.name, photo_file)

    if User.objects.filter(username=uname).exists():
        return JsonResponse({'success': False, 'message': 'Username is already existing....'})

    if Doctor.objects.filter(Email=email).exists():
        return JsonResponse({'success': False, 'message': 'Email is already existing....'})


    user = User.objects.create_user(username=uname, password=pswd)
    group = Group.objects.get(name='Patient')
    user.groups.add(group)
    user.save()

    patient = Patient()
    patient.LOGIN = user
    patient.Firstname = fname
    patient.Lastname = lname
    patient.Gender = gender
    patient.Phoneno = phoneno
    patient.Dob = dob
    patient.Email = email
    patient.photo = photo_path

    patient.save()

    return JsonResponse({'success': True, 'message': 'Patient registered successfully'})



def userslogin(request):
    username = request.POST['uname']
    password = request.POST['pswd']
    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)

        if user.groups.filter(name="Patient").exists():
           return JsonResponse({'success': True, 'message': 'Patient loggedin successfully','login_id':user.id})

        else:
           return JsonResponse({'success': False, 'message': "User profile not found."})
    else:
        return JsonResponse({'success': False, 'message': "Invalid username or password."})



def patient_view_doctors(request):
    doctors = Doctor.objects.all()
    doctor_list = []

    for doc in doctors:
        doctor_list.append({
            "id": doc.id,
            "Firstname": doc.Firstname,
            "Lastname": doc.Lastname,
            "place": doc.place,
            "Department": doc.Department,
            "Qualification": doc.Qualification,
            "Exprience": doc.Exprience,
            "Email": doc.Email,
            "Phoneno": doc.Phoneno,
            "Gender": doc.Gender,
            "Dob": doc.Dob.strftime("%Y-%m-%d"),
            "photo": doc.photo.url if doc.photo else "",
            "idproof": doc.idproof.url if doc.idproof else "",
        })

    return JsonResponse({"success": True, "doctors": doctor_list})

#
#
# def patient_view_schedule(request):
#     doctor_id = request.POST['did']
#     schedules = Schedule.objects.filter(Doctor_id=doctor_id)
#
#     schedule_list = []
#     for s in schedules:
#         schedule_list.append({
#             "id": s.id,
#             "Date": s.Date.strftime("%Y-%m-%d"),
#             "Fromtime": s.Fromtime.strftime("%H:%M"),
#             "Totime": s.Totime.strftime("%H:%M"),
#             "Status": s.Status,
#         })
#
#     return JsonResponse({"success": True,"schedules": schedule_list})




def patient_view_schedule(request):
    doctor_id = request.POST['did']
    pid = request.POST['pid']
    patient=Patient.objects.get(LOGIN=pid)
    schedules = Schedule.objects.filter(Doctor_id=doctor_id)

    schedule_list = []

    for s in schedules:

        is_booked = Booking.objects.filter(
            Schedule=s,
            Patient_id=patient

        ).exists()

        schedule_list.append({
            "id": s.id,
            "Date": s.Date.strftime("%Y-%m-%d"),
            "Fromtime": s.Fromtime.strftime("%H:%M"),
            "Totime": s.Totime.strftime("%H:%M"),
            "Status": s.Status,
            "booked": is_booked
        })

    return JsonResponse({
        "success": True,
        "schedules": schedule_list
    })






def book_schedule(request):
    sid = request.POST['sid']
    pid = request.POST['pid']
    print(pid,'=====================================jhbjhknm ')

    schedule = Schedule.objects.get(id=sid)
    patient = Patient.objects.get(LOGIN_id=pid)

    if Booking.objects.filter(Schedule=schedule, Patient=patient).exists():
        return JsonResponse({'success': False, 'message': 'Already Booked'})

    booking = Booking()
    booking.Schedule = schedule
    booking.Patient = patient
    booking.Status = "Booked"
    booking.BookingAmount = 200
    booking.Date = datetime.now().date()
    booking.save()

    return JsonResponse({'success': True})



#
# def patient_view_booking_status(request):
#     pid = request.POST['pid']
#
#     patient = Patient.objects.get(LOGIN=pid)
#     bookings = Booking.objects.filter(Patient=patient)
#
#     result = []
#     for b in bookings:
#         result.append({
#             'id': b.id,
#             'Doctor_id':b.Schedule.Doctor.id,
#             'Date': str(b.Date),
#             'Status': b.Status,
#             'ScheduleDate': str(b.Schedule.Date),
#             'Fromtime': str(b.Schedule.Fromtime),
#             'Totime': str(b.Schedule.Totime),
#             'Doctor': f"{b.Schedule.Doctor.Firstname} {b.Schedule.Doctor.Lastname}",
#             'Department': b.Schedule.Doctor.Department,
#         })
#
#     return JsonResponse({'success': True, 'bookings': result})


def patient_send_feedback(request):
    pid = request.POST['pid']
    did = request.POST['did']
    feedback = request.POST['feedback']
    rating = request.POST['rating']

    patient = Patient.objects.get(LOGIN=pid)
    doctor = Doctor.objects.get(id=did)

    fb = Doctor_fedback()
    fb.Patient = patient
    fb.Doctor = doctor
    fb.Feedbacks = feedback
    fb.Date = str(datetime.now().date())
    fb.Rating = rating
    fb.save()

    return JsonResponse({'success': True, 'message': 'Feedback submitted'})

#
# def patient_view_report(request):
#     booking_id = request.POST['booking_id']
#     pres = Prescriptionn.objects.filter(
#         BookingDoctor_id=booking_id
#     ).first()
#
#     return JsonResponse({
#         "success": True,
#         "prescription": pres.Prescription,
#         "report": pres.Report,
#         "date": pres.Date.strftime("%Y-%m-%d")
#     })








from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .blockchain import safe_contract_call  # adjust import path

@csrf_exempt
def patient_view_report(request):
    booking_id = int(request.POST['booking_id'])

    prescription_ids = safe_contract_call(
        "getPrescriptionByBooking",
        booking_id
    )

    if not prescription_ids:
        return JsonResponse({
            "success": False,
            "message": "No prescription found"
        })

    latest_id = prescription_ids[-1]

    prescription_data = safe_contract_call(
        "getPrescription",
        latest_id
    )

    return JsonResponse({
        "success": True,
        "prescription_id": prescription_data[0],
        "booking_id": prescription_data[1],
        "prescription": prescription_data[2],
        "report": prescription_data[3],
        "date": prescription_data[4],
        "doctor_name": prescription_data[5],
        "patient_name": prescription_data[6]
    })



#
# def download_prescription_pdf(request):
#     booking_id = request.POST.get('booking_id')
#
#     pres = Prescriptionn.objects.filter(
#         BookingDoctor_id=booking_id
#     ).order_by('-Date').first()
#
#     if not pres:
#         return JsonResponse({
#             "success": False,
#             "message": "No prescription found"
#         })
#
#     # 📂 Create media/prescriptions folder if not exists
#     pdf_dir = os.path.join(settings.MEDIA_ROOT, "prescriptions")
#     os.makedirs(pdf_dir, exist_ok=True)
#
#     pdf_name = f"prescription_{booking_id}.pdf"
#     pdf_path = os.path.join(pdf_dir, pdf_name)
#
#     # 🧾 Create PDF
#     c = canvas.Canvas(pdf_path)
#     c.setFont("Helvetica", 12)
#
#     c.drawString(100, 750, "Medical Prescription")
#     c.drawString(100, 720, f"Date: {pres.Date}")
#     c.drawString(100, 690, "------------------------------------")
#
#     c.drawString(100, 660, f"Prescription:")
#     c.drawString(120, 630, pres.Prescription)
#
#     c.drawString(100, 590, "Report:")
#     c.drawString(120, 560, pres.Report)
#
#     c.save()
#
#     return JsonResponse({
#         "success": True,
#         "pdf_url": settings.MEDIA_URL + "prescriptions/" + pdf_name
#     })
#

@csrf_exempt
def download_prescription_pdf(request):
    if request.method != "POST":
        return JsonResponse({"success": False, "message": "POST required"})

    booking_id = request.POST.get('booking_id')
    if not booking_id:
        return JsonResponse({"success": False, "message": "Booking ID required"})

    pres = Prescriptionn.objects.filter(
        BookingDoctor_id=booking_id
    ).order_by('-Date').first()

    if not pres:
        return JsonResponse({"success": False, "message": "No prescription found"})

    pdf_dir = os.path.join(settings.MEDIA_ROOT, "prescriptions")
    os.makedirs(pdf_dir, exist_ok=True)

    pdf_name = f"prescription_{booking_id}.pdf"
    pdf_path = os.path.join(pdf_dir, pdf_name)

    c = canvas.Canvas(pdf_path)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(180, 800, "Medical Prescription")

    c.setFont("Helvetica", 12)
    c.drawString(50, 760, f"Date: {pres.Date}")

    c.line(50, 745, 550, 745)

    y = 710
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Prescription:")
    y -= 20

    c.setFont("Helvetica", 12)
    for line in pres.Prescription.split('\n'):
        c.drawString(70, y, line)
        y -= 18

    y -= 10
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Doctor Report:")
    y -= 20

    c.setFont("Helvetica", 12)
    for line in pres.Report.split('\n'):
        c.drawString(70, y, line)
        y -= 18

    c.save()

    pdf_url = request.build_absolute_uri(
        settings.MEDIA_URL + "prescriptions/" + pdf_name
    )

    return JsonResponse({
        "success": True,
        "pdf_url": pdf_url
    })


def patient_view_booking_status(request):
    pid = request.POST['pid']
    patient = Patient.objects.get(LOGIN=pid)
    bookings = Booking.objects.filter(Patient=patient)

    result = []
    for b in bookings:
        has_report = Prescriptionn.objects.filter(
            BookingDoctor=b
        ).exists()

        result.append({
            'id': b.id,
            'Doctor_id': b.Schedule.Doctor.id,
            'Date': str(b.Date),
            'Status': b.Status,
            'Totalamount':b.TotalAmount,
            'BookingAmount':b.BookingAmount,
            'ScheduleDate': str(b.Schedule.Date),
            'Fromtime': str(b.Schedule.Fromtime),
            'Totime': str(b.Schedule.Totime),
            'Doctor': f"{b.Schedule.Doctor.Firstname} {b.Schedule.Doctor.Lastname}",
            'Department': b.Schedule.Doctor.Department,
            'has_report': has_report
        })

    return JsonResponse({'success': True, 'bookings': result})








from django.http import JsonResponse
from .models import Complaint, Patient
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def user_complaint_view(request):
    lid = request.POST.get('lid')

    patient = Patient.objects.get(LOGIN_id=lid)
    complaints = Complaint.objects.filter(Patient=patient).order_by('-Date')

    data = []
    for c in complaints:
        data.append({
            'id': c.id,
            'date': c.Date.strftime("%Y-%m-%d"),
            'Complaints': c.Complaints,
            'reply': c.Reply if c.Reply else ""
        })

    return JsonResponse({
        'status': 'ok',
        'data': data
    })


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Complaint, Patient
import json

@csrf_exempt
def user_Complaint(request):
    complaint_text = request.POST['complaint']
    lid = request.POST.get('lid')
    patient = Patient.objects.get(LOGIN_id=lid)

    Complaint.objects.create(
        Patient=patient,
        Complaints=complaint_text,
        Date=datetime.now(),
        Reply='pending'
    )

    return JsonResponse({"status": "ok"})



def update_payment_status(request):
    booking_id = request.POST['booking_id']
    # payment_id = request.POST.get('payment_id')

    booking = Booking.objects.get(id=booking_id)
    booking.Status = "Payment Completed"
    # booking.PaymentId = payment_id
    booking.save()

    return JsonResponse({"success": True})