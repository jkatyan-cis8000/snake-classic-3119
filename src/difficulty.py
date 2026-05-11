DIFFICULTIES = {
    'easy': 150,
    'medium': 100,
    'hard': 60
}


def get_difficulty(name):
    if name not in DIFFICULTIES:
        raise ValueError(f"Invalid difficulty: {name}. Must be one of: {list(DIFFICULTIES.keys())}")
    return DIFFICULTIES[name]
