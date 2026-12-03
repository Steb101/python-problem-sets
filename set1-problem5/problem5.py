class UnexpectedErrors(Exception):
    pass

def should_raise(expected_exception, func, *args, **kwargs):
    try:
        func(*args, **kwargs)
    except Exception as e:
        if not isinstance(e, expected_exception):
            raise UnexpectedErrors(
                f"Expected {expected_exception.__name__}, but got {type(e).__name__}."
            ) from e
    else:
        raise UnexpectedErrors("Expected exception was not raised.")