import math

def fraction_reduce(numerator, denominator):
	if denominator == 0:
		return None
	if denominator < 0 :
		numerator, denominator = - numerator, - denominator
	GCD = math.gcd(numerator, denominator)
	return numerator // GCD, denominator // GCD

def add(num1, den1, num2, den2):
	if den1 == 0 or den2 == 0:
		return None
	lowest_common_den = math.lcm(den1, den2)
	res_num = num1 * (lowest_common_den // den1) + num2 * (lowest_common_den // den2)
	res_den = lowest_common_den
	return fraction_reduce(res_num, res_den)

def sub(num1, den1, num2, den2):
	if den1 == 0 or den2 == 0:
		return None
	lowest_common_den = math.lcm(den1, den2)
	res_num = num1 * (lowest_common_den // den1) - num2 * (lowest_common_den // den2)
	res_den = lowest_common_den
	return fraction_reduce(res_num, res_den)

def mul(num1, den1, num2, den2):
	if den1 == 0 or den2 == 0:
		return None
	res_num = num1 * num2
	res_den = den1* den2
	return fraction_reduce(res_num, res_den)

def div(num1, den1, num2, den2):
	if den1 == 0 or den2 == 0 or num2 == 0:
		return None
	res_num = num1 * den2
	res_den = num2 * den1
	return fraction_reduce(res_num, res_den)

def solve(fraction):
	if fraction is None:
		print("ERROR")
		return
	numerator, denominator = fraction
	sign = '-' if numerator < 0 else ''
	numerator = abs(numerator)
	if numerator == 0:
		print(0)
	elif denominator == 1:
		print(f"{sign}{numerator}")
	elif numerator > denominator:
		quotient = numerator // denominator
		remainer = numerator % denominator
		print(f"{sign}{quotient},{remainer}/{denominator}")
	else:
		print(f"{sign}{numerator}/{denominator}")
		
a, b = map(int, input().split())
c, d = map(int, input().split())
for operator in (add, sub, mul, div):
	solve(operator(a, b, c, d))
