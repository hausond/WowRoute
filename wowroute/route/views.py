from django.shortcuts import render # type: ignore

def index(request):
    guides = [
        {
            "title": "⚔️ Гайд по Паладину — Воздаяние",
            "desc": "Лучшие билды, ротация и советы по экипировке для Retribution Paladin в War Within.",
            "image": "route/img/paladin.jpg",
        },
        {
            "title": "💰 Как нафармить золото в War Within",
            "desc": "Топ-локации, маршруты и лайфхаки для стабильного фарма золота.",
            "image": "route/img/goldfarm.jpg",
        },
        {
            "title": "🗡️ PvP-гайд по Разбойнику",
            "desc": "Лучшие таланты, макросы и стратегия для Rogue на арене и в дуэлях.",
            "image": "route/img/rogue.jpg",
        },
    ]
    return render(request, "route/index.html", {"guides": guides})
