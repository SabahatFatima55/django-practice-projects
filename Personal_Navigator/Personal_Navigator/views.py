from django.http import HttpResponse


def index(request):
    return HttpResponse('''
        <h1>Personal Navigator</h1>

        <a href="https://www.youtube.com/">YouTube</a><br><br>
        <a href="https://www.google.com/">Google</a><br><br>
        <a href="https://www.github.com/">GitHub</a><br><br>
        <a href="https://www.linkedin.com/">LinkedIn</a><br><br>
        <a href="https://stackoverflow.com/">Stack Overflow</a>
    ''')