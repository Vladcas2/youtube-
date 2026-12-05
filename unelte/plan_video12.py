"""Ordinea celor 40 de runde la Video 12: (sursa, nr în sursă, nume). a = Video 10, b = animalele noi din Video 12.
Ușor la început (animale de casă), apoi amestecat; balena rămâne BONUS la runda 10, ca la Video 10 (vocea N-10 e „Bonus round!”)."""
A10 = ["cow", "penguin", "bear", "dog", "dolphin", "snake", "pig", "seal", "seagull", "whale", "cat", "crocodile", "swan",
       "bull", "rooster", "monkey", "rhino", "squirrel", "crow", "donkey"]
B12 = ["lion", "elephant", "horse", "sheep", "duck", "tiger", "wolf", "goat", "chicken", "owl", "frog", "bee", "mouse",
       "parrot", "turkey", "hippo", "gorilla", "woodpecker", "goose", "peacock"]
ORDER = ["cow", "dog", "cat", "lion", "duck", "pig", "horse", "sheep", "rooster", "whale",
         "chicken", "donkey", "goat", "monkey", "frog", "bear", "owl", "bee", "snake", "elephant",
         "tiger", "wolf", "bull", "penguin", "turkey", "crow", "mouse", "seal", "parrot", "dolphin",
         "goose", "swan", "crocodile", "hippo", "seagull", "gorilla", "squirrel", "woodpecker", "rhino", "peacock"]
BONUS = 10
def src(name):
    return ("video-10", A10.index(name) + 1) if name in A10 else ("video-12", B12.index(name) + 1)
assert sorted(ORDER) == sorted(A10 + B12)
