# Felhős rendszerek – Quarto tananyag

A ZIP tartalmát a már létrehozott `felhos-rendszerek` projekt gyökérkönyvtárába másold (a gyökérben legyen `_quarto.yml`). A sablon `about.qmd` fájlját törölheted, ha még létezik. Ne töröld a meglévő `.git` könyvtárat.

```powershell
quarto preview
quarto render
```

A generált weboldal a `docs/` mappába kerül; a `files/` és `images/` erőforrásokat is másolja a renderelés. A `.nojekyll` fájl legyen a `docs/` gyökerében is (ha hiányzik: `New-Item docs/.nojekyll -ItemType File -Force`).

GitHub Pages: hozz létre vagy használj egy meglévő repositoryt; töltsd fel a forrásokat és a `docs/` mappát. Settings → Pages → Deploy from a branch → main → /docs → Save. Új repo esetén `git init -b main`, `git add .`, `git commit -m "Initial cloud course"`, `gh repo create felhos-rendszerek --public --source=. --remote=origin --push` (bejelentkezett helyi GitHub CLI szükséges). Meglévő repo esetén ne hozd létre újra. Nyilvános Pages oldalra csak publikálható tananyag kerüljön, sem jelszó, sem SAS URL.

A forrásokban nincsenek személyes IP-címek, felhasználónevek vagy hozzáférési tokenek. A Coffee Shop feladat a megbeszélt kódot tartalmazza, de tényleges Azure/Docker futtatása még ellenőrizendő. Az AWS és CI/CD tartalma nincs kidolgozva. A tesztelt VM-konfiguráció elérhetősége előfizetésenként eltérhet. A csomaghoz nincs generált `docs/`: helyben kell renderelni.
