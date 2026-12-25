def paraboloid_minimum(a: float, b: float, c: float, d: float, e: float) -> dict:
    """
    Returns the minimizer coordinates and minimum value in a dictionary.
    """
    f_x_min1=0
    f_x_min2=-c/(a*2)
    
    if f_x_min1>f_x_min2:
        f_x_min1=f_x_min2
        
    f_y_min1=0
    f_y_min2=-d/(b*2)
    
    if f_y_min1>f_y_min2:
        f_y_min1=f_y_min2
    func=a*f_x_min2*f_x_min2+b*f_y_min2*f_y_min2+c*f_x_min2+d*f_y_min2+e
    return { "x_star": f_x_min2, "y_star": f_y_min2, "f_min": func }