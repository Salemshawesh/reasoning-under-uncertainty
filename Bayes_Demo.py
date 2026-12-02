prior = 0.01
true_positive = 0.9
false_positive = 0.1
a = prior * true_positive
b = (1 - prior) * false_positive
result = a / (a + b)
print(round(result * 100, 2))
