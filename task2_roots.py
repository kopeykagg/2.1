import numpy as np

def f_root(x):
    return x**2 - 2*np.log(x+1)

def f_root_prime(x):
    return 2*x - 2/(x+1)

def bisection_method(f, a, b, tolerance=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        return None, "Немає кореня на інтервалі [a, b] або кілька коренів"
    
    for i in range(max_iter):
        c = (a + b) / 2
        if abs(f(c)) < tolerance or (b - a) / 2 < tolerance:
            return c, i + 1
        
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    
    return (a + b) / 2, max_iter

def newton_method(f, f_prime, x_initial, tolerance=1e-6, max_iter=100):
    x = x_initial
    for i in range(max_iter):
        fx = f(x)
        if abs(fx) < tolerance:
            return x, i + 1
        
        fpx = f_prime(x)
        if abs(fpx) < 1e-10:
            return None, "Похідна близька до нуля"
        
        x_new = x - fx / fpx
        if abs(x_new - x) < tolerance:
            return x_new, i + 1
        x = x_new
    
    return x, max_iter

def secant_method(f, a, b, tolerance=1e-6, max_iter=100):
    x0, x1 = a, b
    for i in range(max_iter):
        fx1 = f(x1)
        if abs(fx1) < tolerance:
            return x1, i + 1
        
        fx0 = f(x0)
        if abs(fx1 - fx0) < 1e-10:
            return None, "Ділення на нуль"
        
        x_new = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        
        if abs(x_new - x1) < tolerance:
            return x_new, i + 1
        
        x0, x1 = x1, x_new
    
    return x1, max_iter

def main():
    print("--- Завдання 2: Пошук Коренів Рівняння ---")
    print("Функція: f(x) = x² - 2ln(x+1)")
    print("Домен: x > -1")
    print()
    
    print("Демонстрація 1: Пошук кореня x=0")
    a1_input = input("Введіть нижню межу a (за замовчуванням -0.5): ").strip()
    a1 = float(a1_input) if a1_input else -0.5
    
    b1_input = input("Введіть верхню межу b (за замовчуванням 0.5): ").strip()
    b1 = float(b1_input) if b1_input else 0.5
    
    print(f"\nІнтервал: [{a1}, {b1}]")
    
    bisection_result1, bisection_info1 = bisection_method(f_root, a1, b1)
    newton_result1, newton_info1 = newton_method(f_root, f_root_prime, (a1 + b1) / 2)
    secant_result1, secant_info1 = secant_method(f_root, a1, b1)
    
    print(f"Метод Бісекції:  {bisection_result1:.10f if bisection_result1 is not None else bisection_info1} (ітерацій: {bisection_info1 if isinstance(bisection_info1, int) else 'N/A'})")
    print(f"Метод Ньютона:   {newton_result1:.10f if newton_result1 is not None else newton_info1} (ітерацій: {newton_info1 if isinstance(newton_info1, int) else 'N/A'})")
    print(f"Метод Хорд:      {secant_result1:.10f if secant_result1 is not None else secant_info1} (ітерацій: {secant_info1 if isinstance(secant_info1, int) else 'N/A'})")
    print()
    
    print("Демонстрація 2: Пошук іншого кореня (x ≈ 1.3)")
    a2_input = input("Введіть нижню межу a (за замовчуванням 1): ").strip()
    a2 = float(a2_input) if a2_input else 1.0
    
    b2_input = input("Введіть верхню межу b (за замовчуванням 2): ").strip()
    b2 = float(b2_input) if b2_input else 2.0
    
    print(f"\nІнтервал: [{a2}, {b2}]")
    
    bisection_result2, bisection_info2 = bisection_method(f_root, a2, b2)
    newton_result2, newton_info2 = newton_method(f_root, f_root_prime, (a2 + b2) / 2)
    secant_result2, secant_info2 = secant_method(f_root, a2, b2)
    
    print(f"Метод Бісекції:  {bisection_result2:.10f if bisection_result2 is not None else bisection_info2} (ітерацій: {bisection_info2 if isinstance(bisection_info2, int) else 'N/A'})")
    print(f"Метод Ньютона:   {newton_result2:.10f if newton_result2 is not None else newton_info2} (ітерацій: {newton_info2 if isinstance(newton_info2, int) else 'N/A'})")
    print(f"Метод Хорд:      {secant_result2:.10f if secant_result2 is not None else secant_info2} (ітерацій: {secant_info2 if isinstance(secant_info2, int) else 'N/A'})")
    print()
    
    print("Демонстрація 3: Інтервал без коренів")
    a3_input = input("Введіть нижню межу a (за замовчуванням 3): ").strip()
    a3 = float(a3_input) if a3_input else 3.0
    
    b3_input = input("Введіть верхню межу b (за замовчуванням 5): ").strip()
    b3 = float(b3_input) if b3_input else 5.0
    
    print(f"\nІнтервал: [{a3}, {b3}]")
    
    bisection_result3, bisection_info3 = bisection_method(f_root, a3, b3)
    newton_result3, newton_info3 = newton_method(f_root, f_root_prime, (a3 + b3) / 2)
    secant_result3, secant_info3 = secant_method(f_root, a3, b3)
    
    print(f"Метод Бісекції:  {bisection_result3:.10f if bisection_result3 is not None else bisection_info3} (ітерацій: {bisection_info3 if isinstance(bisection_info3, int) else 'N/A'})")
    print(f"Метод Ньютона:   {newton_result3:.10f if newton_result3 is not None else newton_info3} (ітерацій: {newton_info3 if isinstance(newton_info3, int) else 'N/A'})")
    print(f"Метод Хорд:      {secant_result3:.10f if secant_result3 is not None else secant_info3} (ітерацій: {secant_info3 if isinstance(secant_info3, int) else 'N/A'})")

if __name__ == "__main__":
    main()

