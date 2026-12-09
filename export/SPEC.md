# Honi Poke Nutritional Calculator – build specification

Owner: Head of Food, Honi Poke · Data version: 9 December 2026

This folder holds everything needed to build the nutritional calculator on the Honi Poke website. The numbers come from our Fourth batch recipes and our suppliers' specifications. **Do not change, re-source or "improve" any value.** If something looks wrong, ask the Head of Food.

## Files

| File | What it is |
|---|---|
| `honi-nutrition-data.json` | The only data source: ingredients per 100 g, every menu item, portions and rules |
| `expected-results.json` / `.csv` | 59 test cases with the exact and label values the build must reproduce |
| `reference/index.html` | The Head of Food reference calculator (working, self-contained). Use it to see the intended behaviour |
| `Honi Poke Nutritional Calculator - Full Data.xlsx` | Same data for people: batch recipes, sources, dish breakdowns |
| `BUILD-PROMPT.md` | Brief to give to Claude (or a developer) |

## Page structure (keep the names from the current Webflow test page)

1. Category selector: **Signature bowls · Build your own · Warm bowls · Ramen · Sides · Sushi sets**.
2. Controls for the chosen category (below).
3. Result card: dish name, tiles for **Protein, Fat, Saturates, Carbohydrates, Sugars, Salt, Energy (kcal + kJ)**, then an expandable **Ingredients & portions** table (ingredient, portion, kcal) with a total row.
4. A per-100 g column next to the per-portion values.
5. Footer: "Values per portion, calculated from our recipes and our suppliers' specifications, using standard reference values where no specification is available. Portions are prepared by hand, so values may vary slightly. For allergens, please see our allergen information or ask in store."

## Calculation

- Ingredient contribution = grams × value per 100 g ÷ 100, for all 8 nutrients (`meta.nutrient_order`).
- Dish = sum of contributions. **Energy is the sum of each ingredient's declared kJ and kcal. Do not recalculate energy from macros and do not apply any factor.**
- If the same ingredient appears twice (e.g. signature topping also added as BYO extra), merge it into one line with the grams added.
- Every ingredient carries a status: `S` supplier specification, `C` calculated from a Fourth batch recipe, `R` standard UK reference values.
- Portions: a number is grams. An object `{count, unit, grams}` is a Honi standard portion and is shown to customers as "count unit (grams g)", e.g. "3 shakes (2 g)"; always calculate with `grams`.

## UK label rounding (must match exactly)

- Energy kJ and kcal: whole number.
- Fat, saturates, carbohydrate, sugars, protein: round to 1 dp first; if that is below 10 show 1 dp (`9.9`), otherwise show the whole number (`10`, `27`). Show `0` when the rounded value is 0.
- Salt: round to 2 dp first; if that is below 1 show 2 dp (`0.99`), otherwise show 1 dp (`6.6`). Show `0` when the rounded value is 0.
- Edge cases: 9.97 g → `10`; 0.997 g salt → `1.0`.

## Category rules

**Signature bowls** (`bowls.signature`)
- Size toggle Regular / Large; each item has its own Regular and Large portion.
- Base: one or two bases from `bowls.bases` (two = 50/50, each half portion). Bowls with `base_fixed: true` always use their default base at the Regular/Large base weight.
- Rice dressing: 25 g, added once when at least one base is a rice base; on by default, can be switched off.
- Proteins and toppings: on by default, removable. Added proteins use 60 g / 90 g (prawns 6 pcs 45 g / 10 pcs 75 g). Added toppings and crunch use their BYO portion.
- Sauce: the bowl's own sauce, 30 g Regular / 60 g Large, can be switched off.

**Build your own** (`bowls.build_your_own`)
- Size toggle. 1 or 2 bases (50/50). Rice dressing rule as above.
- Protein scoops: 2 for Regular, 3 for Large (any protein, repeats allowed), plus optional extra scoops of one protein.
- Toppings and crunch: tick any; portion is the same for both sizes.
- Sauce: one or none; 30 g Regular / 60 g Large.

**Warm bowls** (`warm_bowls`) – one size. Dishes with `base_choice` let the customer pick **one** base (default sushi rice); `fixed_base` dishes cannot change. Every item in `groups` can be removed.

**Ramen** (`ramen`) – one size. Every item in `groups` can be removed.

**Sides** (`sides`) – fixed recipes, no options.

**Sushi sets** (`sushi_sets`) – fixed. Roll recipes are per whole roll and a roll is 9 pieces, so n roll pieces = n/9 of the roll recipe. Nigiri and gunkan recipes are per piece. Show the set description (e.g. "4 pcs California rolls · 4 pcs avocado maki · 2 pcs eel nigiri").

## Acceptance (do not publish until all pass)

1. Every case in `expected-results.json` matches: all 8 label values exactly, exact values within ±0.01.
2. Changing size, base, toppings or sauce updates the result immediately, and keyboard focus stays on the control just used.
3. Works on phones from 320 px wide with no clipped text, and with keyboard and screen readers (labelled controls, `aria-expanded` on expandable sections, result announced politely).
4. No values are hard-coded in the page: everything comes from `honi-nutrition-data.json`, so a data update needs no code change.

## Decisions confirmed by the Head of Food (9 December 2026)

Rice bowls carry both rice dressings (READY rice + 25 g new dressing) · paitan 450 g · gyoza 4 pieces · Avocado & Mango with sesame soy · salmon avocado rolls with 30 g avocado; spicy salmon rolls with 30 g avocado and 30 g cucumber · rolls cut into 9 pieces · gunkan 20 g rice + 30 g spicy salmon · maki half nori sheet and 80 g rice; eel nigiri 20 g rice · edamame in pods removed from the menu · products as named in each ingredient's source · count-based portions are Honi standard portions. Full list in the Excel, tab **Decisions**.

## Where the data comes from and how it was checked

Recipes, batch weights and yields come from Fourth. Nutrition values come from supplier specifications matched by product code; ingredients without a supplier nutrition specification use standard UK reference values. Every batch was recalculated from its weights and yield, every dish was calculated independently in the reference calculator, the Excel workbook and a separate rebuild from `honi-nutrition-data.json` with identical results, results were compared with published figures from similar UK brands, and everything was approved by the Head of Food.
