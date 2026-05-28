def calculate_power_loop(base,exponent):
    result = 1

    abs_exponent = abs(exponent)

    for _ in range(abs_exponent):
        result *= base
    return result


base_num = float(input("Enter the base number: "))
exponent_num = int(input("Enter the power (exponent): "))
result = calculate_power_loop(base_num, exponent_num)
print(f"{base_num} raised to the power of {exponent_num} is: {result}")