# Maintaining the grammar cheatsheet

The published files are static HTML pages: /index.html (English) and /nb/index.html (Bokmål). They contain the same grammar sections and bilingual examples, with language-specific explanations and navigation.

To regenerate both pages after editing the grammar content or styling, run:

```sh
python3 source/build.py
```

- build.py: general grammar topics and page renderer
- bokmal.py: Bokmål versions of the general explanations and labels
- specific.py: beginner-focused explanations of Norwegian-specific grammar features in both languages
- expanded.py: additional grammar, word formation, comparison and constructions in both languages
- template.html: page layout, styles and browser interactions

Commit the regenerated HTML files alongside their source. GitHub Pages serves the files directly; Python is not needed on the hosting server.
