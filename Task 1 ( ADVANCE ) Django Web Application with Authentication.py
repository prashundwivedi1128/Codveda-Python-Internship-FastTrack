import os
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mini.settings")

from django.conf import settings

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY="super-secret-key-123",
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=["*"],

        INSTALLED_APPS=[
            "django.contrib.admin",
            "django.contrib.auth",
            "django.contrib.contenttypes",
            "django.contrib.sessions",
            "django.contrib.messages",
            "django.contrib.staticfiles",
        ],

        MIDDLEWARE=[
            "django.middleware.security.SecurityMiddleware",
            "django.contrib.sessions.middleware.SessionMiddleware",
            "django.middleware.common.CommonMiddleware",
            "django.middleware.csrf.CsrfViewMiddleware",
            "django.contrib.auth.middleware.AuthenticationMiddleware",
            "django.contrib.messages.middleware.MessageMiddleware",
        ],

        TEMPLATES=[
            {
                "BACKEND": "django.template.backends.django.DjangoTemplates",
                "DIRS": [],
                "APP_DIRS": False,
                "OPTIONS": {
                    "context_processors": [
                        "django.template.context_processors.request",
                        "django.contrib.auth.context_processors.auth",
                        "django.contrib.messages.context_processors.messages",
                    ],
                },
            }
        ],

        DATABASES={
            "default": {
                "ENGINE": "django.db.backends.sqlite3",
                "NAME": BASE_DIR / "db.sqlite3",
            }
        },

        STATIC_URL="/static/",

        LOGIN_REDIRECT_URL="/dashboard/",
        LOGOUT_REDIRECT_URL="/login/",
        LOGIN_URL="/login/",

        EMAIL_BACKEND="django.core.mail.backends.console.EmailBackend",
    )

import django
django.setup()

from django.urls import path
from django.http import HttpResponse
from django.shortcuts import redirect
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.template import Template, Context


# ==========================
# Simple Template Renderer
# ==========================

def render_template(request, template_string, context=None):
    context = context or {}
    context.update({
        "user": request.user,
        "form": context.get("form"),
    })
    template = Template(template_string)
    return HttpResponse(template.render(Context(context)))


# ==========================
# Templates
# ==========================

BASE_HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Mini Auth App</title>
<style>
body { font-family: Arial; max-width:600px; margin:40px auto; }
a { text-decoration:none; }
</style>
</head>
<body>
<h2>Mini Django Auth App</h2>
<hr>
{content}
<hr>
{% if user.is_authenticated %}
Logged in as <b>{{ user.username }}</b> |
<a href="/logout/">Logout</a>
{% endif %}
</body>
</html>
"""

REGISTER_HTML = """
<h3>Register</h3>
<form method="post">
{% csrf_token %}
{{ form.as_p }}
<button type="submit">Sign Up</button>
</form>
<a href="/login/">Login</a>
"""

LOGIN_HTML = """
<h3>Login</h3>
<form method="post">
{% csrf_token %}
{{ form.as_p }}
<button type="submit">Login</button>
</form>
<a href="/register/">Register</a><br>
<a href="/password_reset/">Forgot Password?</a>
"""

DASHBOARD_HTML = """
<h3>Dashboard</h3>
<p>Welcome {{ user.username }} 🎉</p>
"""

HOME_HTML = """
<h3>Home</h3>
{% if user.is_authenticated %}
<a href="/dashboard/">Go to Dashboard</a>
{% else %}
<a href="/login/">Login</a> |
<a href="/register/">Register</a>
{% endif %}
"""


# ==========================
# Views
# ==========================

def home(request):
    return render_template(request, BASE_HTML.replace("{content}", HOME_HTML))

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("/dashboard/")
    else:
        form = UserCreationForm()

    content = REGISTER_HTML
    return render_template(
        request,
        BASE_HTML.replace("{content}", content),
        {"form": form}
    )

@login_required
def dashboard_view(request):
    return render_template(request, BASE_HTML.replace("{content}", DASHBOARD_HTML))


# ==========================
# URL Patterns
# ==========================

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", home),
    path("register/", register_view),
    path("dashboard/", dashboard_view),

    path("login/", auth_views.LoginView.as_view(
        template_name=None,
        extra_context={"template_string": LOGIN_HTML}
    ), name="login"),

    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    path("password_reset/", auth_views.PasswordResetView.as_view(), name="password_reset"),
]


# ==========================
# Run Server
# ==========================

if __name__ == "__main__":
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)
