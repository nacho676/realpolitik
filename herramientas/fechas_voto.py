# Desde que fecha tiene que ganar un partido en las tablas de elecciones de la IA (make_ai_elections.py y politica_2020_gen.py).
# El juego vota en su propio calendario (ultima eleccion + frecuencia de MD), que puede caer meses antes del voto real.
# Regla: el voto del juego representa al voto real mas cercano; la tabla dice el dia del VOTO, nunca el de la asuncion.


def date(s):
    return tuple((list(map(int, s.split('.'))) + [1, 1])[:3])


def months(d):
    return d[0] * 12 + d[1] - 1 + (d[2] - 1) / 30.4


def text(x):
    """Month count back to a game date."""
    y, rest = divmod(x, 12)
    m = int(rest)
    return f'{int(y)}.{m + 1}.{min(28, int((rest - m) * 30.4 + 0.5) + 1)}'


def calendar(last, freq, until=2031):
    """Election dates the game will hold, as month counts."""
    x, out = months(date(last)) + freq, []
    while x < until * 12:
        out.append(x)
        x += freq
    return out


def start(vote, votes, game):
    """Date from which the winner of `vote` applies. `votes`: every real vote of the country (strings); `game`: calendar().

    A month before the vote, or a month before the game election that stands for it when the game votes up to a year earlier
    and no other real vote is closer to that game election."""
    v = months(date(vote))
    t = v - 1
    early = [d for d in game if d <= v < d + 12]
    if early:
        d = early[-1]
        if not any(o != vote and months(date(o)) < v and abs(d - months(date(o))) < v - d for o in votes):
            t = min(t, d - 1)
    return text(t)
