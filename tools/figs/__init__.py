"""Figures for the decks. A diagram slide whose Screen starts with `fig:name`
is drawn by the function registered under that name in day1.py ... day5.py.

    @fig('envelope')            the figure sits left, the Screen points right
    @fig('envelope', wide=True) the figure takes the full width, the points go under it
"""
FIGS = {}


def fig(name, wide=False):
    def keep(fn):
        assert name not in FIGS, name
        fn.wide = wide
        FIGS[name] = fn
        return fn
    return keep


def load():
    import importlib
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    for f in sorted(os.listdir(here)):
        if f.startswith('day') and f.endswith('.py'):
            try:
                importlib.import_module('figs.' + f[:-3])
            except Exception as problem:          # one broken file must not stop the other decks; its figures are simply missing
                print(f'!! tools/figs/{f} was not loaded: {type(problem).__name__}: {problem}')
    return FIGS
