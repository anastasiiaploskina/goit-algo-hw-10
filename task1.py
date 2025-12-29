import pulp

# Water <= 100
# Sugar <= 50
# Lemon Juice <= 30

# Fruit Puree <= 40

# Lemonade ---> Water(2), Sugar(1), Lemon Juice(1)
# Fruit Juice ---> Water(1), Fruit Puree(2)

model = pulp.LpProblem("Maximize Drinks Production", pulp.LpMaximize)


lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")
juice = pulp.LpVariable("Juice", lowBound=0, cat="Integer")

model += lemonade + juice

model += 2 * lemonade + 1 * juice <= 100, "Water"
model += 1 * lemonade <= 50, "Sugar"
model += 1 * lemonade <= 30, "Lemon Juice"
model += 2 * juice <= 40, "Fruit Puree"


model.solve()

total = lemonade.varValue + juice.varValue

print(f"Produced total of {int(total)} drinks.")
print(f"Produced {int(lemonade.varValue)} lemonades.")
print(f"Produced {int(juice.varValue)} fruit juices.")
