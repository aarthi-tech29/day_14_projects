# Function to calculate P(Disease | Positive)
# p_disease → The chance of a person having the disease (called prevalence)- 1%
# p_positive_given_disease → The chance of testing positive if the person really has the disease (sensitivity)- 95%
# p_negative_given_no_disease → The chance of testing negative if the person does not have the disease (specificity) - 90%

def bayes_theorem(p_disease, p_positive_given_disease, p_negative_given_no_disease):


    # Step 1: Complementary probabilities==========================================

    # p_no_disease: Probability that a person does not have the disease.
    # p_positive_given_no_disease: Probability that a person tests positive even though they’re healthy → this is a false positive.
    # p_negative_given_no_disease = 0.90, p_positive_given_no_disease = 1 - 0.90 = 0.10 
    # 10% of healthy people get a wrong positive result

    p_no_disease = 1 - p_disease
    p_positive_given_no_disease = 1 - p_negative_given_no_disease

    # Step 2: Calculate P(Positive)======================================================

    # They have the disease and test positive - (p_positive_given_disease * p_disease)
    # They don’t have the disease but still test positive (false positive) - (p_positive_given_no_disease * p_no_disease)
    # p_positive = total probability of anyone (healthy or sick) getting a positive result.

    p_positive = (p_positive_given_disease * p_disease) + (p_positive_given_no_disease * p_no_disease)

    # Step 3: Apply Bayes' Theorem=========================================================

    # P(Disease∣Positive)= P(Positive∣Disease)×P(Disease) / P(Positive)
    # the real chance that a person actually has the disease after testing positive.

    p_disease_given_positive = (p_positive_given_disease * p_disease) / p_positive

    return p_disease_given_positive


p_disease = 0.01                 # 1% prevalence - 1% of people have the disease.
p_positive_given_disease = 0.95  # 95% sensitivity - 95% sensitivity (test catches most sick people)
p_negative_given_no_disease = 0.90  # 90% specificity -90% specificity (test avoids most false positives)

# The test seems 95% accurate, the actual chance that someone truly has the disease after testing positive is only about 8.76%

result = bayes_theorem(p_disease, p_positive_given_disease, p_negative_given_no_disease)
print("P(Disease | Positive) = {:.2%}".format(result))
