# Brief to give Claude (or a developer)

Copy everything below the line, and attach all the files in this folder.

---

Build the Honi Poke nutritional calculator for our Webflow site.

Attached:
- `SPEC.md` – the specification. Follow it exactly.
- `honi-nutrition-data.json` – the only source of data. Load it; do not copy numbers into the code.
- `expected-results.json` – 59 test cases.
- `reference/index.html` – the Head of Food's working calculator, for behaviour and layout reference.

Rules:
1. Do not change, round early, re-source or "correct" any nutritional value or portion. If something looks wrong, list it for the Head of Food instead of changing it.
2. Energy is the sum of each ingredient's declared kJ and kcal, with no correction factor.
3. Use the UK label rounding in SPEC.md exactly.
4. Keep the category names from the current Webflow page: Signature bowls, Build your own, Warm bowls, Ramen, Sides, Sushi sets.
5. Before handing over, write and run an automated test that rebuilds every case in `expected-results.json` through your calculator's own code path and checks all 8 label values exactly and exact values within ±0.01. Report the result (it must be 59 / 59).
6. Check it at 320 px, 375 px and 414 px wide, with keyboard only, and in dark mode.

Deliver: the Webflow embed or page code, the test script and its 59/59 output, and a list of anything you were unsure about.
