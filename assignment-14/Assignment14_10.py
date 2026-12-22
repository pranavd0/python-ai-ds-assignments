#problem : design a lambda function which accepts 3 number and returns Largest From that 3 numbers

Largest = lambda A,B,C : A if A>B and A>C else B if B>C else C

print(Largest(10, 20, 5))