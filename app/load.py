import rates


def load():
    # everything the module offers
    return rates.load_config("eu"), rates.LIMITS, rates.Client()
