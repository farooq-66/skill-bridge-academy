from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Student, Course, Enrollment
from .serializers import (
    CourseSerializer,
    StudentSerializer,
    EnrollmentSerializer,
    EnrollmentDetailSerializer,
)


# =========================================================
# HTML VIEWS
# =========================================================

def home(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def courses(request):
    """
    Display all courses.
    Supports searching courses using ?search=
    """
    search = request.GET.get('search')

    if search:
        courses = Course.objects.filter(name__icontains=search)
    else:
        courses = Course.objects.all()

    return render(request, 'courses.html', {
        'courses': courses
    })


def contact(request):
    return render(request, 'contact.html')


# =========================================================
# STUDENT REGISTRATION / LOGIN
# =========================================================

def register(request):

    if request.method == "POST":

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')

        if Student.objects.filter(email=email).exists():

            messages.error(request, "Email already registered")

            return render(request, 'register.html')

        Student.objects.create(
            name=name,
            email=email,
            phone=phone,
            password=make_password(password)
        )

        messages.success(
            request,
            "Registration successful. Please login."
        )

        return redirect('login')

    return render(request, 'register.html')


def login(request):

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = Student.objects.filter(email=email).first()

        if user and check_password(password, user.password):

            request.session['student_id'] = user.id
            request.session['student_name'] = user.name

            return redirect('home')

        else:

            messages.error(
                request,
                "Invalid email or password"
            )

            return render(request, 'login.html')

    return render(request, 'login.html')


def logout(request):

    request.session.flush()

    return render(request, 'index.html')


# =========================================================
# COURSE ENROLLMENT
# =========================================================

def enroll(request, course_id):

    if 'student_id' not in request.session:
        return redirect('login')

    student = Student.objects.get(
        id=request.session['student_id']
    )

    course = get_object_or_404(
        Course,
        id=course_id
    )

    # Prevent duplicate enrollment
    if Enrollment.objects.filter(
        student=student,
        course=course
    ).exists():

        messages.warning(
            request,
            "You are already enrolled in this course."
        )

    else:

        Enrollment.objects.create(
            student=student,
            course=course
        )

        messages.success(
            request,
            "Course enrolled successfully!"
        )

    return redirect('dashboard')


# =========================================================
# DASHBOARD
# =========================================================

def dashboard(request):

    if 'student_id' not in request.session:
        return redirect('login')

    student = get_object_or_404(
        Student,
        id=request.session['student_id']
    )

    enrollments = Enrollment.objects.filter(
        student=student
    )

    context = {
        'student': student,
        'enrollments': enrollments,
        'total_courses': enrollments.count()
    }

    return render(
        request,
        'dashboard.html',
        context
    )


# =========================================================
# PROFILE
# =========================================================

def profile(request):

    if 'student_id' not in request.session:
        return redirect('login')

    student = get_object_or_404(
        Student,
        id=request.session['student_id']
    )

    return render(
        request,
        'profile.html',
        {
            'student': student
        }
    )


def edit_profile(request):

    if 'student_id' not in request.session:
        return redirect('login')

    student = get_object_or_404(
        Student,
        id=request.session['student_id']
    )

    if request.method == "POST":

        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')

        student.save()

        request.session['student_name'] = student.name

        messages.success(
            request,
            "Profile updated successfully!"
        )

        return redirect('profile')

    return render(
        request,
        'edit_profile.html',
        {
            'student': student
        }
    )


# =========================================================
# COURSE API
# =========================================================

@api_view(['GET', 'POST'])
def api_courses(request):

    if request.method == 'GET':

        courses = Course.objects.all()

        serializer = CourseSerializer(
            courses,
            many=True
        )

        return Response(serializer.data)

    elif request.method == 'POST':

        serializer = CourseSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET', 'PUT', 'DELETE'])
def api_course_detail(request, id):

    course = get_object_or_404(
        Course,
        id=id
    )

    if request.method == 'GET':

        serializer = CourseSerializer(course)

        return Response(serializer.data)

    elif request.method == 'PUT':

        serializer = CourseSerializer(
            course,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'DELETE':

        course.delete()

        return Response(
            {"message": "Course deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )


# =========================================================
# STUDENT API
# =========================================================

@api_view(['POST'])
def api_register(request):

    data = request.data.copy()

    data['password'] = make_password(
        data['password']
    )

    serializer = StudentSerializer(
        data=data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['POST'])
def api_login(request):

    email = request.data.get('email')
    password = request.data.get('password')

    try:

        student = Student.objects.get(
            email=email
        )

        if check_password(
            password,
            student.password
        ):

            return Response({
                "message": "Login Successful",
                "student_id": student.id,
                "student_name": student.name
            })

        return Response(
            {
                "message": "Invalid Password"
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    except Student.DoesNotExist:

        return Response(
            {
                "message": "Student Not Found"
            },
            status=status.HTTP_404_NOT_FOUND
        )


@api_view(['GET', 'PUT'])
def api_profile(request, id):

    student = get_object_or_404(
        Student,
        id=id
    )

    if request.method == 'GET':

        serializer = StudentSerializer(student)

        return Response(
            serializer.data
        )

    elif request.method == 'PUT':

        serializer = StudentSerializer(
            student,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =========================================================
# ENROLLMENT API
# =========================================================

@api_view(['POST'])
def api_enroll(request):

    student = request.data.get("student")
    course = request.data.get("course")

    if Enrollment.objects.filter(
        student_id=student,
        course_id=course
    ).exists():

        return Response(
            {
                "message":
                "You have already enrolled in this course."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer = EnrollmentSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(
            {
                "message": "Enrollment Successful"
            },
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['GET'])
def api_my_courses(request, student_id):

    enrollments = Enrollment.objects.filter(
        student_id=student_id
    )

    serializer = EnrollmentDetailSerializer(
        enrollments,
        many=True
    )

    return Response(
        serializer.data
    )


@api_view(['PUT'])
def api_update_progress(request, enrollment_id):

    progress = request.data.get("progress")

    if progress is None:

        return Response(
            {
                "message": "Progress is required"
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    try:

        progress = int(progress)

    except (ValueError, TypeError):

        return Response(
            {
                "message": "Progress must be a number"
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    if progress < 0 or progress > 100:

        return Response(
            {
                "message":
                "Progress must be between 0 and 100"
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    enrollment = get_object_or_404(
        Enrollment,
        id=enrollment_id
    )

    enrollment.progress = progress

    enrollment.save()

    return Response({
        "message": "Progress updated successfully",
        "progress": enrollment.progress
    })