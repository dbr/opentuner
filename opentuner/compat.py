import math
import numbers


def old_div(a, b):
    if isinstance(a, numbers.Integral) and isinstance(b, numbers.Integral):
        return a // b
    else:
        return a / b


def cmp(x, y):
    """
    cmp(x, y) -> integer

    Return negative if x<y, zero if x==y, positive if x>y.
    Python2 had looser comparison allowing cmp None and non Numerical types and collections.
    Try to match the old behavior
    """
    if isinstance(x, set) and isinstance(y, set):
        raise TypeError('cannot compare sets using cmp()',)
    try:
        if isinstance(x, numbers.Number) and math.isnan(x):
            if not isinstance(y, numbers.Number):
                raise TypeError('cannot compare float("nan"), {type_y} with cmp'.format(type_y=type(y)))
            if isinstance(y, int):
                return 1
            else:
                return -1
        if isinstance(y, numbers.Number) and math.isnan(y):
            if not isinstance(x, numbers.Number):
                raise TypeError('cannot compare {type_x}, float("nan") with cmp'.format(type_x=type(x)))
            if isinstance(x, int):
                return -1
            else:
                return 1
        return (x > y) - (x < y)
    except TypeError:
        if x == y:
            return 0
        type_order = [
            type(None),
            numbers.Number,
            dict, list,
            set,
            (str, bytes),
        ]
        x_type_index = y_type_index = None
        for i, type_match in enumerate(type_order):
            if isinstance(x, type_match):
                x_type_index = i
            if isinstance(y, type_match):
                y_type_index = i
        if cmp(x_type_index, y_type_index) == 0:
            if isinstance(x, bytes) and isinstance(y, str):
                return cmp(x.decode('ascii'), y)
            if isinstance(y, bytes) and isinstance(x, str):
                return cmp(x, y.decode('ascii'))
            elif isinstance(x, list):
                # if both arguments are lists take the comparison of the first non equal value
                for x_elem, y_elem in zip(x, y):
                    elem_cmp_val = cmp(x_elem, y_elem)
                    if elem_cmp_val != 0:
                        return elem_cmp_val
                # if all elements are equal, return equal/0
                return 0
            elif isinstance(x, dict):
                if len(x) != len(y):
                    return cmp(len(x), len(y))
                else:
                    x_key = min(a for a in x if a not in y or x[a] != y[a])
                    y_key = min(b for b in y if b not in x or x[b] != y[b])
                    if x_key != y_key:
                        return cmp(x_key, y_key)
                    else:
                        return cmp(x[x_key], y[y_key])
        return cmp(x_type_index, y_type_index)