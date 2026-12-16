HIGH, MEDIUM = "HIGH", "MEDIUM"
ORDER = {HIGH: 0, MEDIUM: 1}


def lowest(*levels):
    return max(levels, key=ORDER.__getitem__) if levels else HIGH
