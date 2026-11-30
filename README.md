# yasp-dev.github.io

The website for [yasp](https://github.com/yasp-dev/yasp): the home page, docs, comparisons,
blog and changelog, built with [Zola](https://www.getzola.org/).

The docs and changelog live in the yasp repository and are copied in at build time, so edit
them there. Everything else is here: `templates/` (layout), `static/` (CSS, script, images),
`content/compare/` and `content/blog/`.

## Preview

```sh
git clone https://github.com/yasp-dev/yasp ../yasp     # once, for the docs
python3 scripts/sync.py ../yasp                         # copy docs, changelog, version
zola serve                                              # http://127.0.0.1:1111
```

`zola build` checks every internal link and anchor and fails on a broken one.

## Publishing

`.github/workflows/pages.yml` builds and publishes on every push to `main`, daily (to pick
up docs changes in yasp), and on demand. In the repository settings, **Pages → Source** must
be **GitHub Actions**.
