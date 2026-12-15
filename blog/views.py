from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render

from .forms import ReviewForm
from .models import Review

POSTS = {
    'river': {
        'title': 'До первого трамвая',
        'image': 'blog/river.svg',
        'caption': 'Набережная · 35 минут',
        'intro': 'На рассвете у воды слышно, как на другом берегу открывают кофейню.',
        'body': 'Начните у старого моста и спуститесь по каменным ступеням. Утром здесь тренируются гребцы. Сначала из тумана выплывает нос лодки, а потом вёсла разом касаются воды.\n\nУ причала поверните к площади. Как раз к первому трамваю в пекарне достают из печи хлеб с тмином.',
    },
    'park': {
        'title': 'Сосны за станцией',
        'image': 'blog/park.svg',
        'caption': 'Лесопарк · 50 минут',
        'intro': 'Короткая тропа от платформы до поляны, где всегда пахнет смолой.',
        'body': 'От станции идите вдоль ограды до калитки. Через пять минут гул поездов уступает место скрипу сосен. На развилке держитесь левее.\n\nВозьмите с собой термос. На поляне есть длинная скамейка, откуда удобно наблюдать за поползнями. Они умеют спускаться по стволу головой вниз.',
    },
    'roofs': {
        'title': 'Вечер над крышами',
        'image': 'blog/roofs.svg',
        'caption': 'Старый город · 25 минут',
        'intro': 'Поднимаемся по тихим переулкам к последним лучам солнца.',
        'body': 'За библиотекой начинается лестница. На каждой площадке видно новый кусочек города. Сначала двор с бельевыми верёвками, потом черепичные крыши и наконец реку.\n\nНа самом верху есть маленький сквер. Задержитесь здесь до сумерек и посмотрите, как по очереди зажигаются окна.',
    },
}


def home(request):
    return render(request, 'blog/home.html', {'posts': POSTS})


def about(request):
    return render(request, 'blog/about.html')


def post(request, slug):
    if slug not in POSTS:
        raise Http404('Запись не найдена')
    return render(request, 'blog/post.html', {'post': POSTS[slug]})


def reviews(request):
    form = ReviewForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Спасибо! Отзыв появится после проверки администратором.')
        return redirect('blog:reviews')
    return render(request, 'blog/reviews.html', {
        'form': form,
        'reviews': Review.objects.filter(is_verified=True),
    })
