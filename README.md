# Honi Poke – Nutritional Calculator (Head of Food version)

Single self-contained page, served by GitHub Pages from `index.html`.

- `src/tpl.html` – layout and logic
- `src/data.js` – nutrition values per portion as served (no portion weights or recipes)

Rebuild `index.html` after changing either file:

```
python3 -c "t=open('src/tpl.html').read();d=open('src/data.js').read();open('index.html','w').write(t.replace('/*DATA*/',d))"
```
