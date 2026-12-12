
from django.http import HttpResponse
from django.shortcuts import render
from translate import Translator

# def home(request):
#     if request.method == "POST":
#         text = request.POST["translate"]
#         language = request.POST["language"]
#         translator= Translator(to_lang=language)
#         translation = translator.translate(text)
#         return HttpResponse(translation)
#     return render(request,"main/index.html")


def home(request):
    if request.method == "POST":
        text = request.POST.get("translate", "").strip()
        language = request.POST.get("language", "en").strip()

        # if not text:
        #     return HttpResponse("Please enter text to translate.", status=400)

        try:
            translator = Translator(to_lang=language)
            translation = translator.translate(text)
            return HttpResponse(translation)
        except Exception as exc:
            return HttpResponse(f"Translation failed: {exc}", status=502)

    return render(request, "main/index.html")


