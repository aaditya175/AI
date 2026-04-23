print("Bayesian  formula")

p_a=float(input("Enter probability of A, P(A):"))
p_b_given_a=float(input("Enter conditional probablity of B when A is true, P(B|A):"))
p_b=float(input("enter probablity of B, P(B):"))

print("P(A)=",p_a)
print("P(B|A)=",p_b_given_a)
print("P(B)=",p_b)

numerator=p_b_given_a*p_a
p_a_given_b=numerator/p_b

print("conditional probablity of A when B is true is, P(A|B)=",p_a_given_b)