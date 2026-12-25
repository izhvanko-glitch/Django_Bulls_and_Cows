import random
from django.shortcuts import render, redirect

def generate_secret():
    digits = list('123456789')
    first = random.choice(digits)
    rest_pool = [d for d in '0123456789' if d != first]
    rest = random.sample(rest_pool, 3)
    return first + ''.join(rest)

def count_bulls_cows(secret, guess):
    bulls = sum(s == g for s, g in zip(secret, guess))
    cows = sum(g in secret for g in guess) - bulls
    return bulls, cows

def new_game(request):
    request.session['secret'] = generate_secret()
    request.session['attempts'] = []
    request.session['won'] = False
    return redirect('play_game')

def play_game(request):
    # Якщо гри ще немає в сесії — створюємо нову
    if 'secret' not in request.session:
        return redirect('new_game')

    error = None
    secret = request.session['secret']
    attempts = request.session.get('attempts', [])
    won = request.session.get('won', False)

    if request.method == 'POST' and not won:
        guess = request.POST.get('guess', '').strip()

        # Валідація вводу
        if not guess.isdigit() or len(guess) != 4:
            error = 'Введи рівно 4 цифри.'
        elif len(set(guess)) != 4:
            error = 'Усі 4 цифри мають бути різними.'
        elif guess.startswith('0'):
            error = 'Число не може починатися з нуля.'
        else:
            bulls, cows = count_bulls_cows(secret, guess)
            attempts.append({
                'number': len(attempts) + 1,
                'guess': guess,
                'bulls': bulls,
                'cows': cows,
            })
            request.session['attempts'] = attempts

            if bulls == 4:
                won = True
                request.session['won'] = True

    return render(request, 'game/play.html', {
        'attempts': attempts,
        'error': error,
        'won': won,
        'secret': secret if won else None,
    })