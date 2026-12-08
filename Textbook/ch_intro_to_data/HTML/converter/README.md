# LaTeX → HTML converter

Needs Python 3 with beautifulsoup4, pandoc ≥ 3, and poppler's `pdftocairo`. Keep `convert.py`, `texutil.py`, and `chapters.json` together.

    python3 convert.py <repo> ch_intro_to_data 1 <repo>/ch_intro_to_data/HTML
    python3 convert.py <repo> ch_summarizing_data 2 <repo>/ch_summarizing_data/HTML --xref <repo>/ch_intro_to_data/HTML
    python3 convert.py <repo> ch_probability 3 <repo>/ch_probability/HTML --xref <repo>/ch_intro_to_data/HTML --xref <repo>/ch_summarizing_data/HTML
    python3 convert.py <repo> ch_distributions 4 <repo>/ch_distributions/HTML --xref <repo>/ch_intro_to_data/HTML --xref <repo>/ch_summarizing_data/HTML --xref <repo>/ch_probability/HTML
    python3 convert.py <repo> ch_foundations_for_inf 5 <repo>/ch_foundations_for_inf/HTML --xref (each earlier chapter HTML folder)
    (chapters 6-9 the same way, with their numbers and --xref to each earlier chapter)
    cp style.css <each output folder>

Arguments: repo root, chapter folder, chapter number, output folder. Each `--xref DIR` points at an already-converted chapter so references into it become links (repeat for several chapters). "Chapter N" references work book-wide via `chapters.json`.

Each output folder gets `.build-report.json` (counts and warnings) and `.labels.json` (used by `--xref`).

## One file per exercise (for MyOpenMath)

    python3 build_exercises.py <repo> <repo>/MyOpenMath/exercises

Run after all chapters are converted. Writes `exercise_<number>_<title>.html` for every end-of-section and chapter exercise, a shared `figures/` folder, an `index.html` listing, and `exercises.json` (number, title, label, chapter, section, file name).

## One file per worked example

    python3 build_examples.py <repo> <repo>/MyOpenMath/examples

Run after build_exercises.py. Writes `example_<number>_<key words of the prompt>.html` for every numbered Example, with the prompt, the worked solution, and copies of any figures or tables the example refers to; plus `figures/`, `index.html` and `examples.json`.

## Fonts needed for the figures

Many figure PDFs were made with R and use the fonts ZapfDingbats (plotting symbols: filled
and open circles) and Symbol (Greek letters, math signs) without embedding them. If the
machine running `convert.py` has no substitute for these fonts, `pdftocairo` silently drops
those characters, and scatterplots and dot plots come out with no points.

`convert.py` now checks for this before converting each figure and stops with a message if
the fonts are missing. To provide them:

- macOS: nothing to do; ZapfDingbats and Symbol are system fonts.
- Debian/Ubuntu: install the `fonts-urw-base35` package.
- Anywhere with TeX Live: copy `uzdr.pfb` (Dingbats) and `usyr.pfb` (Standard Symbols L)
  from `texmf-dist/fonts/type1/urw/` into `~/.fonts`, and map `ZapfDingbats` to `Dingbats`
  and `Symbol` to `Standard Symbols L` in `~/.config/fontconfig/fonts.conf`.

In November 2026, 50 figure files built without these fonts were regenerated with them.
