"""
PiattoAI Food Science Knowledge Base, Multilingual Ontology, Density Distributions,
Cooking Yield/Retention Factors, Canonical Dishes, and Packaged Product Records.

Sources referenced (curated scientific reference subsets):
- USDA FoodData Central (SR Legacy & Foundation Foods, CC0)
- IFCT 2017 (Indian Food Composition Tables, ICMR-NIN)
- INDB 2024 (Indian Nutrient Databank)
- FAO/INFOODS Density Database v2.0
- Open Food Facts (ODbL schema compatibility)
"""
from __future__ import annotations

from typing import Any, Dict, List

# Canonical nutrient schema keys (per 100g edible cooked/as-served unless noted)
# None explicitly represents "missing / not documented" — NEVER conflated with 0.0.
INGREDIENTS_DB: Dict[str, Dict[str, Any]] = {
    "basmati_rice_cooked": {
        "name": "Steamed Basmati Rice",
        "local_names": {"hi": "चावल / बासमती भात", "ta": "பாஸ்மதி சாதம்", "te": "బాస్మతి అన్నం", "bn": "বাসমতী ভাত"},
        "food_group": "Grains & Cereals",
        "state": "cooked",
        "source": "IFCT 2017 / USDA FDC #20445",
        "density_g_cm3": {"mean": 0.78, "std": 0.08, "min": 0.65, "max": 0.92, "source": "FAO/INFOODS v2.0"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 2.85,
        "color_hex": "#F7F3E9",
        "nutrients_per_100g": {
            "energy_kcal": 130.0, "protein_g": 2.7, "carbs_g": 28.2, "available_carbs_g": 27.8,
            "fiber_g": 0.4, "sugar_g": 0.1, "added_sugar_g": 0.0, "fat_g": 0.3,
            "saturated_fat_g": 0.08, "monounsaturated_fat_g": 0.09, "polyunsaturated_fat_g": 0.08,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 1.0, "potassium_mg": 35.0,
            "calcium_mg": 10.0, "magnesium_mg": 12.0, "iron_mg": 0.2, "zinc_mg": 0.49,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 0.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "sona_masoori_rice_cooked": {
        "name": "Steamed Sona Masoori / Parboiled Rice",
        "local_names": {"hi": "सादा चावल", "ta": "புழுங்கல் அரிசி சாதம்", "te": "సోనా మసూరి అన్నం", "ml": "ചോറ്", "kn": "ಅನ್ನ"},
        "food_group": "Grains & Cereals",
        "state": "cooked",
        "source": "IFCT 2017 A015",
        "density_g_cm3": {"mean": 0.82, "std": 0.07, "min": 0.70, "max": 0.95, "source": "FAO/INFOODS v2.0"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 2.75,
        "color_hex": "#F5F0E4",
        "nutrients_per_100g": {
            "energy_kcal": 126.0, "protein_g": 2.6, "carbs_g": 27.4, "available_carbs_g": 26.8,
            "fiber_g": 0.6, "sugar_g": 0.1, "added_sugar_g": 0.0, "fat_g": 0.25,
            "saturated_fat_g": 0.07, "monounsaturated_fat_g": 0.08, "polyunsaturated_fat_g": 0.07,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 2.0, "potassium_mg": 42.0,
            "calcium_mg": 11.0, "magnesium_mg": 14.0, "iron_mg": 0.35, "zinc_mg": 0.45,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 0.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "paneer_cooked": {
        "name": "Paneer (Indian Cottage Cheese)",
        "local_names": {"hi": "पनीर", "ta": "பன்னீர்", "te": "పనీర్", "bn": "পনির", "gu": "પનીર"},
        "food_group": "Dairy",
        "state": "cooked",
        "source": "IFCT 2017 L005",
        "density_g_cm3": {"mean": 1.06, "std": 0.05, "min": 0.98, "max": 1.15, "source": "FAO/INFOODS Dairy"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.92,
        "color_hex": "#F9F1DC",
        "nutrients_per_100g": {
            "energy_kcal": 265.0, "protein_g": 18.3, "carbs_g": 3.4, "available_carbs_g": 3.4,
            "fiber_g": 0.0, "sugar_g": 2.6, "added_sugar_g": 0.0, "fat_g": 20.8,
            "saturated_fat_g": 13.1, "monounsaturated_fat_g": 5.8, "polyunsaturated_fat_g": 0.7,
            "trans_fat_g": 0.4, "cholesterol_mg": 65.0, "sodium_mg": 22.0, "potassium_mg": 100.0,
            "calcium_mg": 476.0, "magnesium_mg": 24.0, "iron_mg": 0.2, "zinc_mg": 2.6,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 195.0, "vitamin_b12_ug": 0.8
        },
        "allergens": ["milk"]
    },
    "tofu_firm": {
        "name": "Firm Tofu",
        "local_names": {"hi": "टोफू", "ja": "木綿豆腐"},
        "food_group": "Legumes & Soy",
        "state": "cooked",
        "source": "USDA FDC #16427",
        "density_g_cm3": {"mean": 1.04, "std": 0.04, "min": 0.96, "max": 1.10, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.90,
        "color_hex": "#F5ECD7",
        "nutrients_per_100g": {
            "energy_kcal": 144.0, "protein_g": 17.3, "carbs_g": 2.8, "available_carbs_g": 0.5,
            "fiber_g": 2.3, "sugar_g": 0.6, "added_sugar_g": 0.0, "fat_g": 8.7,
            "saturated_fat_g": 1.3, "monounsaturated_fat_g": 1.9, "polyunsaturated_fat_g": 4.9,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 14.0, "potassium_mg": 237.0,
            "calcium_mg": 683.0, "magnesium_mg": 58.0, "iron_mg": 2.7, "zinc_mg": 1.6,
            "vitamin_c_mg": 0.2, "vitamin_a_ug": 0.0, "vitamin_b12_ug": 0.0
        },
        "allergens": ["soy"]
    },
    "chicken_cooked": {
        "name": "Cooked Chicken (Thigh/Breast Mix, Boneless)",
        "local_names": {"hi": "चिकन", "ta": "கோழி இறைச்சி", "te": "చికెన్", "bn": "মুরগির মাংস"},
        "food_group": "Poultry",
        "state": "cooked",
        "source": "USDA FDC #05094 / IFCT 2017",
        "density_g_cm3": {"mean": 1.05, "std": 0.06, "min": 0.95, "max": 1.14, "source": "FAO/INFOODS"},
        "edible_fraction": 0.85,
        "raw_to_cooked_yield": 0.74,
        "color_hex": "#D8A47F",
        "nutrients_per_100g": {
            "energy_kcal": 195.0, "protein_g": 27.3, "carbs_g": 0.0, "available_carbs_g": 0.0,
            "fiber_g": 0.0, "sugar_g": 0.0, "added_sugar_g": 0.0, "fat_g": 8.8,
            "saturated_fat_g": 2.4, "monounsaturated_fat_g": 3.4, "polyunsaturated_fat_g": 2.0,
            "trans_fat_g": 0.05, "cholesterol_mg": 95.0, "sodium_mg": 82.0, "potassium_mg": 245.0,
            "calcium_mg": 13.0, "magnesium_mg": 25.0, "iron_mg": 1.1, "zinc_mg": 1.9,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 21.0, "vitamin_b12_ug": 0.4
        },
        "allergens": []
    },
    "tomato_onion_gravy_base": {
        "name": "Tomato-Onion Makhani Gravy Base (Emulsified)",
        "local_names": {"hi": "मखनी ग्रेवी", "ta": "தக்காளி வெங்காய கிரேவி"},
        "food_group": "Gravies & Sauces",
        "state": "cooked",
        "source": "INDB 2024 / Calibrated Recipe Distribution",
        "density_g_cm3": {"mean": 1.04, "std": 0.05, "min": 0.96, "max": 1.12, "source": "PiattoAI Measured Gravy"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.78,
        "color_hex": "#C85A32",
        "nutrients_per_100g": {
            "energy_kcal": 118.0, "protein_g": 2.2, "carbs_g": 8.8, "available_carbs_g": 7.1,
            "fiber_g": 1.7, "sugar_g": 4.8, "added_sugar_g": 1.2, "fat_g": 8.4,
            "saturated_fat_g": 3.9, "monounsaturated_fat_g": 2.9, "polyunsaturated_fat_g": 1.1,
            "trans_fat_g": 0.1, "cholesterol_mg": 16.0, "sodium_mg": 410.0, "potassium_mg": 260.0,
            "calcium_mg": 38.0, "magnesium_mg": 22.0, "iron_mg": 0.9, "zinc_mg": 0.4,
            "vitamin_c_mg": 11.0, "vitamin_a_ug": 92.0, "vitamin_b12_ug": 0.05
        },
        "allergens": ["milk", "tree_nuts"]
    },
    "cashew_cream_emulsion": {
        "name": "Cashew & Dairy Cream Enrichment (Hidden Gravy Component)",
        "local_names": {"hi": "काजू क्रीम पेस्ट"},
        "food_group": "Nuts & Dairy",
        "state": "cooked",
        "source": "IFCT 2017 / USDA FDC",
        "density_g_cm3": {"mean": 1.01, "std": 0.04, "min": 0.95, "max": 1.08, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#F1DFC4",
        "nutrients_per_100g": {
            "energy_kcal": 340.0, "protein_g": 8.4, "carbs_g": 14.5, "available_carbs_g": 13.0,
            "fiber_g": 1.5, "sugar_g": 3.8, "added_sugar_g": 0.0, "fat_g": 28.5,
            "saturated_fat_g": 13.8, "monounsaturated_fat_g": 11.2, "polyunsaturated_fat_g": 2.6,
            "trans_fat_g": 0.2, "cholesterol_mg": 45.0, "sodium_mg": 28.0, "potassium_mg": 320.0,
            "calcium_mg": 52.0, "magnesium_mg": 120.0, "iron_mg": 2.8, "zinc_mg": 2.4,
            "vitamin_c_mg": 0.5, "vitamin_a_ug": 160.0, "vitamin_b12_ug": 0.2
        },
        "allergens": ["milk", "tree_nuts"]
    },
    "cooking_oil_ghee": {
        "name": "Cooking Oil / Ghee (Retained Lipid)",
        "local_names": {"hi": "घी / तेल", "ta": "நெய் / எண்ணெய்", "te": "నెయ్యి / నూనె"},
        "food_group": "Fats & Oils",
        "state": "cooked",
        "source": "IFCT 2017 / USDA FDC #04053",
        "density_g_cm3": {"mean": 0.91, "std": 0.02, "min": 0.89, "max": 0.93, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#E3B23C",
        "nutrients_per_100g": {
            "energy_kcal": 884.0, "protein_g": 0.0, "carbs_g": 0.0, "available_carbs_g": 0.0,
            "fiber_g": 0.0, "sugar_g": 0.0, "added_sugar_g": 0.0, "fat_g": 99.5,
            "saturated_fat_g": 38.0, "monounsaturated_fat_g": 39.0, "polyunsaturated_fat_g": 18.0,
            "trans_fat_g": 1.2, "cholesterol_mg": 120.0, "sodium_mg": 0.0, "potassium_mg": 0.0,
            "calcium_mg": 0.0, "magnesium_mg": 0.0, "iron_mg": 0.0, "zinc_mg": 0.0,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 420.0, "vitamin_b12_ug": 0.0
        },
        "allergens": ["milk"]
    },
    "sambar_south_indian": {
        "name": "South Indian Toor Dal Sambar",
        "local_names": {"ta": "சாம்பார்", "te": "సాంబార్", "ml": "സാമ്പാർ", "kn": "ಸಾಂಬಾರ್", "hi": "सांभर"},
        "food_group": "Lentils & Stews",
        "state": "cooked",
        "source": "INDB 2024 / IFCT 2017",
        "density_g_cm3": {"mean": 1.05, "std": 0.04, "min": 0.99, "max": 1.12, "source": "FAO/INFOODS Soups"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 3.1,
        "color_hex": "#C47D2B",
        "nutrients_per_100g": {
            "energy_kcal": 68.0, "protein_g": 3.1, "carbs_g": 9.8, "available_carbs_g": 7.6,
            "fiber_g": 2.2, "sugar_g": 1.9, "added_sugar_g": 0.0, "fat_g": 1.8,
            "saturated_fat_g": 0.3, "monounsaturated_fat_g": 0.9, "polyunsaturated_fat_g": 0.5,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 340.0, "potassium_mg": 210.0,
            "calcium_mg": 32.0, "magnesium_mg": 26.0, "iron_mg": 1.1, "zinc_mg": 0.45,
            "vitamin_c_mg": 8.5, "vitamin_a_ug": 44.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "rasam_tamarind": {
        "name": "Tamil Pepper-Tamarind Rasam",
        "local_names": {"ta": "ரசம்", "te": "చారు", "kn": "ಸಾರು", "ml": "രസം"},
        "food_group": "Broths & Soups",
        "state": "cooked",
        "source": "INDB 2024",
        "density_g_cm3": {"mean": 1.01, "std": 0.02, "min": 0.99, "max": 1.04, "source": "FAO/INFOODS Liquids"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 4.2,
        "color_hex": "#A84A24",
        "nutrients_per_100g": {
            "energy_kcal": 28.0, "protein_g": 0.9, "carbs_g": 4.2, "available_carbs_g": 3.5,
            "fiber_g": 0.7, "sugar_g": 1.4, "added_sugar_g": 0.0, "fat_g": 0.8,
            "saturated_fat_g": 0.2, "monounsaturated_fat_g": 0.4, "polyunsaturated_fat_g": 0.2,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 310.0, "potassium_mg": 115.0,
            "calcium_mg": 18.0, "magnesium_mg": 14.0, "iron_mg": 0.6, "zinc_mg": 0.15,
            "vitamin_c_mg": 5.2, "vitamin_a_ug": 18.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "poriyal_beans_carrot": {
        "name": "Beans & Carrot Poriyal (Coconut Stir-Fry)",
        "local_names": {"ta": "பொரியல்", "ml": "തോരൻ", "kn": "ಪಲ್ಯ", "te": "వేపుడు"},
        "food_group": "Vegetables",
        "state": "cooked",
        "source": "INDB 2024 / IFCT 2017",
        "density_g_cm3": {"mean": 0.68, "std": 0.09, "min": 0.55, "max": 0.82, "source": "FAO/INFOODS Vegetables"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.86,
        "color_hex": "#5E8B4A",
        "nutrients_per_100g": {
            "energy_kcal": 82.0, "protein_g": 2.4, "carbs_g": 9.2, "available_carbs_g": 5.8,
            "fiber_g": 3.4, "sugar_g": 3.1, "added_sugar_g": 0.0, "fat_g": 4.1,
            "saturated_fat_g": 2.2, "monounsaturated_fat_g": 1.1, "polyunsaturated_fat_g": 0.6,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 240.0, "potassium_mg": 270.0,
            "calcium_mg": 42.0, "magnesium_mg": 28.0, "iron_mg": 1.0, "zinc_mg": 0.35,
            "vitamin_c_mg": 11.4, "vitamin_a_ug": 280.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "curd_dahi": {
        "name": "Plain Yogurt / Curd (Dahi)",
        "local_names": {"hi": "दही", "ta": "தயிர்", "te": "పెరుగు", "bn": "দই", "mr": "दही"},
        "food_group": "Dairy",
        "state": "ready",
        "source": "IFCT 2017 L003",
        "density_g_cm3": {"mean": 1.03, "std": 0.03, "min": 0.99, "max": 1.08, "source": "FAO/INFOODS Dairy"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#FBF9F4",
        "nutrients_per_100g": {
            "energy_kcal": 62.0, "protein_g": 3.5, "carbs_g": 4.7, "available_carbs_g": 4.7,
            "fiber_g": 0.0, "sugar_g": 4.6, "added_sugar_g": 0.0, "fat_g": 3.3,
            "saturated_fat_g": 2.1, "monounsaturated_fat_g": 0.9, "polyunsaturated_fat_g": 0.1,
            "trans_fat_g": 0.1, "cholesterol_mg": 13.0, "sodium_mg": 46.0, "potassium_mg": 155.0,
            "calcium_mg": 149.0, "magnesium_mg": 12.0, "iron_mg": 0.1, "zinc_mg": 0.59,
            "vitamin_c_mg": 0.5, "vitamin_a_ug": 27.0, "vitamin_b12_ug": 0.37
        },
        "allergens": ["milk"]
    },
    "coconut_chutney": {
        "name": "Fresh Coconut Chutney",
        "local_names": {"ta": "தேங்காய் சட்னி", "te": "కొబ్బరి పచ్చడి", "kn": "ಕಾಯಿ ಚಟ್ನಿ", "hi": "नारियल चटनी"},
        "food_group": "Condiments & Chutneys",
        "state": "ready",
        "source": "INDB 2024",
        "density_g_cm3": {"mean": 0.98, "std": 0.06, "min": 0.88, "max": 1.06, "source": "PiattoAI Density"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#EDE8D8",
        "nutrients_per_100g": {
            "energy_kcal": 176.0, "protein_g": 3.4, "carbs_g": 9.1, "available_carbs_g": 5.3,
            "fiber_g": 3.8, "sugar_g": 2.4, "added_sugar_g": 0.0, "fat_g": 14.5,
            "saturated_fat_g": 11.8, "monounsaturated_fat_g": 1.4, "polyunsaturated_fat_g": 0.6,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 295.0, "potassium_mg": 225.0,
            "calcium_mg": 24.0, "magnesium_mg": 30.0, "iron_mg": 1.4, "zinc_mg": 0.6,
            "vitamin_c_mg": 3.2, "vitamin_a_ug": 12.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "dosa_fermented_crepe": {
        "name": "Fermented Rice-Lentil Dosa",
        "local_names": {"ta": "தோசை", "te": "దోస", "kn": "ದೋಸೆ", "ml": "ദോശ", "hi": "डोसा"},
        "food_group": "Grains & Fermented Breads",
        "state": "cooked",
        "source": "INDB 2024",
        "density_g_cm3": {"mean": 0.56, "std": 0.08, "min": 0.44, "max": 0.70, "source": "PiattoAI Density"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.85,
        "color_hex": "#D49B54",
        "nutrients_per_100g": {
            "energy_kcal": 168.0, "protein_g": 3.9, "carbs_g": 29.0, "available_carbs_g": 27.9,
            "fiber_g": 1.1, "sugar_g": 0.4, "added_sugar_g": 0.0, "fat_g": 3.7,
            "saturated_fat_g": 0.8, "monounsaturated_fat_g": 1.8, "polyunsaturated_fat_g": 0.9,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 290.0, "potassium_mg": 78.0,
            "calcium_mg": 16.0, "magnesium_mg": 20.0, "iron_mg": 0.8, "zinc_mg": 0.5,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 2.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "potato_masala_filling": {
        "name": "Spiced Potato Onion Masala",
        "local_names": {"ta": "உருளைக்கிழங்கு மசாலா", "hi": "आलू मसाला"},
        "food_group": "Vegetables & Tubers",
        "state": "cooked",
        "source": "INDB 2024",
        "density_g_cm3": {"mean": 0.96, "std": 0.07, "min": 0.84, "max": 1.08, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.90,
        "color_hex": "#E3B842",
        "nutrients_per_100g": {
            "energy_kcal": 115.0, "protein_g": 2.1, "carbs_g": 17.5, "available_carbs_g": 15.6,
            "fiber_g": 1.9, "sugar_g": 1.6, "added_sugar_g": 0.0, "fat_g": 4.0,
            "saturated_fat_g": 0.7, "monounsaturated_fat_g": 2.1, "polyunsaturated_fat_g": 1.0,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 320.0, "potassium_mg": 330.0,
            "calcium_mg": 19.0, "magnesium_mg": 21.0, "iron_mg": 0.8, "zinc_mg": 0.3,
            "vitamin_c_mg": 9.2, "vitamin_a_ug": 16.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "brioche_burger_bun": {
        "name": "Toasted Brioche Burger Bun",
        "local_names": {"fr": "Pain brioché", "hi": "बर्गर बन"},
        "food_group": "Bakery & Breads",
        "state": "baked",
        "source": "USDA FDC #18350",
        "density_g_cm3": {"mean": 0.34, "std": 0.05, "min": 0.26, "max": 0.44, "source": "FAO/INFOODS Bakery"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.88,
        "color_hex": "#C98A42",
        "nutrients_per_100g": {
            "energy_kcal": 308.0, "protein_g": 9.4, "carbs_g": 51.0, "available_carbs_g": 48.8,
            "fiber_g": 2.2, "sugar_g": 8.4, "added_sugar_g": 6.5, "fat_g": 7.4,
            "saturated_fat_g": 3.4, "monounsaturated_fat_g": 2.4, "polyunsaturated_fat_g": 1.1,
            "trans_fat_g": 0.1, "cholesterol_mg": 38.0, "sodium_mg": 470.0, "potassium_mg": 128.0,
            "calcium_mg": 112.0, "magnesium_mg": 24.0, "iron_mg": 3.1, "zinc_mg": 0.8,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 45.0, "vitamin_b12_ug": 0.2
        },
        "allergens": ["wheat", "gluten", "egg", "milk"]
    },
    "beef_smash_patty": {
        "name": "Seared Beef Smash Patty (80/20)",
        "local_names": {"es": "Carne de res a la plancha"},
        "food_group": "Meat",
        "state": "cooked",
        "source": "USDA FDC #23573",
        "density_g_cm3": {"mean": 1.03, "std": 0.05, "min": 0.94, "max": 1.12, "source": "FAO/INFOODS Meat"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.72,
        "color_hex": "#6E3F2B",
        "nutrients_per_100g": {
            "energy_kcal": 254.0, "protein_g": 25.8, "carbs_g": 0.0, "available_carbs_g": 0.0,
            "fiber_g": 0.0, "sugar_g": 0.0, "added_sugar_g": 0.0, "fat_g": 16.5,
            "saturated_fat_g": 6.5, "monounsaturated_fat_g": 7.4, "polyunsaturated_fat_g": 0.6,
            "trans_fat_g": 0.9, "cholesterol_mg": 88.0, "sodium_mg": 385.0, "potassium_mg": 318.0,
            "calcium_mg": 18.0, "magnesium_mg": 21.0, "iron_mg": 2.6, "zinc_mg": 6.3,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 7.0, "vitamin_b12_ug": 2.6
        },
        "allergens": []
    },
    "cheddar_cheese_slice": {
        "name": "Aged Cheddar Cheese Slice",
        "local_names": {"hi": "चेडर चीज़"},
        "food_group": "Dairy",
        "state": "ready",
        "source": "USDA FDC #01009",
        "density_g_cm3": {"mean": 1.08, "std": 0.03, "min": 1.03, "max": 1.14, "source": "FAO/INFOODS Dairy"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#E69F24",
        "nutrients_per_100g": {
            "energy_kcal": 403.0, "protein_g": 24.9, "carbs_g": 1.3, "available_carbs_g": 1.3,
            "fiber_g": 0.0, "sugar_g": 0.5, "added_sugar_g": 0.0, "fat_g": 33.1,
            "saturated_fat_g": 21.1, "monounsaturated_fat_g": 9.4, "polyunsaturated_fat_g": 0.9,
            "trans_fat_g": 1.1, "cholesterol_mg": 105.0, "sodium_mg": 621.0, "potassium_mg": 98.0,
            "calcium_mg": 721.0, "magnesium_mg": 28.0, "iron_mg": 0.7, "zinc_mg": 3.1,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 265.0, "vitamin_b12_ug": 0.83
        },
        "allergens": ["milk"]
    },
    "fresh_lettuce_tomato": {
        "name": "Crisp Lettuce, Tomato & Pickles",
        "local_names": {"hi": "सलाद पत्ते और टमाटर"},
        "food_group": "Vegetables",
        "state": "raw",
        "source": "USDA FDC #11252 / #11529",
        "density_g_cm3": {"mean": 0.52, "std": 0.10, "min": 0.36, "max": 0.70, "source": "FAO/INFOODS Produce"},
        "edible_fraction": 0.95,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#6BA347",
        "nutrients_per_100g": {
            "energy_kcal": 17.0, "protein_g": 1.0, "carbs_g": 3.5, "available_carbs_g": 2.2,
            "fiber_g": 1.3, "sugar_g": 2.1, "added_sugar_g": 0.0, "fat_g": 0.2,
            "saturated_fat_g": 0.03, "monounsaturated_fat_g": 0.02, "polyunsaturated_fat_g": 0.08,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 145.0, "potassium_mg": 215.0,
            "calcium_mg": 18.0, "magnesium_mg": 11.0, "iron_mg": 0.4, "zinc_mg": 0.2,
            "vitamin_c_mg": 12.5, "vitamin_a_ug": 68.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "burger_house_sauce": {
        "name": "Creamy Burger Sauce (Mayo-Mustard-Relish)",
        "local_names": {"hi": "बर्गर सॉस"},
        "food_group": "Sauces & Dressings",
        "state": "ready",
        "source": "USDA FDC #04025",
        "density_g_cm3": {"mean": 0.96, "std": 0.04, "min": 0.90, "max": 1.02, "source": "FAO/INFOODS Sauces"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#E39B62",
        "nutrients_per_100g": {
            "energy_kcal": 490.0, "protein_g": 1.1, "carbs_g": 9.8, "available_carbs_g": 9.4,
            "fiber_g": 0.4, "sugar_g": 7.5, "added_sugar_g": 6.2, "fat_g": 50.2,
            "saturated_fat_g": 7.8, "monounsaturated_fat_g": 11.4, "polyunsaturated_fat_g": 29.5,
            "trans_fat_g": 0.1, "cholesterol_mg": 34.0, "sodium_mg": 780.0, "potassium_mg": 55.0,
            "calcium_mg": 12.0, "magnesium_mg": 4.0, "iron_mg": 0.3, "zinc_mg": 0.2,
            "vitamin_c_mg": 0.8, "vitamin_a_ug": 18.0, "vitamin_b12_ug": 0.1
        },
        "allergens": ["egg", "mustard"]
    },
    "chocolate_sponge_cake": {
        "name": "Dark Chocolate Sponge Layer",
        "local_names": {"hi": "चॉकलेट केक स्पंज"},
        "food_group": "Desserts & Bakery",
        "state": "baked",
        "source": "USDA FDC #18101",
        "density_g_cm3": {"mean": 0.48, "std": 0.06, "min": 0.38, "max": 0.58, "source": "FAO/INFOODS Bakery"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.87,
        "color_hex": "#4B2E22",
        "nutrients_per_100g": {
            "energy_kcal": 362.0, "protein_g": 5.3, "carbs_g": 52.4, "available_carbs_g": 49.6,
            "fiber_g": 2.8, "sugar_g": 31.0, "added_sugar_g": 29.5, "fat_g": 15.1,
            "saturated_fat_g": 6.2, "monounsaturated_fat_g": 5.9, "polyunsaturated_fat_g": 2.2,
            "trans_fat_g": 0.2, "cholesterol_mg": 48.0, "sodium_mg": 315.0, "potassium_mg": 210.0,
            "calcium_mg": 58.0, "magnesium_mg": 46.0, "iron_mg": 2.4, "zinc_mg": 0.9,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 42.0, "vitamin_b12_ug": 0.18
        },
        "allergens": ["wheat", "gluten", "egg", "milk"]
    },
    "dark_chocolate_ganache": {
        "name": "Dark Chocolate Truffle Ganache",
        "local_names": {"fr": "Ganache au chocolat"},
        "food_group": "Desserts & Confectionery",
        "state": "ready",
        "source": "USDA FDC #19904 / #01053",
        "density_g_cm3": {"mean": 1.12, "std": 0.05, "min": 1.04, "max": 1.20, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#2E1A12",
        "nutrients_per_100g": {
            "energy_kcal": 458.0, "protein_g": 4.9, "carbs_g": 33.0, "available_carbs_g": 27.2,
            "fiber_g": 5.8, "sugar_g": 24.5, "added_sugar_g": 22.0, "fat_g": 35.4,
            "saturated_fat_g": 21.8, "monounsaturated_fat_g": 11.2, "polyunsaturated_fat_g": 1.2,
            "trans_fat_g": 0.2, "cholesterol_mg": 44.0, "sodium_mg": 32.0, "potassium_mg": 390.0,
            "calcium_mg": 68.0, "magnesium_mg": 118.0, "iron_mg": 5.4, "zinc_mg": 1.8,
            "vitamin_c_mg": 0.2, "vitamin_a_ug": 135.0, "vitamin_b12_ug": 0.1
        },
        "allergens": ["milk", "soy"]
    },
    "dal_tadka_cooked": {
        "name": "Yellow Dal Tadka (Tempered Toor/Moong Lentils)",
        "local_names": {"hi": "दाल तड़का", "pa": "ਦਾਲ ਤੜਕਾ", "bn": "ডাল"},
        "food_group": "Lentils & Legumes",
        "state": "cooked",
        "source": "INDB 2024 / IFCT 2017",
        "density_g_cm3": {"mean": 1.06, "std": 0.05, "min": 0.98, "max": 1.15, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 3.0,
        "color_hex": "#D9A438",
        "nutrients_per_100g": {
            "energy_kcal": 112.0, "protein_g": 5.8, "carbs_g": 14.8, "available_carbs_g": 10.9,
            "fiber_g": 3.9, "sugar_g": 1.1, "added_sugar_g": 0.0, "fat_g": 3.4,
            "saturated_fat_g": 1.4, "monounsaturated_fat_g": 1.2, "polyunsaturated_fat_g": 0.6,
            "trans_fat_g": 0.05, "cholesterol_mg": 6.0, "sodium_mg": 335.0, "potassium_mg": 285.0,
            "calcium_mg": 28.0, "magnesium_mg": 34.0, "iron_mg": 1.9, "zinc_mg": 0.85,
            "vitamin_c_mg": 3.5, "vitamin_a_ug": 28.0, "vitamin_b12_ug": 0.0
        },
        "allergens": ["milk"]
    },
    "whole_wheat_roti": {
        "name": "Whole Wheat Phulka / Chapati",
        "local_names": {"hi": "रोटी / चपाती", "ta": "சப்பாத்தி", "mr": "पोळी", "gu": "રોટલી"},
        "food_group": "Grains & Flatbreads",
        "state": "cooked",
        "source": "IFCT 2017 / INDB 2024",
        "density_g_cm3": {"mean": 0.62, "std": 0.07, "min": 0.52, "max": 0.74, "source": "PiattoAI Density"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.38,
        "color_hex": "#D9B98B",
        "nutrients_per_100g": {
            "energy_kcal": 248.0, "protein_g": 8.4, "carbs_g": 48.2, "available_carbs_g": 41.0,
            "fiber_g": 7.2, "sugar_g": 1.2, "added_sugar_g": 0.0, "fat_g": 2.4,
            "saturated_fat_g": 0.5, "monounsaturated_fat_g": 0.6, "polyunsaturated_fat_g": 1.1,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 210.0, "potassium_mg": 240.0,
            "calcium_mg": 29.0, "magnesium_mg": 86.0, "iron_mg": 2.8, "zinc_mg": 1.9,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 0.0, "vitamin_b12_ug": 0.0
        },
        "allergens": ["wheat", "gluten"]
    },
    "pizza_dough_crust": {
        "name": "Neapolitan Wood-Fired Pizza Crust",
        "local_names": {"it": "Impasto per pizza napoletana"},
        "food_group": "Bakery & Breads",
        "state": "baked",
        "source": "USDA FDC #21299",
        "density_g_cm3": {"mean": 0.45, "std": 0.06, "min": 0.36, "max": 0.56, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.88,
        "color_hex": "#D9B27C",
        "nutrients_per_100g": {
            "energy_kcal": 266.0, "protein_g": 9.1, "carbs_g": 52.0, "available_carbs_g": 49.7,
            "fiber_g": 2.3, "sugar_g": 2.1, "added_sugar_g": 0.5, "fat_g": 2.4,
            "saturated_fat_g": 0.4, "monounsaturated_fat_g": 1.3, "polyunsaturated_fat_g": 0.5,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 540.0, "potassium_mg": 115.0,
            "calcium_mg": 22.0, "magnesium_mg": 24.0, "iron_mg": 3.0, "zinc_mg": 0.8,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 0.0, "vitamin_b12_ug": 0.0
        },
        "allergens": ["wheat", "gluten"]
    },
    "san_marzano_tomato_sauce": {
        "name": "Crushed San Marzano Tomato Sauce",
        "local_names": {"it": "Salsa di pomodoro"},
        "food_group": "Sauces",
        "state": "cooked",
        "source": "USDA FDC #11549",
        "density_g_cm3": {"mean": 1.05, "std": 0.03, "min": 1.00, "max": 1.10, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.90,
        "color_hex": "#B83227",
        "nutrients_per_100g": {
            "energy_kcal": 34.0, "protein_g": 1.4, "carbs_g": 6.2, "available_carbs_g": 4.7,
            "fiber_g": 1.5, "sugar_g": 3.9, "added_sugar_g": 0.0, "fat_g": 0.5,
            "saturated_fat_g": 0.08, "monounsaturated_fat_g": 0.25, "polyunsaturated_fat_g": 0.12,
            "trans_fat_g": 0.0, "cholesterol_mg": 0.0, "sodium_mg": 260.0, "potassium_mg": 295.0,
            "calcium_mg": 18.0, "magnesium_mg": 15.0, "iron_mg": 0.8, "zinc_mg": 0.2,
            "vitamin_c_mg": 10.5, "vitamin_a_ug": 45.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    },
    "mozzarella_fresh": {
        "name": "Fresh Fior di Latte Mozzarella",
        "local_names": {"it": "Mozzarella fresca"},
        "food_group": "Dairy",
        "state": "ready",
        "source": "USDA FDC #01026",
        "density_g_cm3": {"mean": 1.05, "std": 0.04, "min": 0.98, "max": 1.12, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.95,
        "color_hex": "#FAF5E8",
        "nutrients_per_100g": {
            "energy_kcal": 280.0, "protein_g": 22.2, "carbs_g": 2.2, "available_carbs_g": 2.2,
            "fiber_g": 0.0, "sugar_g": 1.0, "added_sugar_g": 0.0, "fat_g": 20.4,
            "saturated_fat_g": 13.1, "monounsaturated_fat_g": 5.7, "polyunsaturated_fat_g": 0.7,
            "trans_fat_g": 0.4, "cholesterol_mg": 72.0, "sodium_mg": 415.0, "potassium_mg": 76.0,
            "calcium_mg": 505.0, "magnesium_mg": 20.0, "iron_mg": 0.4, "zinc_mg": 2.9,
            "vitamin_c_mg": 0.0, "vitamin_a_ug": 179.0, "vitamin_b12_ug": 2.2
        },
        "allergens": ["milk"]
    },
    "salmon_raw_sushi": {
        "name": "Atlantic Salmon Fillet (Sushi-Grade)",
        "local_names": {"ja": "サーモン / 鮭"},
        "food_group": "Seafood",
        "state": "raw",
        "source": "USDA FDC #15076",
        "density_g_cm3": {"mean": 1.05, "std": 0.03, "min": 1.00, "max": 1.10, "source": "FAO/INFOODS"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 1.0,
        "color_hex": "#EA7F5B",
        "nutrients_per_100g": {
            "energy_kcal": 208.0, "protein_g": 20.4, "carbs_g": 0.0, "available_carbs_g": 0.0,
            "fiber_g": 0.0, "sugar_g": 0.0, "added_sugar_g": 0.0, "fat_g": 13.4,
            "saturated_fat_g": 3.1, "monounsaturated_fat_g": 3.8, "polyunsaturated_fat_g": 3.9,
            "trans_fat_g": 0.0, "cholesterol_mg": 55.0, "sodium_mg": 59.0, "potassium_mg": 363.0,
            "calcium_mg": 9.0, "magnesium_mg": 27.0, "iron_mg": 0.3, "zinc_mg": 0.4,
            "vitamin_c_mg": 3.9, "vitamin_a_ug": 12.0, "vitamin_b12_ug": 3.2
        },
        "allergens": ["fish"]
    },
    "fried_onions_birista": {
        "name": "Caramelized Fried Onions (Birista) & Mint",
        "local_names": {"hi": "बिरिस्ता और पुदीना", "ur": "برستہ"},
        "food_group": "Aromatics & Garnishes",
        "state": "cooked",
        "source": "INDB 2024",
        "density_g_cm3": {"mean": 0.55, "std": 0.08, "min": 0.42, "max": 0.68, "source": "PiattoAI Density"},
        "edible_fraction": 1.0,
        "raw_to_cooked_yield": 0.40,
        "color_hex": "#7D4427",
        "nutrients_per_100g": {
            "energy_kcal": 295.0, "protein_g": 3.2, "carbs_g": 28.4, "available_carbs_g": 24.4,
            "fiber_g": 4.0, "sugar_g": 12.2, "added_sugar_g": 0.0, "fat_g": 18.8,
            "saturated_fat_g": 2.9, "monounsaturated_fat_g": 8.4, "polyunsaturated_fat_g": 6.8,
            "trans_fat_g": 0.1, "cholesterol_mg": 0.0, "sodium_mg": 95.0, "potassium_mg": 320.0,
            "calcium_mg": 48.0, "magnesium_mg": 24.0, "iron_mg": 1.3, "zinc_mg": 0.5,
            "vitamin_c_mg": 4.2, "vitamin_a_ug": 15.0, "vitamin_b12_ug": 0.0
        },
        "allergens": []
    }
}

# Cooking transformation retention and yield factors (USDA Table of Nutrient Retention Factors Release 6)
COOKING_METHODS: Dict[str, Dict[str, Any]] = {
    "steaming": {
        "label": "Steaming",
        "yield_multiplier": 1.02,
        "oil_absorption_g_per_100g": 0.0,
        "retention": {"vitamin_c_mg": 0.85, "protein_g": 0.99, "fat_g": 0.99, "carbs_g": 0.99, "potassium_mg": 0.92},
        "notes": "Minimal lipid addition; high water-soluble vitamin retention."
    },
    "boiling_simmering": {
        "label": "Boiling / Simmering",
        "yield_multiplier": 0.96,
        "oil_absorption_g_per_100g": 0.0,
        "retention": {"vitamin_c_mg": 0.65, "protein_g": 0.96, "fat_g": 0.95, "carbs_g": 0.97, "potassium_mg": 0.78},
        "notes": "Some water-soluble vitamins leach into broth (retained if liquid is consumed as gravy/sambar)."
    },
    "sauteing_pan_fry": {
        "label": "Sautéing / Pan-Frying (Tadka)",
        "yield_multiplier": 0.88,
        "oil_absorption_g_per_100g": 6.5,
        "retention": {"vitamin_c_mg": 0.75, "protein_g": 0.98, "fat_g": 1.0, "carbs_g": 0.98, "potassium_mg": 0.94},
        "notes": "Moderate moisture loss and surface lipid uptake; retained oil varies by pan temperature and batter."
    },
    "deep_frying": {
        "label": "Deep-Frying",
        "yield_multiplier": 0.78,
        "oil_absorption_g_per_100g": 14.0,
        "retention": {"vitamin_c_mg": 0.60, "protein_g": 0.95, "fat_g": 1.0, "carbs_g": 0.96, "potassium_mg": 0.90},
        "notes": "Significant moisture evaporation and 10–18% oil absorption depending on surface area and coating."
    },
    "baking_roasting": {
        "label": "Baking / Oven Roasting / Dum",
        "yield_multiplier": 0.86,
        "oil_absorption_g_per_100g": 2.0,
        "retention": {"vitamin_c_mg": 0.72, "protein_g": 0.98, "fat_g": 0.96, "carbs_g": 0.99, "potassium_mg": 0.95},
        "notes": "Dry-heat Maillard browning; lower lipid uptake than frying."
    },
    "grilling_tava": {
        "label": "Grilling / Tava Seared",
        "yield_multiplier": 0.80,
        "oil_absorption_g_per_100g": 3.0,
        "retention": {"vitamin_c_mg": 0.78, "protein_g": 0.97, "fat_g": 0.90, "carbs_g": 0.98, "potassium_mg": 0.93},
        "notes": "Rendered fat drips away from meats while surface searing concentrates flavors."
    },
    "raw_fresh": {
        "label": "Raw / Uncooked",
        "yield_multiplier": 1.0,
        "oil_absorption_g_per_100g": 0.0,
        "retention": {"vitamin_c_mg": 1.0, "protein_g": 1.0, "fat_g": 1.0, "carbs_g": 1.0, "potassium_mg": 1.0},
        "notes": "Baseline unheated composition."
    }
}

# Canonical Dishes with Global + Deep Regional Indian coverage, 2D regions, 3D geometry profiles,
# visual color/texture priors, and explicit epistemic provenance (observed vs inferred).
DISHES_DB: Dict[str, Dict[str, Any]] = {
    "south_indian_thali": {
        "id": "south_indian_thali",
        "name": "South Indian Traditional Thali",
        "alt_names": ["Tamil Meals", "Banana Leaf Sappadu", "South Indian Full Meals"],
        "local_names": {"ta": "தென்னிந்திய சாப்பாடு", "te": "దక్షిణ భారతీయ భోజనం", "ml": "സദ്യ", "hi": "दक्षिण भारतीय थाली"},
        "cuisine": "South Indian",
        "region": "Tamil Nadu & Kerala, India",
        "dish_family": "Multi-Dish Platter / Thali",
        "geometry_mode": "multi_container_thali",
        "is_gravy_rich": True,
        "cooking_method": "boiling_simmering",
        "plate_diameter_cm": 32.0,
        "typical_total_mass_g": 615.0,
        "visual_signature_hsv": [0.14, 0.42, 0.74],
        "similar_dishes": ["kerala_sadya", "north_indian_thali", "andhra_bhojanam"],
        "clarifying_questions": [
            {"id": "ghee_on_rice", "question": "Was ghee poured over the steamed rice?", "impact": "Changes energy by +45–90 kcal"},
            {"id": "rice_refill", "question": "Is this a single serving or did you take a second portion of rice?", "impact": "Affects carbohydrate mass by ±150g"}
        ],
        "components": [
            {"ingredient_id": "sona_masoori_rice_cooked", "label": "Steamed Parboiled Rice", "mass_g": 240.0, "mass_std_g": 28.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.22, 0.46, 0.56, 0.88], "layer_order": 0, "shape_3d": "mound", "pos_3d": [0.0, 0.0, 0.45], "radius_cm": 7.5, "height_cm": 4.2},
            {"ingredient_id": "sambar_south_indian", "label": "Toor Dal Sambar (Katori)", "mass_g": 135.0, "mass_std_g": 18.0, "visibility": "liquid_emulsion", "provenance": "recipe_inferred", "bbox_norm": [0.10, 0.12, 0.34, 0.38], "layer_order": 1, "shape_3d": "bowl_liquid", "pos_3d": [-1.35, 0.0, -0.95], "radius_cm": 4.2, "height_cm": 3.4},
            {"ingredient_id": "rasam_tamarind", "label": "Pepper-Tamarind Rasam (Katori)", "mass_g": 95.0, "mass_std_g": 14.0, "visibility": "liquid_emulsion", "provenance": "recipe_inferred", "bbox_norm": [0.38, 0.09, 0.61, 0.34], "layer_order": 2, "shape_3d": "bowl_liquid", "pos_3d": [0.0, 0.0, -1.15], "radius_cm": 3.9, "height_cm": 3.0},
            {"ingredient_id": "poriyal_beans_carrot", "label": "Beans-Carrot Poriyal", "mass_g": 70.0, "mass_std_g": 12.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.66, 0.14, 0.90, 0.40], "layer_order": 3, "shape_3d": "mound", "pos_3d": [1.35, 0.0, -0.85], "radius_cm": 4.1, "height_cm": 2.4},
            {"ingredient_id": "curd_dahi", "label": "Fresh Curd (Thayir)", "mass_g": 75.0, "mass_std_g": 10.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.66, 0.50, 0.90, 0.78], "layer_order": 4, "shape_3d": "bowl_liquid", "pos_3d": [1.45, 0.0, 0.55], "radius_cm": 3.8, "height_cm": 2.6}
        ],
        "recipe_candidates": [
            {"title": "Home-Style Tamil Nadu Daily Meals", "region": "Chennai / Thanjavur", "match_score": 0.91, "notes": "Light oil tadka, toor dal sambar with drumsticks/shallots, fresh curd."},
            {"title": "Restaurant South Indian Unlimited Meals", "region": "Urban South India", "match_score": 0.82, "notes": "Higher ghee usage, richer sambar, larger rice mound."}
        ]
    },
    "hyderabadi_chicken_biryani": {
        "id": "hyderabadi_chicken_biryani",
        "name": "Hyderabadi Chicken Dum Biryani",
        "alt_names": ["Kacchi Dum Biryani", "Chicken Biryani"],
        "local_names": {"hi": "हैदराबादी चिकन बिरयानी", "te": "హైదరాబాదీ చికెన్ బిర్యానీ", "ta": "ஹைதராபாத் சிக்கன் பிரியாணி"},
        "cuisine": "Hyderabadi / Deccani Indian",
        "region": "Telangana, India",
        "dish_family": "Spiced Layered Rice Dish",
        "geometry_mode": "volumetric_mixed_mound",
        "is_gravy_rich": False,
        "cooking_method": "baking_roasting",
        "plate_diameter_cm": 27.0,
        "typical_total_mass_g": 445.0,
        "visual_signature_hsv": [0.09, 0.55, 0.72],
        "similar_dishes": ["lucknowi_awadhi_biryani", "ambur_biryani", "chicken_pulao", "kolkata_biryani"],
        "clarifying_questions": [
            {"id": "bone_in", "question": "Does the chicken include bone-in pieces?", "impact": "Bone-in reduces edible meat mass by ~15–22%"},
            {"id": "oil_style", "question": "Is this home-cooked or restaurant-style dum biryani?", "impact": "Restaurant biryani typically retains 15–25g more ghee/oil"}
        ],
        "components": [
            {"ingredient_id": "basmati_rice_cooked", "label": "Saffron-Spiced Long-Grain Basmati Rice", "mass_g": 265.0, "mass_std_g": 32.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.14, 0.16, 0.86, 0.84], "layer_order": 0, "shape_3d": "mound", "pos_3d": [0.0, 0.0, 0.0], "radius_cm": 8.8, "height_cm": 5.4},
            {"ingredient_id": "chicken_cooked", "label": "Marinated Dum Chicken Pieces", "mass_g": 115.0, "mass_std_g": 24.0, "visibility": "partially_occluded", "provenance": "visually_estimated", "bbox_norm": [0.30, 0.28, 0.72, 0.68], "layer_order": 1, "shape_3d": "chunks_embedded", "pos_3d": [0.15, 0.35, -0.1], "radius_cm": 3.4, "height_cm": 2.2},
            {"ingredient_id": "fried_onions_birista", "label": "Caramelized Birista Onions & Mint", "mass_g": 30.0, "mass_std_g": 8.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.26, 0.20, 0.74, 0.45], "layer_order": 2, "shape_3d": "garnish_scatter", "pos_3d": [0.0, 0.95, 0.0], "radius_cm": 5.8, "height_cm": 0.6},
            {"ingredient_id": "cooking_oil_ghee", "label": "Absorbed Dum Ghee & Marinade Oil", "mass_g": 15.0, "mass_std_g": 6.5, "visibility": "hidden_dissolved", "provenance": "recipe_inferred", "bbox_norm": [0.22, 0.25, 0.78, 0.75], "layer_order": 3, "shape_3d": "illustrative_emulsion", "pos_3d": [0.0, 0.15, 0.0], "radius_cm": 6.0, "height_cm": 0.4},
            {"ingredient_id": "curd_dahi", "label": "Marinade Yogurt & Side Raita", "mass_g": 20.0, "mass_std_g": 7.0, "visibility": "hidden_dissolved", "provenance": "recipe_inferred", "bbox_norm": [0.72, 0.10, 0.94, 0.34], "layer_order": 4, "shape_3d": "bowl_liquid", "pos_3d": [1.85, 0.0, -1.0], "radius_cm": 3.0, "height_cm": 1.8}
        ],
        "recipe_candidates": [
            {"title": "Hyderabadi Kacchi Chicken Dum Biryani", "region": "Hyderabad, Telangana", "match_score": 0.93, "notes": "Raw marinated chicken layered under 70%-cooked basmati rice with birista, saffron milk, and ghee."},
            {"title": "Ambur / Dindigul Seeraga Samba Biryani", "region": "Tamil Nadu", "match_score": 0.68, "notes": "Short-grain seeraga samba rice with red chili paste; visually darker grain texture."}
        ]
    },
    "paneer_butter_masala": {
        "id": "paneer_butter_masala",
        "name": "Paneer Butter Masala (with Roti)",
        "alt_names": ["Paneer Makhani", "Shahi Paneer", "Kadai Paneer"],
        "local_names": {"hi": "पनीर बटर मसाला", "pa": "ਪਨੀਰ ਮੱਖਣੀ", "ta": "பன்னீர் பட்டர் மசாலா"},
        "cuisine": "North Indian / Punjabi",
        "region": "Punjab & Delhi, India",
        "dish_family": "Rich Emulsified Curry",
        "geometry_mode": "volumetric_gravy_bowl",
        "is_gravy_rich": True,
        "cooking_method": "sauteing_pan_fry",
        "plate_diameter_cm": 24.0,
        "typical_total_mass_g": 370.0,
        "visual_signature_hsv": [0.05, 0.76, 0.75],
        "similar_dishes": ["shahi_paneer", "tofu_tikka_masala", "butter_chicken", "paneer_tikka_masala"],
        "clarifying_questions": [
            {"id": "protein_identity", "question": "Are the cubes paneer, tofu, or chicken?", "impact": "Paneer vs Tofu changes saturated fat by ~11g/100g"},
            {"id": "cream_cashew", "question": "Is this restaurant-style (heavy butter & cashew cream) or light home-style?", "impact": "Restaurant makhani gravy can double lipid calories (+140 kcal)"}
        ],
        "components": [
            {"ingredient_id": "paneer_cooked", "label": "Visible Paneer Cubes", "mass_g": 110.0, "mass_std_g": 18.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.24, 0.26, 0.76, 0.74], "layer_order": 1, "shape_3d": "cubes_in_gravy", "pos_3d": [0.0, 0.45, 0.0], "radius_cm": 5.2, "height_cm": 2.4},
            {"ingredient_id": "tomato_onion_gravy_base", "label": "Emulsified Tomato-Onion Makhani Gravy", "mass_g": 145.0, "mass_std_g": 24.0, "visibility": "liquid_emulsion", "provenance": "recipe_inferred", "bbox_norm": [0.16, 0.18, 0.84, 0.82], "layer_order": 0, "shape_3d": "bowl_liquid", "pos_3d": [0.0, 0.0, 0.0], "radius_cm": 6.8, "height_cm": 4.2},
            {"ingredient_id": "cashew_cream_emulsion", "label": "Inferred Cashew-Cream Base (Dissolved)", "mass_g": 32.0, "mass_std_g": 11.0, "visibility": "hidden_dissolved", "provenance": "recipe_inferred", "bbox_norm": [0.22, 0.22, 0.78, 0.78], "layer_order": 2, "shape_3d": "illustrative_emulsion", "pos_3d": [0.0, 0.22, 0.0], "radius_cm": 6.4, "height_cm": 1.1},
            {"ingredient_id": "cooking_oil_ghee", "label": "Inferred Butter & Oil Separation", "mass_g": 13.0, "mass_std_g": 5.5, "visibility": "surface_cue_inferred", "provenance": "recipe_inferred", "bbox_norm": [0.26, 0.28, 0.74, 0.70], "layer_order": 3, "shape_3d": "surface_sheen", "pos_3d": [0.0, 0.88, 0.0], "radius_cm": 6.6, "height_cm": 0.15},
            {"ingredient_id": "whole_wheat_roti", "label": "Whole Wheat Phulka (2 pcs)", "mass_g": 70.0, "mass_std_g": 10.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.68, 0.56, 0.96, 0.92], "layer_order": 4, "shape_3d": "flat_disc", "pos_3d": [2.0, 0.0, 0.6], "radius_cm": 6.2, "height_cm": 0.6}
        ],
        "recipe_candidates": [
            {"title": "Restaurant-Style Paneer Makhani", "region": "Delhi / Punjab", "match_score": 0.90, "notes": "Pureed roma tomatoes, soaked cashews, butter finish, kasuri methi, heavy cream swirl."},
            {"title": "Home-Style Light Paneer Tomato Gravy", "region": "Pan-India Home Cooking", "match_score": 0.79, "notes": "Minimal butter, milk instead of cream, onion-tomato masala base."}
        ]
    },
    "gourmet_smash_burger": {
        "id": "gourmet_smash_burger",
        "name": "Gourmet Double Cheese Smash Burger",
        "alt_names": ["Cheeseburger", "Artisan Smash Burger"],
        "local_names": {"hi": "चीज़ बर्गर", "es": "Hamburguesa con queso"},
        "cuisine": "American",
        "region": "United States / Global",
        "dish_family": "Layered Sandwich / Burger",
        "geometry_mode": "layered_exploded",
        "is_gravy_rich": False,
        "cooking_method": "grilling_tava",
        "plate_diameter_cm": 24.0,
        "typical_total_mass_g": 282.0,
        "visual_signature_hsv": [0.08, 0.58, 0.62],
        "similar_dishes": ["veggie_bean_burger", "chicken_burger", "club_sandwich"],
        "clarifying_questions": [
            {"id": "patty_type", "question": "Is the patty beef, plant-based, or spiced chicken/lamb?", "impact": "Alters saturated fat, iron, and B12 significantly"},
            {"id": "hidden_sauce", "question": "Is there mayonnaise or special sauce on both buns?", "impact": "Adds ~75–140 kcal depending on portion"}
        ],
        "components": [
            {"ingredient_id": "brioche_burger_bun", "label": "Brioche Crown & Heel Bun", "mass_g": 78.0, "mass_std_g": 8.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.20, 0.14, 0.80, 0.86], "layer_order": 0, "shape_3d": "burger_bun_pair", "pos_3d": [0.0, 0.0, 0.0], "radius_cm": 5.4, "height_cm": 4.2},
            {"ingredient_id": "beef_smash_patty", "label": "Seared Beef Smash Patty", "mass_g": 115.0, "mass_std_g": 16.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.22, 0.42, 0.78, 0.64], "layer_order": 1, "shape_3d": "cylinder_layer", "pos_3d": [0.0, 0.55, 0.0], "radius_cm": 5.5, "height_cm": 1.6},
            {"ingredient_id": "cheddar_cheese_slice", "label": "Melted Aged Cheddar", "mass_g": 28.0, "mass_std_g": 4.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.24, 0.36, 0.76, 0.48], "layer_order": 2, "shape_3d": "square_slice_layer", "pos_3d": [0.0, 0.92, 0.0], "radius_cm": 5.2, "height_cm": 0.35},
            {"ingredient_id": "fresh_lettuce_tomato", "label": "Crisp Lettuce, Tomato & Pickles", "mass_g": 41.0, "mass_std_g": 7.0, "visibility": "partially_occluded", "provenance": "visually_estimated", "bbox_norm": [0.23, 0.30, 0.77, 0.42], "layer_order": 3, "shape_3d": "disc_layer", "pos_3d": [0.0, 1.18, 0.0], "radius_cm": 5.1, "height_cm": 0.85},
            {"ingredient_id": "burger_house_sauce", "label": "House Burger Sauce (Concealed)", "mass_g": 20.0, "mass_std_g": 6.0, "visibility": "hidden_dissolved", "provenance": "recipe_inferred", "bbox_norm": [0.28, 0.34, 0.72, 0.46], "layer_order": 4, "shape_3d": "sauce_layer", "pos_3d": [0.0, 1.48, 0.0], "radius_cm": 4.6, "height_cm": 0.25}
        ],
        "recipe_candidates": [
            {"title": "Classic American Double Smash Cheeseburger", "region": "United States", "match_score": 0.94, "notes": "80/20 seared patties, toasted brioche, cheddar, lettuce, tomato, mayo-relish sauce."},
            {"title": "Plant-Based Impossible/Beyond Cheeseburger", "region": "Global", "match_score": 0.71, "notes": "Visually similar seared crust; requires user confirmation for soy/pea protein vs beef."}
        ]
    },
    "masala_dosa_combo": {
        "id": "masala_dosa_combo",
        "name": "Crispy Masala Dosa with Sambar & Coconut Chutney",
        "alt_names": ["Mysore Masala Dosa", "Ghee Roast Masala Dosa"],
        "local_names": {"ta": "மசாலா தோசை", "kn": "ಮಸಾಲೆ ದೋಸೆ", "te": "మసాలా దోస", "hi": "मसाला डोसा"},
        "cuisine": "South Indian",
        "region": "Karnataka & Tamil Nadu, India",
        "dish_family": "Fermented Crepe & Accompaniments",
        "geometry_mode": "multi_container_thali",
        "is_gravy_rich": True,
        "cooking_method": "grilling_tava",
        "plate_diameter_cm": 34.0,
        "typical_total_mass_g": 385.0,
        "visual_signature_hsv": [0.11, 0.52, 0.76],
        "similar_dishes": ["plain_dosa", "rava_dosa", "pesarattu", "set_dosa"],
        "clarifying_questions": [
            {"id": "ghee_roast", "question": "Was this prepared as a ghee roast or standard oil dosa?", "impact": "Ghee roast adds ~8–15g butterfat (+70–135 kcal)"}
        ],
        "components": [
            {"ingredient_id": "dosa_fermented_crepe", "label": "Fermented Rice-Lentil Dosa Crepe", "mass_g": 135.0, "mass_std_g": 18.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.10, 0.35, 0.88, 0.86], "layer_order": 0, "shape_3d": "rolled_cone", "pos_3d": [-0.3, 0.0, 0.4], "radius_cm": 11.0, "height_cm": 3.5},
            {"ingredient_id": "potato_masala_filling", "label": "Spiced Potato-Onion Filling (Concealed)", "mass_g": 95.0, "mass_std_g": 16.0, "visibility": "partially_occluded", "provenance": "recipe_inferred", "bbox_norm": [0.30, 0.48, 0.68, 0.72], "layer_order": 1, "shape_3d": "mound", "pos_3d": [-0.3, 0.3, 0.4], "radius_cm": 4.2, "height_cm": 2.4},
            {"ingredient_id": "sambar_south_indian", "label": "Hotel-Style Toor Dal Sambar", "mass_g": 110.0, "mass_std_g": 15.0, "visibility": "liquid_emulsion", "provenance": "recipe_inferred", "bbox_norm": [0.12, 0.08, 0.42, 0.34], "layer_order": 2, "shape_3d": "bowl_liquid", "pos_3d": [-1.2, 0.0, -1.0], "radius_cm": 4.2, "height_cm": 3.2},
            {"ingredient_id": "coconut_chutney", "label": "Fresh Coconut Chutney", "mass_g": 45.0, "mass_std_g": 9.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.54, 0.08, 0.82, 0.34], "layer_order": 3, "shape_3d": "bowl_liquid", "pos_3d": [1.1, 0.0, -1.0], "radius_cm": 3.4, "height_cm": 2.2}
        ],
        "recipe_candidates": [
            {"title": "Udupi / Darshini Style Masala Dosa", "region": "Karnataka", "match_score": 0.92, "notes": "Fermented parboiled rice & urad dal batter, turmeric potato bhaji, coconut chutney, slightly sweet sambar."},
            {"title": "Chennai Saravana-Style Crisp Roast Dosa", "region": "Tamil Nadu", "match_score": 0.85, "notes": "Thinner crisp edges, tangy drumstick sambar."}
        ]
    },
    "neapolitan_margherita_pizza": {
        "id": "neapolitan_margherita_pizza",
        "name": "Neapolitan Margherita Pizza",
        "alt_names": ["Pizza Margherita", "Wood-Fired Cheese Pizza"],
        "local_names": {"it": "Pizza Margherita", "hi": "मार्गेरिटा पिज़्ज़ा"},
        "cuisine": "Italian",
        "region": "Naples, Campania, Italy",
        "dish_family": "Flatbread / Layered Pizza",
        "geometry_mode": "layered_exploded",
        "is_gravy_rich": False,
        "cooking_method": "baking_roasting",
        "plate_diameter_cm": 30.0,
        "typical_total_mass_g": 340.0,
        "visual_signature_hsv": [0.03, 0.62, 0.78],
        "similar_dishes": ["marinara_pizza", "quattro_formaggi", "new_york_cheese_slice"],
        "clarifying_questions": [
            {"id": "crust_thickness", "question": "Is this thin Neapolitan crust or thick pan crust?", "impact": "Pan crust adds +120–180 kcal in carbohydrates"}
        ],
        "components": [
            {"ingredient_id": "pizza_dough_crust", "label": "Wood-Fired Neapolitan Crust", "mass_g": 185.0, "mass_std_g": 20.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.08, 0.08, 0.92, 0.92], "layer_order": 0, "shape_3d": "flat_disc", "pos_3d": [0.0, 0.0, 0.0], "radius_cm": 13.5, "height_cm": 1.1},
            {"ingredient_id": "san_marzano_tomato_sauce", "label": "Crushed San Marzano Tomato Layer", "mass_g": 70.0, "mass_std_g": 10.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.16, 0.16, 0.84, 0.84], "layer_order": 1, "shape_3d": "sauce_layer", "pos_3d": [0.0, 0.25, 0.0], "radius_cm": 11.4, "height_cm": 0.25},
            {"ingredient_id": "mozzarella_fresh", "label": "Melted Fior di Latte Mozzarella", "mass_g": 75.0, "mass_std_g": 12.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.20, 0.20, 0.80, 0.80], "layer_order": 2, "shape_3d": "disc_layer", "pos_3d": [0.0, 0.45, 0.0], "radius_cm": 10.2, "height_cm": 0.4},
            {"ingredient_id": "cooking_oil_ghee", "label": "Extra-Virgin Olive Oil Drizzle", "mass_g": 10.0, "mass_std_g": 3.5, "visibility": "surface_cue_inferred", "provenance": "recipe_inferred", "bbox_norm": [0.22, 0.22, 0.78, 0.78], "layer_order": 3, "shape_3d": "surface_sheen", "pos_3d": [0.0, 0.65, 0.0], "radius_cm": 9.8, "height_cm": 0.1}
        ],
        "recipe_candidates": [
            {"title": "AVPN Neapolitan Pizza Margherita", "region": "Naples, Italy", "match_score": 0.94, "notes": "Tipo 00 dough, crushed San Marzano tomatoes, fresh mozzarella, basil, EVOO."}
        ]
    },
    "chocolate_truffle_cake": {
        "id": "chocolate_truffle_cake",
        "name": "Layered Dark Chocolate Truffle Cake Slice",
        "alt_names": ["Dutch Truffle Pastry", "Chocolate Ganache Cake"],
        "local_names": {"fr": "Gâteau truffe au chocolat", "hi": "चॉकलेट ट्रफल केक"},
        "cuisine": "French / Global Bakery",
        "region": "Europe / Global",
        "dish_family": "Layered Dessert / Cake",
        "geometry_mode": "layered_exploded",
        "is_gravy_rich": False,
        "cooking_method": "baking_roasting",
        "plate_diameter_cm": 19.0,
        "typical_total_mass_g": 145.0,
        "visual_signature_hsv": [0.06, 0.45, 0.26],
        "similar_dishes": ["black_forest_cake", "chocolate_mousse_cake", "brownie_fudge"],
        "clarifying_questions": [
            {"id": "frosting_type", "question": "Is the filling dark chocolate ganache or whipped cream buttercream?", "impact": "Ganache has higher cocoa butter fat and iron"}
        ],
        "components": [
            {"ingredient_id": "chocolate_sponge_cake", "label": "Cocoa Sponge Layers (3x)", "mass_g": 85.0, "mass_std_g": 10.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.22, 0.24, 0.78, 0.80], "layer_order": 0, "shape_3d": "cake_wedge_base", "pos_3d": [0.0, 0.0, 0.0], "radius_cm": 6.5, "height_cm": 4.2},
            {"ingredient_id": "dark_chocolate_ganache", "label": "Dark Chocolate Truffle Ganache Layers", "mass_g": 60.0, "mass_std_g": 9.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.22, 0.18, 0.78, 0.76], "layer_order": 1, "shape_3d": "cake_wedge_frosting", "pos_3d": [0.0, 0.75, 0.0], "radius_cm": 6.6, "height_cm": 1.8}
        ],
        "recipe_candidates": [
            {"title": "Classic 3-Layer Dark Chocolate Truffle Torte", "region": "French Patisserie", "match_score": 0.91, "notes": "60% cocoa ganache layered between moist cocoa sponge."}
        ]
    },
    "dal_tadka_jeera_rice": {
        "id": "dal_tadka_jeera_rice",
        "name": "Dal Tadka with Steamed Basmati Rice",
        "alt_names": ["Dal Chawal", "Yellow Dal Fry & Rice"],
        "local_names": {"hi": "दाल चावल / दाल तड़का", "mr": "वरण भात", "gu": "દાળ ભાત"},
        "cuisine": "North & West Indian",
        "region": "Pan-India Home Cooking",
        "dish_family": "Lentil Stew & Rice",
        "geometry_mode": "volumetric_gravy_bowl",
        "is_gravy_rich": True,
        "cooking_method": "boiling_simmering",
        "plate_diameter_cm": 26.0,
        "typical_total_mass_g": 415.0,
        "visual_signature_hsv": [0.12, 0.65, 0.78],
        "similar_dishes": ["dal_makhani", "sambar_rice", "khichdi"],
        "clarifying_questions": [
            {"id": "tadka_ghee", "question": "Was the tadka tempered in ghee or vegetable oil?", "impact": "Changes saturated fat profile"}
        ],
        "components": [
            {"ingredient_id": "dal_tadka_cooked", "label": "Tempered Yellow Toor/Moong Dal", "mass_g": 195.0, "mass_std_g": 22.0, "visibility": "liquid_emulsion", "provenance": "recipe_inferred", "bbox_norm": [0.12, 0.18, 0.52, 0.72], "layer_order": 0, "shape_3d": "bowl_liquid", "pos_3d": [-1.1, 0.0, 0.0], "radius_cm": 5.8, "height_cm": 4.0},
            {"ingredient_id": "basmati_rice_cooked", "label": "Steamed Basmati Rice", "mass_g": 210.0, "mass_std_g": 24.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.50, 0.22, 0.90, 0.80], "layer_order": 1, "shape_3d": "mound", "pos_3d": [1.15, 0.0, 0.1], "radius_cm": 6.8, "height_cm": 3.8},
            {"ingredient_id": "cooking_oil_ghee", "label": "Ghee Cumin-Garlic Tadka", "mass_g": 10.0, "mass_std_g": 3.5, "visibility": "surface_cue_inferred", "provenance": "recipe_inferred", "bbox_norm": [0.22, 0.28, 0.42, 0.56], "layer_order": 2, "shape_3d": "surface_sheen", "pos_3d": [-1.1, 0.82, 0.0], "radius_cm": 5.2, "height_cm": 0.12}
        ],
        "recipe_candidates": [
            {"title": "Everyday Home-Style Dal Chawal", "region": "Pan-India", "match_score": 0.95, "notes": "Pressure-cooked toor/moong dal with 1 tsp cumin-garlic ghee tadka and steamed rice."}
        ]
    },
    "salmon_sushi_platter": {
        "id": "salmon_sushi_platter",
        "name": "Japanese Salmon Nigiri & Rice Platter",
        "alt_names": ["Sake Nigiri", "Salmon Sushi Set"],
        "local_names": {"ja": "サーモン握り寿司"},
        "cuisine": "Japanese",
        "region": "Tokyo / Kansai, Japan",
        "dish_family": "Sushi / Raw Seafood & Rice",
        "geometry_mode": "layered_exploded",
        "is_gravy_rich": False,
        "cooking_method": "raw_fresh",
        "plate_diameter_cm": 24.0,
        "typical_total_mass_g": 230.0,
        "visual_signature_hsv": [0.04, 0.58, 0.84],
        "similar_dishes": ["tuna_nigiri", "chirashi_bowl", "salmon_poke_bowl"],
        "clarifying_questions": [
            {"id": "piece_count", "question": "How many nigiri pieces are on the plate?", "impact": "Each piece averages ~32–38g"}
        ],
        "components": [
            {"ingredient_id": "basmati_rice_cooked", "label": "Seasoned Shari Sushi Rice", "mass_g": 135.0, "mass_std_g": 14.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.16, 0.40, 0.84, 0.78], "layer_order": 0, "shape_3d": "cylinder_layer", "pos_3d": [0.0, 0.0, 0.0], "radius_cm": 4.8, "height_cm": 2.2},
            {"ingredient_id": "salmon_raw_sushi", "label": "Sliced Atlantic Salmon Neta", "mass_g": 95.0, "mass_std_g": 12.0, "visibility": "directly_observed", "provenance": "visually_estimated", "bbox_norm": [0.16, 0.22, 0.84, 0.52], "layer_order": 1, "shape_3d": "square_slice_layer", "pos_3d": [0.0, 0.65, 0.0], "radius_cm": 5.0, "height_cm": 0.9}
        ],
        "recipe_candidates": [
            {"title": "Edomae Salmon Nigiri (6 pcs)", "region": "Japan", "match_score": 0.92, "notes": "Vinegared short-grain rice topped with raw Atlantic salmon."}
        ]
    }
}

# Packaged food local reference records (augmented by live Open Food Facts API lookups)
PACKAGED_DB: Dict[str, Dict[str, Any]] = {
    "8901058851427": {
        "barcode": "8901058851427",
        "brand": "Maggi (Nestlé India)",
        "product_name": "Maggi 2-Minute Masala Instant Noodles",
        "variant": "Masala",
        "package_size_g": 70.0,
        "serving_size_g": 70.0,
        "servings_per_package": 1.0,
        "source": "Open Food Facts / Manufacturer Label (India)",
        "retrieved_at": "2026-12-12",
        "ingredients_ordered": [
            "Refined Wheat Flour (Maida)", "Palm Oil", "Salt", "Wheat Gluten",
            "Mineral (Calcium Carbonate)", "Thickener (Guar Gum)", "Tastemaker Spices",
            "Hydrolysed Groundnut Protein", "Sugar", "Flavour Enhancer (635)"
        ],
        "declared_allergens": ["wheat", "gluten", "peanuts", "soy"],
        "declared_additives": ["E412 (Guar Gum)", "E635 (Disodium 5'-ribonucleotides)", "E170 (Calcium Carbonate)"],
        "nutrients_per_100g": {
            "energy_kcal": 427.0, "protein_g": 8.0, "carbs_g": 63.5, "fiber_g": 3.6,
            "sugar_g": 2.2, "fat_g": 15.7, "saturated_fat_g": 6.8, "sodium_mg": 1028.0
        }
    },
    "8901262010016": {
        "barcode": "8901262010016",
        "brand": "Amul",
        "product_name": "Amul Taaza Toned Milk (UHT)",
        "variant": "Toned 3% Fat",
        "package_size_g": 1000.0,
        "serving_size_g": 200.0,
        "servings_per_package": 5.0,
        "source": "Open Food Facts / Manufacturer Label (India)",
        "retrieved_at": "2026-12-12",
        "ingredients_ordered": ["Toned Milk (3.0% Fat, 8.5% SNF)", "Vitamin A", "Vitamin D"],
        "declared_allergens": ["milk"],
        "declared_additives": [],
        "nutrients_per_100g": {
            "energy_kcal": 58.0, "protein_g": 3.0, "carbs_g": 4.7, "fiber_g": 0.0,
            "sugar_g": 4.7, "fat_g": 3.0, "saturated_fat_g": 2.0, "sodium_mg": 45.0,
            "calcium_mg": 120.0
        }
    },
    "8901719110016": {
        "barcode": "8901719110016",
        "brand": "Parle",
        "product_name": "Parle-G Original Gluco Biscuits",
        "variant": "Original",
        "package_size_g": 100.0,
        "serving_size_g": 25.0,
        "servings_per_package": 4.0,
        "source": "Open Food Facts / Manufacturer Label (India)",
        "retrieved_at": "2026-12-12",
        "ingredients_ordered": [
            "Wheat Flour (63%)", "Sugar", "Edible Vegetable Oil (Palm)", "Invert Sugar Syrup",
            "Milk Solids", "Leavening Agents (503(ii), 500(ii))", "Iodised Salt", "Emulsifier (Soy Lecithin)"
        ],
        "declared_allergens": ["wheat", "gluten", "milk", "soy"],
        "declared_additives": ["E503ii", "E500ii", "E322 (Soy Lecithin)"],
        "nutrients_per_100g": {
            "energy_kcal": 451.0, "protein_g": 6.7, "carbs_g": 78.2, "fiber_g": 1.8,
            "sugar_g": 25.5, "fat_g": 12.5, "saturated_fat_g": 5.8, "sodium_mg": 284.0
        }
    },
    "8901491101837": {
        "barcode": "8901491101837",
        "brand": "Lay's (PepsiCo India)",
        "product_name": "Lay's Classic Salted Potato Chips",
        "variant": "Classic Salted",
        "package_size_g": 50.0,
        "serving_size_g": 20.0,
        "servings_per_package": 2.5,
        "source": "Open Food Facts / Manufacturer Label (India)",
        "retrieved_at": "2026-12-12",
        "ingredients_ordered": ["Potato (61%)", "Edible Vegetable Oil (Palmolein, Rice Bran)", "Iodised Salt"],
        "declared_allergens": [],
        "declared_additives": [],
        "nutrients_per_100g": {
            "energy_kcal": 546.0, "protein_g": 6.8, "carbs_g": 53.0, "fiber_g": 4.2,
            "sugar_g": 0.9, "fat_g": 34.0, "saturated_fat_g": 12.2, "sodium_mg": 520.0
        }
    }
}


def search_ontology(query: str) -> Dict[str, Any]:
    """Multilingual search across dishes and ingredients (English, Hindi, Tamil, Telugu, etc.)."""
    q = query.strip().lower()
    matched_dishes: List[Dict[str, Any]] = []
    matched_ingredients: List[Dict[str, Any]] = []

    for dish in DISHES_DB.values():
        haystack = " ".join([
            dish["id"], dish["name"], dish["cuisine"], dish["region"], dish["dish_family"],
            *dish.get("alt_names", []),
            *dish.get("local_names", {}).values(),
        ]).lower()
        if not q or q in haystack:
            matched_dishes.append(dish)

    for ing_id, ing in INGREDIENTS_DB.items():
        haystack = " ".join([
            ing_id, ing["name"], ing["food_group"], ing["source"],
            *ing.get("local_names", {}).values(),
        ]).lower()
        if not q or q in haystack:
            matched_ingredients.append({"id": ing_id, **ing})

    return {
        "query": query,
        "dishes": matched_dishes,
        "ingredients": matched_ingredients,
        "total_matches": len(matched_dishes) + len(matched_ingredients),
    }
