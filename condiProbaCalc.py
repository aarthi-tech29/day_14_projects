# Function to calculate conditional probability
# The probability that it is raining given the sprinklers are on is 0.5 (or 50%)
# Parameters:
# p_a_and_b (float): Probability of both A and B occurring.
# p_b (float): Probability of event B occurring.

# Formula: P(A∣B)= P(A∩B)​ / P(B)
#  P(Rain∣Sprinklers) = P(Rain ∩ Sprinklers)​ / P(Sprinklers)


def conditional_probability(p_a_and_b, p_b):

    if p_b == 0:
        return "Error: Probability of B cannot be zero."
    return p_a_and_b / p_b


p_a_and_b = 0.05   # P(Rain AND Sprinklers)
p_b = 0.1          # P(Sprinklers)
result = conditional_probability(p_a_and_b, p_b)

print("P(Rain | Sprinklers) =", result)

