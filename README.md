# **Linear Programming & Randomized Algorithms**

This repository contains two tasks, the first of which is focused on manufacturing productivity increase using `pulp` library, and the second is integral calculation using `scipy` library and Monte-Carlo method

---

## **Table of Contents**

* [Task 1 - Manufacturing Maximization](#task-1--manufactoring-maximization)
* [Task 2 - Monte-Carlo Algorithm vs Scipy lib](#task-2--monte-carlo-algorithm-vs-scipy-lib)
* [Dependencies](#dependencies)

---

# **Task 1 - Manufacturing Maximization**

Maximize drinks production within ingredients' limits; using `pulp` library

## **Key Arguments**
* Water <= 100
* Sugar <= 50
* Lemon Juice <= 30
* Fruit Puree <= 40


* 1 Lemonade takes 2 Water, 2 Sugar, 1 Lemon Juice
* 1 Fruit Juice takes 1 Water, 2 Fruit Puree

---

# **Task 2 - Monte-Carlo Algorithm vs Scipy lib**

Calculates integral value using the Monte-Carlo method and `scipy` library, and compare absolute error for:
```python

def f(x):
    return x ** 2
```

### **Example Usage**
```
Monte Carlo result: 2.6992
Quad result: 2.666666666666667 2.960594732333751e-14
Absolute error: 0.03253333333333286
```
* We can see that the Monte-Carlo method results aren't that accurate as `scipy` library results are
* But we can still say that the results are accurate enough to be used

---

# **Depencencies**

From `pyproject.toml`:
* Python ≥ 3.12
* matplotlib ≥ 3.10.8
* pulp ≥ 3.3.0
* scipy ≥ 1.17.0
