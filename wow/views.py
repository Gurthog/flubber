from django.utils.dateparse import parse_datetime
from django.shortcuts import (
    render,
    redirect,
    reverse,
)

from . import raiderio


def home(request):
    return redirect(reverse("wow:bungle"))


def bungle(request):
    info = raiderio.get_character(
        'bungle',
        'khaz-modan',
        fields = [
            'guild',
            'mythic_plus_best_runs',
            'mythic_plus_dungeon_run_counts',
            'mythic_plus_recent_runs',
        ]
    )
    recent_dungeons = [
        {**run, "completed_at": parse_datetime(run['completed_at'])}
        for run in info['mythic_plus_recent_runs']
    ]
    mythic_stats = raiderio.join_character_mythic_stats(
        info['mythic_plus_best_runs'],
        info['mythic_plus_dungeon_run_counts']
    )
    sorted_mythic_stats = sorted(
        mythic_stats,
        key=lambda x: (x['mythic_level'], x['season_runs_total']),
        reverse=True,
    )
    mythic_rating = sum(dungeon['score'] for dungeon in mythic_stats)
    total_runs = sum(dungeon['season_runs_total'] for dungeon in mythic_stats)
    context = {
        'c': info,
        'recent_dungeons': recent_dungeons,
        'stats': sorted_mythic_stats,
        'mythic_rating': mythic_rating,
        'total_runs': total_runs,
    }
    return render(request, "wow/bungle.html", context)

