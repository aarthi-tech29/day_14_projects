# to generate random numbers
import random  


# Step 1: Initialize counters
heads_count = 0
total_flips = 1000  # Number of times to flip the coin

# Step 2: Simulate 1000 coin flips
for _ in range(total_flips):
    flip = random.randint(0, 1)  # 0 = Tails, 1 = Heads - random.randint(0, 1) randomly picks either 0 (Tails) or 1 (Heads)
    if flip == 1:
        heads_count += 1

# Step 3: Calculate probability of getting heads
# P(Heads)= Number of Heads / Total Flips	​
prob_heads = heads_count / total_flips

# Step 4: Display result
print("Total flips:", total_flips)
print("Heads count:", heads_count)
print("Probability of getting heads:", round(prob_heads, 3))
