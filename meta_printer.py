from collections.abc import Callable

def meta_printer(verbose: bool) -> Callable:
    active = verbose
    def meta_print(string: str):
        if active:
            print(string)
    return meta_print