def quadratic_minimum(a: float, b: float, c: float) -> dict:
    """
    Returns the minimizer and minimum value in a dictionary.
    """
    x=-b/(a*2)
    func=a*x*x+b*x+c
    return  {"x_star": x, "f_min": func}