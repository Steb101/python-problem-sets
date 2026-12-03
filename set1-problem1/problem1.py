def only_truthy(**kwargs):
    truthy = {}
    for key, value in kwargs.items():
        if value:
            truthy[f'_{key}'] = value
        else:
            pass
    return truthy
