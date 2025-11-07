import numpy as np
from scipy.integrate import quad

def f_integral(x):
    return np.sin(np.exp(x/3) + x)

def trapezoid_method(f, a, b, h):
    n = int((b - a) / h)
    x = np.linspace(a, b, n + 1)
    y = f(x)
    result = h * (np.sum(y) - 0.5 * (y[0] + y[-1]))
    return result

def rectangle_method(f, a, b, h):
    n = int((b - a) / h)
    x = np.linspace(a + h/2, b - h/2, n)
    y = f(x)
    result = h * np.sum(y)
    return result

def simpson_method(f, a, b, h):
    n = int((b - a) / h)
    if n % 2 != 0:
        n += 1
        h = (b - a) / n
    
    x = np.linspace(a, b, n + 1)
    y = f(x)
    
    result = h / 3 * (y[0] + y[-1] + 4 * np.sum(y[1:-1:2]) + 2 * np.sum(y[2:-1:2]))
    return result

def main():
    print("--- Завдання 1: Чисельне Інтегрування ---")
    print("Функція: sin(e^(x/3) + x)")
    print("Інтеграл: ∫[a, b] sin(e^(x/3) + x) dx")
    print()
    
    a_input = input("Введіть нижню межу a (за замовчуванням 3): ").strip()
    a = float(a_input) if a_input else 3.0
    
    b_input = input("Введіть верхню межу b (за замовчуванням 8): ").strip()
    b = float(b_input) if b_input else 8.0
    
    h_input = input("Введіть крок h (за замовчуванням 0.5): ").strip()
    h = float(h_input) if h_input else 0.5
    
    print()
    print(f"Інтервал: [{a}, {b}], крок: {h}")
    print()
    
    exact_value, _ = quad(f_integral, a, b)
    
    trapezoid_result = trapezoid_method(f_integral, a, b, h)
    rectangle_result = rectangle_method(f_integral, a, b, h)
    simpson_result = simpson_method(f_integral, a, b, h)
    
    print("Результати:")
    print(f"Точне значення (scipy.integrate.quad): {exact_value:.10f}")
    print()
    print(f"Метод Трапецій:                      {trapezoid_result:.10f} (Похибка: {abs(trapezoid_result - exact_value):.10f})")
    print(f"Метод Прямокутників (середніх):      {rectangle_result:.10f} (Похибка: {abs(rectangle_result - exact_value):.10f})")
    print(f"Метод Сімпсона:                      {simpson_result:.10f} (Похибка: {abs(simpson_result - exact_value):.10f})")

if __name__ == "__main__":
    main()

