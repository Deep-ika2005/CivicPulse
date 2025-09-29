# from flask import Flask, request, redirect, render_template, session, url_for
# import firebase_admin
# from firebase_admin import credentials, auth, firestore
# import re

# app = Flask(__name__)
# app.secret_key = '1234567890jan'

# # Firebase Initialization
# cred = credentials.Certificate("secretKey.json")
# firebase_admin.initialize_app(cred)
# db = firestore.client()

# # Email regex
# EMAIL_REGEX = r"[^@]+@[^@]+\.[^@]+"

# @app.route("/")
# def home():
#     return render_template("login.html")

# @app.route("/register", methods=["POST"])
# def register():
#     name = request.form.get("name")
#     email = request.form.get("email")
#     password = request.form.get("password")
#     confirm_password = request.form.get("confirm_password")
#     role = request.form.get("role")

#     # Authority-specific fields (optional in HTML for now)
#     department = request.form.get("department")
#     employee_id = request.form.get("employee_id")

#     # Validation
#     if not re.match(EMAIL_REGEX, email):
#         return "Invalid email format"
#     if password != confirm_password:
#         return "Passwords do not match"

#     try:
#         user_record = auth.create_user(email=email, password=password)
#         uid = user_record.uid

#         user_data = {
#             "name": name,
#             "email": email,
#             "role": role
#         }

#         if role == "Authority":
#             user_data["department"] = department or ""
#             user_data["employee_id"] = employee_id or ""

#         db.collection("users").document(uid).set(user_data)
#         return redirect("/login-success")
#     except Exception as e:
#         return f"Registration failed: {str(e)}"

# @app.route("/login", methods=["POST"])
# def login():
#     email = request.form.get("email")
#     password = request.form.get("password")
#     role = request.form.get("role")

#     try:
#         # Firebase Admin SDK can't verify password directly,
#         # Use a client SDK for password auth in production (e.g. Firebase JS SDK)

#         # Workaround: query Firestore to match email and role
#         users_ref = db.collection("users").where("email", "==", email).where("role", "==", role).stream()
#         user_doc = next(users_ref, None)

#         if user_doc:
#             # In production, verify password with client SDK
#             session["email"] = email
#             session["role"] = role

#             if role == "User":
#                 return redirect("/user-page")
#             elif role == "Authority":
#                 return redirect("/dashboard")
#         else:
#             return "Invalid login or role mismatch"

#     except Exception as e:
#         return f"Login failed: {str(e)}"

# @app.route("/login-success")
# def login_success():
#     return "Successfully registered. Please log in."

# @app.route("/user-page")
# def user_dashboard():
#     return render_template("/user-page")
#     # return "Welcome to the User Dashboard"

# @app.route("/dashboard")
# def authority_dashboard():
#     # Correcting the redirect to render dashboard.html
#     return render_template("/dashboard")

# @app.route('/view-complaint')
# def view_complaint():
#     complaint_id = request.args.get('id')  # Get the complaint ID from the URL parameter
#     if complaint_id:
#         complaint_ref = db.collection('complaints').document(complaint_id)
#         complaint = complaint_ref.get()

#         if complaint.exists:
#             complaint_data = complaint.to_dict()
#             return render_template('view-complaint.html', complaint=complaint_data)
#         else:
#             return "Complaint not found", 404
#     else:
#         return "No complaint ID provided", 400
# if __name__ == "__main__":
#     app.run(debug=True)

## OGOGGGGGGGGGGGGGGGGG
# from flask import Flask, request, redirect, render_template, session, url_for
# import firebase_admin
# from firebase_admin import credentials, auth, firestore
# import re

# app = Flask(__name__)
# app.secret_key = '1234567890jan'  # Secret key for session management

# # Firebase Initialization
# cred = credentials.Certificate("secretKey.json")
# firebase_admin.initialize_app(cred)
# db = firestore.client()

# # Email validation regex
# EMAIL_REGEX = r"[^@]+@[^@]+\.[^@]+"

# # Function to verify Firebase ID token
# def verify_token(id_token):
#     try:
#         decoded_token = auth.verify_id_token(id_token)
#         return decoded_token
#     except auth.InvalidIdTokenError:
#         return None

# # Home Route - Show Login Page
# @app.route("/")
# def home():
#     return render_template("login.html")

# # Registration Route
# @app.route("/register", methods=["POST"])
# def register():
#     name = request.form.get("name")
#     email = request.form.get("email")
#     password = request.form.get("password")
#     confirm_password = request.form.get("confirm_password")
#     role = request.form.get("role")

#     department = request.form.get("department")  # Only for Authority
#     employee_id = request.form.get("employee_id")

#     # Basic Validation
#     if not re.match(EMAIL_REGEX, email):
#         return "Invalid email format"
#     if password != confirm_password:
#         return "Passwords do not match"

#     try:
#         # Create user in Firebase Auth
#         user_record = auth.create_user(email=email, password=password)
#         uid = user_record.uid

#         # Save user details in Firestore
#         user_data = {
#             "name": name,
#             "email": email,
#             "role": role
#         }

#         if role == "Authority":
#             user_data["department"] = department or ""
#             user_data["employee_id"] = employee_id or ""

#         db.collection("users").document(uid).set(user_data)

#         return redirect("/login-success")
#     except Exception as e:
#         return f"Registration failed: {str(e)}"

# # Login Route
# @app.route("/login", methods=["POST"])
# def login():
#     email = request.form.get("email")
#     password = request.form.get("password")
#     role = request.form.get("role")
#     id_token = request.form.get("id_token")  # Get ID token from frontend request

#     # Verify Firebase ID token
#     user_data = verify_token(id_token)  # Verify ID token
#     if not user_data:
#         return "Unauthorized", 401  # Return an error if token is invalid

#     try:
#         # Query Firestore to verify user and role
#         users_ref = db.collection("users").where("email", "==", email).where("role", "==", role).stream()
#         user_doc = next(users_ref, None)

#         if user_doc:
#             # Login successful (password not verified here)
#             session["email"] = email
#             session["role"] = role

#             if role == "User":
#                 return redirect("/user-page")
#             elif role == "Authority":
#                 return redirect("/dashboard")
#             else:
#                 return "Unknown role", 400
#         else:
#             return "Invalid login credentials or role mismatch"
#     except Exception as e:
#         return f"Login failed: {str(e)}"

# # After Successful Registration
# @app.route("/login-success")
# def login_success():
#     return "Successfully registered. Please log in."

# # User Dashboard
# @app.route("/user-page")
# def user_dashboard():
#     return render_template("user-page.html")

# # Authority Dashboard
# @app.route("/dashboard")
# def authority_dashboard():
#     return render_template("dashboard.html")

# # View a specific complaint (Authority only)
# @app.route('/report')
# def report_issue():
#     # This is where you'd handle the logic for the report form
#     return render_template('report.html')

# # Main
# if __name__ == "__main__":
#     app.run(debug=True)


import datetime
from flask import Flask, request, redirect, render_template, session, url_for
import firebase_admin
from firebase_admin import credentials, auth, firestore
import re

app = Flask(__name__)
app.secret_key = '1234567890jan'  # Secret key for session management

# Firebase Initialization
cred = credentials.Certificate("secretKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# Email validation regex
EMAIL_REGEX = r"[^@]+@[^@]+\.[^@]+"

# Function to verify Firebase ID token
def verify_token(id_token):
    try:
        decoded_token = auth.verify_id_token(id_token)
        return decoded_token
    except auth.InvalidIdTokenError:
        return None

# Home Route - Show Index Page (Now opening index.html first)
@app.route("/", methods=["GET"])
def index():
    stats = {
        "issues_reported": 5,
        "issues_resolved": 3,
        "pending_issues": 2
    }
    now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return render_template("index.html",stats=stats,now=now)  # This will now render index.html first

# Registration Route
@app.route("/register", methods=["POST"])
def register():
    name = request.form.get("name")
    email = request.form.get("email")
    password = request.form.get("password")
    confirm_password = request.form.get("confirm_password")
    role = request.form.get("role")

    department = request.form.get("department")  # Only for Authority
    employee_id = request.form.get("employee_id")

    # Basic Validation
    if not re.match(EMAIL_REGEX, email):
        return "Invalid email format"
    if password != confirm_password:
        return "Passwords do not match"

    try:
        # Create user in Firebase Auth
        user_record = auth.create_user(email=email, password=password)
        uid = user_record.uid

        # Save user details in Firestore
        user_data = {
            "name": name,
            "email": email,
            "role": role
        }

        if role == "Authority":
            user_data["department"] = department or ""
            user_data["employee_id"] = employee_id or ""

        db.collection("users").document(uid).set(user_data)

        return redirect("/login-success")
    except Exception as e:
        return f"Registration failed: {str(e)}"
# Show Login Page
@app.route("/login-page", methods=["GET"])
def show_login_page():
    return render_template("login.html")

# Login Route
@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email")
    password = request.form.get("password")
    role = request.form.get("role")
    id_token = request.form.get("id_token")  # Get ID token from frontend request

    # Verify Firebase ID token
    user_data = verify_token(id_token)  # Verify ID token
    if not user_data:
        return "Unauthorized", 401  # Return an error if token is invalid

    try:
        # Query Firestore to verify user and role
        users_ref = db.collection("users").where("email", "==", email).where("role", "==", role).stream()
        user_doc = next(users_ref, None)

        if user_doc:
            # Login successful (password not verified here)
            session["email"] = email
            session["role"] = role

            if role == "User":
                return redirect("/user-page")
            elif role == "Authority":
                return redirect("/dashboard")
            else:
                return "Unknown role", 400
        else:
            return "Invalid login credentials or role mismatch"
    except Exception as e:
        return f"Login failed: {str(e)}"

# After Successful Registration
@app.route("/login-success")
def login_success():
    return "Successfully registered. Please log in."

# User Dashboard
@app.route("/user-page")
def user_dashboard():
    return render_template("user-page.html")

# Authority Dashboard
@app.route("/dashboard")
def authority_dashboard():
    return render_template("dashboard.html")

# View a specific complaint (Authority only)
@app.route('/report')
def report():
    # This is where you'd handle the logic for the report form
    return render_template('report.html')
@app.route('/track', methods=['GET', 'POST'])
def track():
    if request.method == 'POST':
        complaint_id = request.form.get('complaint_id')
        # Your logic to find and return complaint details
        # Example: complaint = find_complaint_by_id(complaint_id)
        # Then render your template with complaint
        return render_template('track.html', complaint=complaint)
    else:
        return render_template('track.html')

# Logout Route
@app.route("/logout", methods=["GET"])
def logout():
    session.clear()  # Clear all session data
    return redirect("/")  # Redirect back to login page

# Main
if __name__ == "__main__":
    app.run(debug=True)
