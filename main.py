import os

os.makedirs("/output", exist_ok=True)

# MIDNIGHT MISO-BUTTER BOWL — one pack instant noodles, serves 1, 12 minutes.
entry = """MIDNIGHT MISO-BUTTER BOWL — one pack instant noodles, serves 1, 12 min.
BROTH: 400 ml water, seasoning sachet, 1 tbsp white miso, 1 tsp butter, 1 tsp soy sauce, 1/2 tsp chilli oil.
PROTEIN: 1 egg, 60 g sliced cooked chicken.
VEG: 1 spring onion, 40 g sweetcorn, 30 g spinach.
TOPPINGS: 1 tsp sesame seeds, 1/2 tsp sesame oil, pinch chilli flakes.
COOK: 1) Boil water, high heat. 2) Noodles in, 2 min, stir. 3) Seasoning, miso, soy in; simmer 1 min, medium heat. 4) Chicken, corn, spinach in, crack egg in; poach 1.5 min, low heat. 5) Off heat: butter, chilli oil, sesame oil; rest 30 sec. Top with onion, sesame, flakes.
VARIATIONS: 1) Peanut fire: swap butter for 1 tbsp peanut butter + extra chilli. 2) Green veggie: swap chicken for 80 g mushrooms, add a lemon squeeze.
TIPS: 1) Undercook noodles 30 sec — they finish in the hot broth and stay springy. 2) Miso goes in off the boil so it stays fragrant, never gritty. 3) Eat at once; keep hot water back to loosen it if it thickens."""

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(entry)
