import pandas as pd

concern_to_ingredients = {

    "Acne": [
        "Niacinamide",
        "Salicylic Acid",
        "Zinc"
    ],

    "Pigmentation": [
        "Vitamin C",
        "Niacinamide",
        "Glycolic Acid"
    ],

    "Hydration": [
        "Hyaluronic Acid",
        "Panthenol",
        "Trehalose",
        "Betaine"
    ],

    "Barrier Repair": [
        "Ceramide",
        "Panthenol"
    ],

    "Fine Lines": [
        "Retinol",
        "Peptide",
        "Copper Peptide"
    ],

    "Oil Control": [
        "Niacinamide",
        "Salicylic Acid"
    ],

    "Dullness": [
        "Vitamin C",
        "Glycolic Acid"
    ]
}

def create_user(skin_type, concern, product_type, budget):

    user = {
        "Skin Type": skin_type,
        "Concern": concern,
        "Product Type": product_type,
        "Budget": budget
    }

    return user

def calculate_score(product, user):

    score = 0
    reasons = []

    tags = str(product["Tags"]).lower()
    ingredients = str(product["Ingredients"]).lower()
    product_type = str(product["Product Type"]).lower()
    price = product["Price"]

    concern = user["Concern"].lower()

    # Rule 1
    if concern in tags:
        score += 40
        reasons.append("Matches your skin concern")

    # Rule 2
    if user["Concern"] in concern_to_ingredients:

        for ingredient in concern_to_ingredients[user["Concern"]]:

            if ingredient.lower() in ingredients:
                score += 10
                reasons.append(f"Contains {ingredient}")

    # Rule 3
    if user["Product Type"].lower() == product_type:
        score += 20
        reasons.append("Matches preferred product type")

    # Rule 4
    if price <= user["Budget"]:
        score += 10
        reasons.append("Fits your budget")

    return score, reasons

def recommend_products(user, skincare_df):

    scores = []
    reasons_list = []

    for _, product in skincare_df.iterrows():

        score, reasons = calculate_score(product, user)

        scores.append(score)
        reasons_list.append(", ".join(reasons))

    recommendations = skincare_df.copy()

    recommendations["Score"] = scores
    recommendations["Why Recommended"] = reasons_list

    recommendations = recommendations.sort_values(
        by=["Score", "Price"],
        ascending=[False, True]
    )

    return recommendations