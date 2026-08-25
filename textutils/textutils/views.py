from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return render(request, "index.html")


def analyze(request):
    djtext = request.POST.get("text", "")
    print(djtext)

    removepunc = request.POST.get("removepunc", "off")
    fullcaps = request.POST.get("fullcaps", "off")
    newlineremover = request.POST.get("newlineremover", "off")
    extraspaceremover = request.POST.get("extraspaceremover", "off")
    charcount = request.POST.get("charcount", "off")

    analyzed = djtext
    purposes = []
    char_count_value = None

    if removepunc == "on":
        punctuations = '''!()-[]{};:'"\\,<>./?@#$%^&*_~'''
        analyzed = "".join(char for char in analyzed if char not in punctuations)
        purposes.append("Removed Punctuations")

    if fullcaps == "on":
        analyzed = analyzed.upper()
        purposes.append("Uppercase")

    if newlineremover == "on":
        analyzed = analyzed.replace("\n", " ")
        for char in djtext:
            if char == "\n" or char == "\r":
                analyzed = analyzed.replace(char, "")
            else:
                print("No new line found")
        purposes.append("New Line Remover")

    if extraspaceremover == "on":
        analyzed = " ".join(analyzed.split())
        purposes.append("Extra Space Remover")

    if charcount == "on":
        char_count_value = len(djtext)
        purposes.append("Character Count")

    if not purposes:
        return HttpResponse("Error: Please select at least one option before clicking Analyze Text.")

    params = {
        "purpose": " + ".join(purposes),
        "analyzed_text": analyzed,
        "char_count": char_count_value,
    }
    return render(request, "analyze.html", params)