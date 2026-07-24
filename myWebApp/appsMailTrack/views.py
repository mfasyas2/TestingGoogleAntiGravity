from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def default(request):
    html_content = """
    <html>
    <head><title>MailTrack App</title></head>
    <body style="font-family: sans-serif; margin: 20px;">
        <nav style="background-color: #333; padding: 15px; margin-bottom: 20px; border-radius: 5px;">
            <a href="/appsNotes/" style="color: white; margin-right: 15px; text-decoration: none; font-weight: bold;">Notes App</a>
            <a href="/appsToDo/" style="color: white; margin-right: 15px; text-decoration: none; font-weight: bold;">ToDo App</a>
            <a href="/appsMailTrack/" style="color: white; text-decoration: none; font-weight: bold;">MailTrack App</a>
        </nav>
        <h1>Aplikasi MailTrack</h1>
        <p>Ini adalah halaman default untuk aplikasi MailTrack. Tampilan dan fungsionalitasnya bisa ditambahkan nanti.</p>
    </body>
    </html>
    """
    return HttpResponse(html_content)
