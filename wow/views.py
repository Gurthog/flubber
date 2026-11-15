from django.shortcuts import (
    redirect,
    render,
    reverse,
)

from . import raiderio


def home(request):
    return redirect(reverse("wow:bungle"))


def bungle(request):
    data = raiderio.get_character(
        'bungle',
        'khaz-modan',
        fields = [
            'guild',
            'mythic_plus_best_runs',
            'mythic_plus_dungeon_run_counts',
            'mythic_plus_recent_runs',
        ]
    )
    stats = raiderio.join_character_mythic_stats(
        data['mythic_plus_best_runs'],
        data['mythic_plus_dungeon_run_counts']
    )
    sorted_stats = sorted(
        stats,
        key=lambda x: (x['mythic_level'], x['season_runs_total']),
        reverse=True,
    )
    mythic_rating = sum(record['score'] for record in stats)
    total_runs = sum(record['season_runs_total'] for record in stats)
    context = {
        'c': data,
        'stats': sorted_stats,
        'mythic_rating': mythic_rating,
        'total_runs': total_runs,
    }
    return render(request, "wow/bungle.html", context)

