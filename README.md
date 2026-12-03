# martin_lab_website

Website for the Martin Lab (Bradley T. Martin, Ph.D., Seton Hall University), live at https://www.martin-lab.com and hosted on Netlify.

It is a plain static site: the HTML files in the repo root are what Netlify serves, so there is no build step on deploy.

## Editing content

All pages share one header, menu, and footer, and most content (publications, talks, news, software, courses) lives in lists at the top of `tools/build_site.py`. To change the site:

1. Edit `tools/build_site.py` (for example, add a paper to `PUBS` or a news item to `NEWS`).
2. Regenerate the pages from the repo root: `python3 tools/build_site.py .`
3. Commit the changed `.html` files along with the script.

Each `NEWS` item has an `audience`: `"pro"` items appear on the home page and News page, `"student"` items appear under Student Wins on the Students page, and `"both"` appear in both places.

The download, citation, and "who cites us" numbers on the Impact page, home page, and Software page come from `tools/impact.json`. Update the numbers and the `as_of` date there, then regenerate the pages.

Old URLs (`people.html`, `collaborators.html`) redirect to their new homes through the Netlify `_redirects` file.

Styles are in `css/style.css` (90s retro palette tokens at the top, with light and dark modes). Photos are in `assets/images/lab/` and the public CV PDF is `assets/cv/BradleyMartin_CV.pdf`.

The contact form uses Netlify Forms, so keep the `data-netlify` attributes on it.
