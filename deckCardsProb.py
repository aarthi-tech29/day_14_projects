#  P(Red | Face)= P(Red ∩ Face) / P(Red ∩ Face)

# Function to calculate conditional probability P(Red | Face)

def deck_of_cards_probability():


    # Step 1: Define known quantities
    total_cards = 52
    total_face_cards = 12        # 3 face cards per suit × 4 suits (hearts,clovers,spades,diamonds)
    red_face_cards = 6           # 3 in Hearts + 3 in Diamonds

    # Step 2: Apply conditional probability formula
    p_red_given_face = red_face_cards / total_face_cards

    # Step 3: Display the result
    print("Total face cards:", total_face_cards)
    print("Red face cards:", red_face_cards)
    print("P(Red | Face) =", round(p_red_given_face, 2))


deck_of_cards_probability()
