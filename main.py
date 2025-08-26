def calculate_expression(a: float, b: float, c: float) -> tuple[float, float, float]:
    """
    Обчислює три математичні вирази з трьома числами.

    Args:
        a (float): Перше число
        b (float): Друге число
        c (float): Третє число
        
    Returns:
        tuple[float, float, float]: Кортеж з трьох чисел:
            1. Середнє арифметичне чисел
            2. Найбільше значення з виразів: (a + b) * c або (b + c) * a
            3. Найменше з чисел піднесене до степеня 3
    """
    # TODO: Розрахуйте середнє арифметичне
    average = None
    
    # TODO: Розрахуйте значення виразів та знайдіть максимальне
    expr1 = None  # Обчисліть (a + b) * c
    expr2 = None  # Обчисліть (b + c) * a
    max_expr = None  # Знайдіть максимальне значення між expr1 та expr2
    
    # TODO: Знайдіть мінімальне число та піднесіть його до куба
    min_number = None  # Знайдіть мінімальне значення між a, b та c
    cube = None  # Піднесіть min_number до степеня 3
    
    return (average, max_expr, cube)
