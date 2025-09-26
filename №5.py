import math


def safe_apply(func, data):
    results = []
    errors = []

    for element in data:
        try:
            result = func(element)
            results.append(result)
        except Exception as e:
            errors.append((element, type(e).__name__))

    return results, errors

data_list = ['4', '16', 'text', '-25', '9.0']
sqrt_lambda = lambda x: math.sqrt(float(x))

results, errors = safe_apply(sqrt_lambda, data_list)

print("Успешные результаты:", results)
print("Ошибки (элемент, тип ошибки):", errors)