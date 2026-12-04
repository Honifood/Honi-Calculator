# Honi Poke – Nutritional Calculator

Nutritional calculator for the Honi Poke website: Signature Poké Bowls and Build Your Own (Regular and Large), Warm Bowls, Ramen, Sides and G&G Sushi sets.

- `index.html` – the calculator (single self-contained page, no build step). Open it in a browser or serve it with GitHub Pages.
- `src/tpl.html` – page template (layout and logic).
- `src/data.js` – ingredient nutrition per 100 g, with the source of every value (supplier specification or Fourth batch recipe).
- `src/batches.py` – calculates the house sauces and preps per 100 g from their Fourth batch recipes and the supplier specifications.

## Rebuilding index.html

```bash
python3 src/batches.py   # prints the batch values used in data.js
python3 -c "t=open('src/tpl.html').read();d=open('src/data.js').read();open('index.html','w').write(t.replace('/*DATA*/',d).replace('<title>Nutritional Calculator</title>','<title>Nutritional Calculator – Honi Poke</title>'))"
```

## How values are calculated

- Portions come from the Head of Food step-by-step cards (winter menu, 29 Oct 2026, and G&G final).
- Energy is the sum of each ingredient's declared energy; no correction factor.
- Anything without data is listed on the page and left out of the totals, never counted as zero.
- The "Internal: data sources and checks" section at the bottom of the page is for review and should be removed before the page goes live.
