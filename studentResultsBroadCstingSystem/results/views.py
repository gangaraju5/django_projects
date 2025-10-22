from django.shortcuts import render, redirect
# Simulated "Database"
USERS = {
    "teacher1": {"password": "teach123", "role": "teacher"},
    "student1": {"password": "stud123", "role": "student"},
    "student2": {"password": "stud234", "role": "student"},
}

RESULTS = {
    "student1": [
        {"subject": "Math", "marks": 85},
        {"subject": "Science", "marks": 90}
    ],
    "student2": [
        {"subject": "Math", "marks": 78},
        {"subject": "English", "marks": 88}
    ]
}



# ----------- Simulated Database -----------
USERS = {
    "teacher1": {"password": "teach123", "role": "teacher"},
    "student1": {"password": "stud123", "role": "student"},
    "student2": {"password": "stud234", "role": "student"},
}

RESULTS = {
    "student1": [
        {"subject": "Math", "marks": 85},
        {"subject": "Science", "marks": 90}
    ],
    "student2": [
        {"subject": "Math", "marks": 78},
        {"subject": "English", "marks": 88}
    ]
}

# ----------- Session-based Authentication -----------

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = USERS.get(username)
        if user and user["password"] == password:
            request.session['username'] = username
            request.session['role'] = user["role"]
            if user["role"] == "teacher":
                return redirect('teacher_dashboard')
            else:
                return redirect('student_dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


def logout_view(request):
    request.session.flush()
    return redirect('login')


# ----------- Student Dashboard -----------

def student_dashboard(request):
    username = request.session.get('username')
    role = request.session.get('role')

    if not username or role != 'student':
        return redirect('login')

    results = RESULTS.get(username, [])
    return render(request, 'student_dashboard.html', {'username': username, 'results': results})


# ----------- Teacher Dashboard -----------

def teacher_dashboard(request):
    username = request.session.get('username')
    role = request.session.get('role')

    if not username or role != 'teacher':
        return redirect('login')

    return render(request, 'teacher_dashboard.html', {'results': RESULTS})


# ----------- Add Result (for Teachers) -----------

def add_result(request):
    username = request.session.get('username')
    role = request.session.get('role')

    if not username or role != 'teacher':
        return redirect('login')

    if request.method == 'POST':
        student = request.POST['student']
        subject = request.POST['subject']
        marks = request.POST['marks']

        if student not in RESULTS:
            RESULTS[student] = []
        RESULTS[student].append({'subject': subject, 'marks': int(marks)})

        return redirect('teacher_dashboard')

    students = [u for u, v in USERS.items() if v["role"] == "student"]
    return render(request, 'add_result.html', {'students': students})

