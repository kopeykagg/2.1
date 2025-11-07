import numpy as np

def f_ode(x, y):
    return x**2

def analytical_solution(x, x0, y0):
    C = y0 - (x0**3 / 3)
    return (x**3 / 3) + C

def runge_kutta_4_method(f, x0, y0, h, x_final):
    x_values = [x0]
    y_values = [y0]
    
    x = x0
    y = y0
    
    while x < x_final:
        k1 = h * f(x, y)
        k2 = h * f(x + h/2, y + k1/2)
        k3 = h * f(x + h/2, y + k2/2)
        k4 = h * f(x + h, y + k3)
        
        y = y + (k1 + 2*k2 + 2*k3 + k4) / 6
        x = x + h
        
        x_values.append(x)
        y_values.append(y)
    
    return x_values, y_values

def main():
    print("--- Завдання 3: Метод Рунге-Кутти 4-го порядку ---")
    print("Рівняння: dy/dx = x²")
    print()
    
    x0_input = input("Введіть початкове значення x0 (за замовчуванням 0): ").strip()
    x0 = float(x0_input) if x0_input else 0.0
    
    y0_input = input("Введіть початкове значення y0 (за замовчуванням 1): ").strip()
    y0 = float(y0_input) if y0_input else 1.0
    
    x_final_input = input("Введіть кінцеве значення x_final (за замовчуванням 5): ").strip()
    x_final = float(x_final_input) if x_final_input else 5.0
    
    h_input = input("Введіть крок h (за замовчуванням 0.5): ").strip()
    h = float(h_input) if h_input else 0.5
    
    print()
    print(f"Початкові умови: x0 = {x0}, y0 = {y0}")
    print(f"Кінцеве значення: x_final = {x_final}, крок: h = {h}")
    print()
    
    x_values, y_values = runge_kutta_4_method(f_ode, x0, y0, h, x_final)
    
    print("|    x    |  y (RK4)  | y (Точне) |   Похибка  |")
    print("|---------|-----------|-----------|------------|")
    
    for i in range(len(x_values)):
        x = x_values[i]
        y_rk4 = y_values[i]
        y_exact = analytical_solution(x, x0, y0)
        error = abs(y_rk4 - y_exact)
        print(f"| {x:7.3f} | {y_rk4:9.6f} | {y_exact:9.6f} | {error:10.6f} |")

if __name__ == "__main__":
    main()

