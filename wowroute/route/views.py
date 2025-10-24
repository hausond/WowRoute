from django.shortcuts import render

def index(request):
    guides = [
        {"title": "Гайд по Паладину — Воздаяние", "desc": "Лучшие билды и ротация для Retribution Paladin.", "image": "guides/img/paladin.jpg"},
        {"title": "Как нафармить золото в War Within", "desc": "Секретные маршруты и советы для фарма золота.", "image": "guides/img/goldfarm.jpg"},
        {"title": "PvP-гайд по Роге", "desc": "Оптимальные таланты и советы для арены.", "image": "guides/img/rogue.jpg"},
    ]
    return render(request, "route/index.html", {"guides": guides})