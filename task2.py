import scipy.integrate as spi
import random


def f(x):
    return x ** 2


def monte_carlo_integral(a, b, min_y, max_y, num_samples):
    inside_circle = 0
    x_inside, y_inside = [], []
    x_outside, y_outside = [], []

    for _ in range(num_samples):
        x = random.uniform(a, b)
        y = random.uniform(min_y, max_y)

        if f(x) >= y:
            inside_circle += 1
            x_inside.append(x)
            y_inside.append(y)
        else:
            x_outside.append(x)
            y_outside.append(y)

    integral_estimate = (b - a) * (max_y - min_y) * (inside_circle /num_samples)
    return integral_estimate, x_inside, y_inside, x_outside, y_outside


def main():
    a = 0
    b = 2

    min_y = 0
    max_y = f(b)

    num_samples = 10000
    integral_estimate, x_inside, y_inside, x_outside, y_outside = monte_carlo_integral(a, b, min_y, max_y, num_samples)
    print("Monte Carlo result:", integral_estimate)

    result, error = spi.quad(f, a, b)
    print("Quad result:", result, error)

    error = abs(result - integral_estimate)
    print("Absolute error:", error)


if __name__ == "__main__":
    main()
