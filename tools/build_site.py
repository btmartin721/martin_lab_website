"""Generate the Martin Lab static pages with a shared header/footer.

Run: python3 build.py <repo_dir>
Output is plain HTML committed to the repo (no build step on Netlify).
"""
import sys, pathlib, html

OUT = pathlib.Path(sys.argv[1])
SITE = "https://www.martin-lab.com"
YEAR = "2026"

NAV = [
    ("index.html", "Home"),
    ("research.html", "Research"),
    ("software.html", "Software"),
    ("publications.html", "Publications"),
    ("people.html", "People"),
    ("news.html", "News"),
    ("teaching.html", "Teaching"),
    ("collaborators.html", "Collaborators"),
    ("education.html", "CV"),
    ("presentations.html", "Talks & Posters"),
    ("contact.html", "Contact"),
]

SCHOLAR = "https://scholar.google.com/citations?user=0IVAuBoAAAAJ&amp;hl=en"
GITHUB = "https://github.com/btmartin721"
EMAIL = "bradley.martin@shu.edu"
CV_PDF = "assets/cv/BradleyMartin_CV.pdf"

DESC_DEFAULT = ("Martin Lab at Seton Hall University. Bradley T. Martin, Ph.D., Assistant Professor of "
                "Genomic Data Science &amp; Systems Biology: AI and machine learning for population genomics, "
                "open-source bioinformatics software, and evolution.")


def page(fname, title, body, desc=DESC_DEFAULT, head_extra=""):
    nav = "\n".join(
        f'                <li><a href="{href}"{" aria-current=\"page\"" if href == fname else ""}>{label}</a></li>'
        for href, label in NAV)
    full_title = f"{title} | Martin Lab, Seton Hall University" if fname != "index.html" else \
        "Bradley T. Martin, Ph.D. | Martin Lab, Seton Hall University"
    url = SITE + "/" + ("" if fname == "index.html" else fname)
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{full_title}</title>
    <meta name="description" content="{desc}">
    <meta name="author" content="Bradley T. Martin, Ph.D.">
    <meta name="theme-color" content="#49297E">
    <link rel="canonical" href="{url}">
    <meta property="og:title" content="{full_title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:image" content="{SITE}/assets/images/social-banner.png">
    <meta property="og:url" content="{url}">
    <meta property="og:type" content="website">
    <meta name="twitter:card" content="summary_large_image">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bungee&amp;family=Space+Grotesk:wght@400;600;700&amp;family=VT323&amp;display=swap">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.6.0/css/all.min.css">
    <link rel="stylesheet" href="css/style.css">
    <script src="js/script.js" defer></script>
{head_extra}</head>
<body>
    <a class="skip-link" href="#main">Skip to content</a>
    <header class="site-header">
        <div class="wrap header-inner">
            <a class="brand" href="index.html">Martin Lab<small>Genomic Data Science @ Seton Hall</small></a>
            <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav"><i class="fa-solid fa-bars" aria-hidden="true"></i> Menu</button>
            <nav class="site-nav" id="site-nav" aria-label="Main">
                <ul>
{nav}
                </ul>
            </nav>
        </div>
    </header>
    <main id="main">
{body}
    </main>
    <footer class="site-footer">
        <div class="wrap footer-inner">
            <p>&copy; {YEAR} Bradley T. Martin &middot; Department of Biological Sciences, Seton Hall University</p>
            <ul class="footer-links">
                <li><a href="mailto:{EMAIL}">Email</a></li>
                <li><a href="{GITHUB}" target="_blank" rel="noopener noreferrer">GitHub</a></li>
                <li><a href="{SCHOLAR}" target="_blank" rel="noopener noreferrer">Google Scholar</a></li>
                <li><button class="theme-toggle" type="button">☾ Dark mode</button></li>
            </ul>
        </div>
    </footer>
</body>
</html>
"""
    (OUT / fname).write_text(doc)


def banner(h1, sub=""):
    p = f"\n            <p>{sub}</p>" if sub else ""
    return f"""        <div class="page-banner">
          <div class="wrap">
            <h1>{h1}</h1>{p}
          </div>
        </div>"""


ext = 'target="_blank" rel="noopener noreferrer"'

# ------------------------------------------------------------------ data
SOFTWARE = [
    dict(name="SNPio", logo="snpio-logo.png", accent="pink",
         tagline="A Python interface for population genomic data processing",
         tags=["Python", "Published 2026"],
         text="SNPio reads, filters, visualizes, encodes, and converts SNP data across the standard population "
              "genomic formats (VCF, PHYLIP, STRUCTURE, GENEPOP, and more), and calculates population genomic "
              "summary statistics, all in one reproducible, object-oriented Python package. It replaces the patchwork "
              "of command-line utilities and one-off conversion scripts that usually sits between raw genotypes and analysis.",
         links=[("Source code", "https://github.com/btmartin721/SNPio"),
                ("Documentation", "https://snpio.readthedocs.io/"),
                ("Paper (BMC Bioinformatics)", "https://doi.org/10.1186/s12859-026-06546-5")]),
    dict(name="GeoGenIE", logo="geogenie-logo.png", accent="cyan",
         tagline="Geographic-Genetic Inference Engine: deep learning for sample provenance",
         tags=["Python", "PyTorch", "Published 2025"],
         text="GeoGenIE predicts where a sample came from (latitude and longitude) using genome-wide SNPs. It pairs a "
              "multilayer perceptron with automated hyperparameter tuning, geo-genetic outlier detection, and data "
              "augmentation, so it stays accurate even in sparsely or unevenly sampled regions. Useful for wildlife "
              "management, forensics, and conservation.",
         links=[("Source code", "https://github.com/btmartin721/GeoGenIE"),
                ("PyPI", "https://pypi.org/project/GeoGenIE/"),
                ("Paper (Bioinformatics Advances)", "https://doi.org/10.1093/bioadv/vbaf250")]),
    dict(name="PG-SUI", logo="pg-sui-logo.png", accent="lime",
         tagline="Population Genomics: Supervised and Unsupervised Imputation",
         tags=["Python", "Machine learning"],
         text="PG-SUI fills in missing genotypes in SNP datasets with supervised and unsupervised machine-learning and "
              "deep-learning models that learn non-linear patterns in the observed data. Less missing data means less "
              "bias, more statistical power, and fewer samples thrown away.",
         links=[("Source code", "https://github.com/btmartin721/PG-SUI"),
                ("Documentation", "https://pg-sui.readthedocs.io/")]),
    dict(name="Super Deli", logo="super-deli-logo.png", accent="orange",
         tagline="User-friendly machine learning for delimiting species and populations",
         tags=["Python", "Machine learning", "In development"],
         text="Super Deli brings objective, reproducible machine-learning approaches to species delimitation, building "
              "on our box turtle work showing how much analytical choices shape species boundaries.",
         links=[("Source code", "https://github.com/btmartin721/super_deli")]),
    dict(name="ClineHelpR", logo="clinehelpr-logo.png", accent="violet",
         tagline="Genomic cline outlier detection and visualization in R",
         tags=["R", "Published 2021"],
         text="ClineHelpR plots Bayesian Genomic Cline (BGC) and INTROGRESS results, flags cline outlier loci, and "
              "correlates genomic clines and hybrid indices with environmental variables, producing publication-ready "
              "figures for hybrid zone studies.",
         links=[("Source code", "https://github.com/btmartin721/ClineHelpR"),
                ("Paper (BMC Bioinformatics)", "https://doi.org/10.1186/s12859-021-04423-x")]),
    dict(name="FRAGMATIC", logo=None, accent="mint",
         tagline="In silico restriction digests for optimizing ddRADseq projects",
         tags=["Co-developed", "Published 2018"],
         text="FRAGMATIC simulates restriction digests of genomic sequences to predict how many loci a RAD-family "
              "library prep will recover, so you can pick enzymes and size-selection windows before spending money "
              "at the bench. Led by Tyler K. Chafin.",
         links=[("Source code", "https://github.com/tkchafin/fragmatic"),
                ("Paper (Conservation Genetics Resources)", "https://doi.org/10.1007/s12686-017-0814-1")]),
]

ME = '<span class="me">Martin, B.T.</span>'
ME2 = '<span class="me">B.T. Martin</span>'

def S(x):  # student mentee marker
    return f'<span class="student">{x}</span>'

PUBS = [
    ("2026", f"{ME}, {S('D.R. Monaco')}, {S('N. Sharabi')}, S.M. Mussmann, T.K. Chafin. 2026. <span class=\"title\">SNPio: A Python interface for population genomic data processing.</span> <em>BMC Bioinformatics</em> 27(1): 225.", "10.1186/s12859-026-06546-5"),
    ("2025", f"{ME}, Z.D. Zbinden, M.E. Douglas, M.R. Douglas, T.K. Chafin. 2025. <span class=\"title\">GeoGenIE: A deep learning approach to predict geographic provenance of biodiversity samples from genomic SNPs.</span> <em>Bioinformatics Advances</em> 5(1): vbaf250.", "10.1093/bioadv/vbaf250"),
    ("2025", f"Zbinden, Z.D., T.K. Chafin, J.S. Tiemann, D.S. Edds, {ME2}, J. Hofmeier, M.E. Douglas, M.R. Douglas. 2025. <span class=\"title\">Historic and contemporary selection define conservation units for a short-range endemic within an anthropogenically-altered riverscape.</span> <em>Global Ecology and Conservation</em> 62: e03783.", "10.1016/j.gecco.2025.e03783"),
    ("2024", f"Hughes, D.F., M.C. Allender, N.P. Bernstein, J.B. Iverson, C. Kolthoff, {ME2}, W.E. Meshaka Jr., B.M. Reed. 2024. <span class=\"title\"><i>Terrapene ornata</i> (Agassiz 1857): Ornate Box Turtle, Plains Box Turtle, Western Box Turtle, Desert Box Turtle, Tortuga de Caja Ornamentada.</span> In: Rhodin et al. (Eds.), Conservation Biology of Freshwater Turtles and Tortoises. <em>Chelonian Research Monographs</em> 5(18): 126.1&ndash;40.", "10.3854/crm.5.126.ornata.v1.2024"),
    ("2021", f"{ME}, T.K. Chafin, M.R. Douglas, M.E. Douglas. 2021. <span class=\"title\">ClineHelpR: an R package for genomic cline outlier detection and visualization.</span> <em>BMC Bioinformatics</em> 22(1): 1&ndash;10.", "10.1186/s12859-021-04423-x"),
    ("2021", f"Chafin, T.K., M.R. Douglas, M.R. Bangs, {ME2}, S.M. Mussmann, M.E. Douglas. 2021. <span class=\"title\">Taxonomic uncertainty and the anomaly zone: Phylogenomics disentangle a rapid radiation to resolve contentious species (<i>Gila robusta</i> complex) in the Colorado River.</span> <em>Genome Biology and Evolution</em> 13(9): evab200.", "10.1093/gbe/evab200"),
    ("2021", f"Chafin, T.K., Z.D. Zbinden, M.R. Douglas, {ME2}, C.R. Middaugh, M.C. Gray, J.R. Ballard, M.E. Douglas. 2021. <span class=\"title\">Spatial population genetics in heavily managed species: Separating patterns of historical translocation from contemporary gene flow in white-tailed deer.</span> <em>Evolutionary Applications</em> 14(6): 1673&ndash;1689.", "10.1111/eva.13233"),
    ("2021", f"{ME}, T.K. Chafin, M.R. Douglas, J.S. Placyk Jr., R.D. Birkhead, C.A. Phillips, M.E. Douglas. 2021. <span class=\"title\">The choices we make and the impacts they have: Machine learning and species delimitation in North American box turtles (<i>Terrapene</i> spp.).</span> <em>Molecular Ecology Resources</em> 21(8): 2801&ndash;2817.", "10.1111/1755-0998.13350"),
    ("2020", f"{ME}, M.R. Douglas, T.K. Chafin, J.S. Placyk Jr., R.D. Birkhead, M.E. Douglas. 2020. <span class=\"title\">Contrasting signatures of introgression in North American box turtle (<i>Terrapene</i> spp.) contact zones.</span> <em>Molecular Ecology</em> 29(21): 4186&ndash;4202.", "10.1111/mec.15622"),
    ("2020", f"Chafin, T.K., M.R. Douglas, {ME2}, Z.D. Zbinden, C.R. Middaugh, J.R. Ballard, M.C. Gray, D. White Jr., M.E. Douglas. 2020. <span class=\"title\">Age structuring and spatial heterogeneity in prion protein gene (PRNP) polymorphism in white-tailed deer.</span> <em>Prion</em> 14(1): 238&ndash;248.", "10.1080/19336896.2020.1832947"),
    ("2019", f"Chafin, T.K., M.R. Douglas, {ME2}, M.E. Douglas. 2019. <span class=\"title\">Hybridization drives genetic erosion in sympatric desert fishes of western North America.</span> <em>Heredity</em> 123: 759&ndash;773.", "10.1038/s41437-019-0259-2"),
    ("2018", f"Chafin, T.K., {ME2}, S.M. Mussmann, M.R. Douglas, M.E. Douglas. 2018. <span class=\"title\">FRAGMATIC: in silico locus prediction and its utility in optimizing ddRADseq projects.</span> <em>Conservation Genetics Resources</em> 10: 325&ndash;328.", "10.1007/s12686-017-0814-1"),
    ("2013", f"{ME}, N.P. Bernstein, R.D. Birkhead, J.F. Koukl, S.M. Mussmann, J.S. Placyk Jr. 2013. <span class=\"title\">Sequence-based molecular phylogenetics and phylogeography of the American box turtles (<i>Terrapene</i> spp.) with support from DNA barcoding.</span> <em>Molecular Phylogenetics and Evolution</em> 68: 119&ndash;134.", "10.1016/j.ympev.2013.03.006"),
    ("2013", f"{ME}, D.D. Goodding, N.B. Ford, J.S. Placyk Jr. 2013. <span class=\"title\">Sensory mediation of foraging strategies in the western lesser siren (<i>Siren intermedia nettingi</i>).</span> <em>Journal of Herpetology</em> 47(1): 75&ndash;77.", "10.1670/11-209"),
]

IN_PREP = [
    f"Chafin, T.K., J. Ni, {ME2}, M.R. Douglas, M.E. Douglas. <span class=\"title\">Unsupervised discriminant analysis of principal components for discovery and visualization of population genomic structure.</span> In review.",
    f"Chafin, T.K., {ME2}, M.R. Douglas, M.E. Douglas. <span class=\"title\">Phylogenetic imputation of missing genotypes improves pathogen lineage assignment for genomic surveillance.</span> In review.",
    f"Zbinden, Z.D., T.K. Chafin, N.R. Campbell, {ME2}, M.E. Douglas, M.R. Douglas. <span class=\"title\">Cost-effective population structure, sex-determination, and PRNP genotyping of white-tailed deer using GTseq.</span> In review.",
    f"{ME}, T.K. Chafin, et al. <span class=\"title\">PG-SUI: Genotype imputation using unsupervised deep learning.</span> In preparation.",
]

TALKS = [
    ("2026", f"{S('Ramirez, D.A.')}, {S('Z. Karim')}, {S('A. Mohamed')}, {S('A.L. Tholborn')}, {ME2}. (2026, November). <span class=\"title\">New SNPio features for estimating linkage disequilibrium and effective population size.</span> 59th Annual Conference of the Metropolitan Association of College &amp; University Biologists (MACUB), Seton Hall University, South Orange, NJ. Poster."),
    ("2026", f"{ME} (2026, September 24). <span class=\"title\">From genotypes to biological shapes.</span> Seton Hall University Department of Biology Seminar Series, South Orange, NJ. Talk."),
    ("2026", f"{ME} (2026, April 22). <span class=\"title\">Harnessing AI for genetic data analysis.</span> Faculty Expo, Petersheim Academic Exposition, Seton Hall University, South Orange, NJ. Talk."),
    ("2026", f"{S('Sharabi, N.')}, {S('D.R. Monaco')}, T.K. Chafin, S.M. Mussmann, {ME2}. (2026, April). <span class=\"title\">SNPio: A Python API for population genomic SNP analysis.</span> Petersheim Academic Exposition Biosymposium, Seton Hall University, South Orange, NJ. Poster."),
    ("2026", f"{ME} (2026, February 19). <span class=\"title\">Progress toward an integrated population genomic workflow.</span> Seton Hall University Department of Biology Seminar Series, South Orange, NJ. Talk."),
    ("2025", f"{S('Monaco, D.')}, {S('N. Sharabi')}, {ME2}. (2025, April). <span class=\"title\">SNPio: A Python package for population genomic analysis.</span> Petersheim Academic Exposition Biosymposium, Seton Hall University, South Orange, NJ. Poster."),
    ("2023", "Douglas, M.R., T.K. Chafin, Z.D. Zbinden, B.T. Martin, M.C. Gray, J.R. Ballard, C.R. Middaugh, M.E. Douglas. (2023, October). <span class=\"title\">Is it real? Testing drivers of spatial patterns in disease susceptibility in white-tailed deer.</span> 77th Annual Conference, Southeastern Association of Fish &amp; Wildlife Agencies, Corpus Christi, TX."),
    ("2023", "Douglas, M.E., M.R. Douglas, T.K. Chafin, Z.D. Zbinden, B.T. Martin, J.S. Tiemann, D.R. Edds, J. Hofmeier. (2023, October). <span class=\"title\">Riverscape drivers of population differentiation in Neosho madtom, a short-range endemic.</span> 77th Annual Conference, Southeastern Association of Fish &amp; Wildlife Agencies, Corpus Christi, TX."),
    ("2023", "Edwards, C., B.T. Martin, et al. (2023, March). <span class=\"title\">A single long-range PCR and Nanopore sequencing method resolves F8, GBA, CYP21A2, SMN1, and TNXB variants that previously required multiple alternative technologies.</span> Annual Clinical Genetics Meeting (ACMG), Salt Lake City, UT. Poster."),
    ("2022", "Kemppainen, J., P. Rao, J.R. Thibert, W. Laosinchai-Wolf, R. Routsong, T. Markulin, M. Roberts, B.T. Martin, et al. (2022, November). <span class=\"title\">A streamlined PCR/Nanopore sequencing carrier screening panel for cystic fibrosis, spinal muscular atrophy, and fragile X syndrome.</span> Association for Molecular Pathology (AMP), Phoenix, AZ. Poster."),
    ("2022", "Rao, P., J. Kemppainen, N. Vishag, B.T. Martin, C.J. Fraher, G.J. Latham, B. Hall. (2022, October). <span class=\"title\">A whole exon targeted PCR/Nanopore sequencing assay that reveals SNVs, indels, and CNVs across SMN1 and SMN2 with implications for SMA carriers and disease severity.</span> American Society of Human Genetics (ASHG), Los Angeles, CA."),
    ("2019", f"{ME} et al. (2019, Sept/Oct). <span class=\"title\">Selection along ecological gradients: Genome-wide assessment of introgression and adaptive mRNA loci.</span> American Fisheries Society / The Wildlife Society Joint Conference, Reno, NV."),
    ("2019", f"{ME} et al. (2019, July). <span class=\"title\">Introgression and selection in <i>Terrapene</i> from the southeastern United States.</span> Joint Meeting of Ichthyologists and Herpetologists, Snowbird, UT."),
    ("2019", f"{ME} et al. (2019, May). <span class=\"title\">Introgression and selection in <i>Terrapene</i> from the southeastern United States.</span> Box Turtle Conservation Workshop, Haw River State Park, NC."),
    ("2017", f"{ME} et al. (2017, July). <span class=\"title\">Population genomics of the western massasaugas (<i>Sistrurus tergeminus tergeminus</i> and <i>S. t. edwardsii</i>).</span> Joint Meeting of Ichthyologists and Herpetologists, Austin, TX."),
    ("2016", f"{ME} et al. (2016, July). <span class=\"title\">Phylogenomics and an assessment of introgression in the North American box turtles (<i>Terrapene</i>).</span> Joint Meeting of Ichthyologists and Herpetologists, New Orleans, LA."),
    ("2014", f"{ME} et al. (2014, July). <span class=\"title\">Molecular phylogenetics of the ribbonsnakes (<i>Thamnophis proximus</i> and <i>T. sauritus</i>).</span> Joint Meeting of Ichthyologists and Herpetologists, Chattanooga, TN. Poster."),
    ("2013", f"{ME} et al. (2013, July). <span class=\"title\">Molecular phylogenetics of the American box turtles (<i>Terrapene</i> spp.).</span> Joint Meeting of Ichthyologists and Herpetologists, Albuquerque, NM."),
    ("2012", f"{ME} et al. (2012, December). <span class=\"title\">Conservation of the North American box turtles.</span> Midwest Fish and Wildlife Conference, Wichita, KS."),
    ("2011", f"{ME} et al. (2011, July). <span class=\"title\">Range-wide molecular phylogenetics of the North American box turtle (<i>Terrapene</i>).</span> Joint Meeting of Ichthyologists and Herpetologists, Minneapolis, MN."),
    ("2011", f"{ME} et al. (2011, April). <span class=\"title\">Range-wide molecular phylogeography of the North American box turtles (<i>Terrapene</i>).</span> Southwestern Association of Naturalists, Tyler, TX."),
    ("2010", f"{ME} et al. (2010, April). <span class=\"title\">Conservation genetics of the North American box turtles (<i>Terrapene</i> spp.).</span> Southwestern Association of Naturalists, Junction, TX. Poster."),
    ("2009", f"{ME} et al. (2009, August). <span class=\"title\">Preliminary molecular phylogenetics of the North American box turtles (<i>Terrapene</i> spp.).</span> Turtle Survival Alliance, St. Louis, MO. Poster."),
]

NEWS = [
    dict(date="November 2026", title="Diego Ramirez presents new SNPio features at MACUB",
         img=("macub2026-ramirez.jpg", "Diego Ramirez holding his certificate of research presentation in front of his SNPio poster at MACUB 2026"),
         text="Diego presented his poster, <em>New SNPio Features for Estimating Linkage Disequilibrium and Effective "
              "Population Size</em>, at the 59th Annual Conference of the Metropolitan Association of College &amp; "
              "University Biologists (MACUB), hosted at Seton Hall University."),
    dict(date="July 2026", title="SNPio is published in BMC Bioinformatics!",
         img=None,
         text=f"Our paper describing SNPio, the lab's Python toolkit for population genomic data processing, is out in "
              f"<em>BMC Bioinformatics</em>. Huge congratulations to Seton Hall student co-authors Domenico Monaco and "
              f"Nadine Sharabi. <a href=\"https://doi.org/10.1186/s12859-026-06546-5\" {ext}>Read the paper</a>."),
    dict(date="April 2026", title="Two poster prizes at the Petersheim Biosymposium!",
         img=("petersheim2026-team.jpg", "Domenico Monaco, Nadine Sharabi, and Adriano P. La Bruno with the SNPio poster at the 2026 Petersheim Biosymposium"),
         text="Overall, the Martin Lab took <strong>2nd and 3rd place</strong> in the Petersheim Biosymposium poster "
              "competition. Domenico Monaco, Nadine Sharabi, and Adriano P. La Bruno presented <em>SNPio: A Python API for Population Genomic SNP "
              "Analysis</em>. So proud of you all!"),
    dict(date="2025", title="GeoGenIE is published in Bioinformatics Advances",
         img=None,
         text=f"GeoGenIE, our deep-learning tool for predicting the geographic origin of samples from genomic SNPs, is now "
              f"published in <em>Bioinformatics Advances</em>. <a href=\"https://doi.org/10.1093/bioadv/vbaf250\" {ext}>Read the paper</a> "
              f"or <a href=\"https://pypi.org/project/GeoGenIE/\" {ext}>pip install GeoGenIE</a>."),
    dict(date="2025", title="Seton Hall research grant for AI in genomics",
         img=None,
         text="The lab received a Seton Hall University Research Council grant, <em>Harnessing AI for Genomic Data "
              "Analysis</em>, to support our AI software development."),
    dict(date="April 2025", title="The lab's first student poster",
         img=("petersheim2025-martin-monaco.jpg", "Dr. Bradley Martin and Domenico Monaco with the SNPio poster at the April 2025 Petersheim Biosymposium"),
         text="Domenico Monaco and Nadine Sharabi presented the lab's first student poster, <em>SNPio: A Python Package "
              "for Population Genomic Analysis</em>, at Seton Hall's Petersheim Biosymposium."),
    dict(date="Fall 2024", title="The Martin Lab opens at Seton Hall University",
         img=None,
         text="Dr. Martin joined the Department of Biological Sciences at Seton Hall University as Assistant Professor of "
              "Genomic Data Science &amp; Systems Biology, and the Martin Lab was born."),
]

COURSES = [
    dict(name="Biostatistics", level="Graduate", accent="pink", tag="pink",
         text="Statistical thinking and data analysis for biologists: study design, probability, hypothesis testing, "
              "regression and linear models, and reproducible analysis in R."),
    dict(name="Genetics", level="Undergraduate, sophomore level", accent="cyan", tag="cyan",
         text="The core principles of heredity, from Mendelian inheritance and DNA replication to gene expression, "
              "mutation, and population genetics."),
    dict(name="AI for Biologists", level="New! First offered Spring 2027 &middot; BIOL elective for graduate students and undergraduate juniors &amp; seniors", accent="lime", tag="lime",
         text="A brand-new course I developed: a hands-on introduction to machine learning and AI for biological data: what these models do, when to "
              "trust them, and how to apply them to real research questions."),
    dict(name="Human Genetics", level="Undergraduate", accent="violet", tag="orange",
         text="The genetics of human traits and disease, genomic variation, and the tools and ethics of modern "
              "human genomics."),
]


# ------------------------------------------------------------------ pages
def grouped(rows):
    out, cur = [], None
    for y, txt in rows:
        if y != cur:
            if cur is not None:
                out.append('            </ul>')
            out.append(f'            <h3 class="year-head">{y}</h3>')
            out.append('            <ul class="pub-list">')
            cur = y
        out.append(f'              <li>{txt}</li>')
    out.append('            </ul>')
    return out

def build_index():
    news_items = "".join(
        f'<li><span class="when">{n["date"]}</span><strong>{n["title"]}</strong></li>' for n in NEWS[:4])
    sw = "".join(
        f'<a class="btn {c}" href="software.html#{s["name"].lower().replace(" ", "-")}">{s["name"]}</a>'
        for s, c in zip(SOFTWARE, ["pink", "cyan", "lime", "", "sky", "mint"]))
    body = f"""        <div class="hero">
          <div class="wrap hero-grid">
            <div class="hero-photo">
              <img src="assets/images/lab/bradley-martin-2025.jpg" alt="Portrait of Dr. Bradley T. Martin" width="768" height="1024">
            </div>
            <div>
              <span class="tag pink">Welcome to the Martin Lab</span>
              <h1>Bradley T. Martin, Ph.D.</h1>
              <p class="role">Assistant Professor of Genomic Data Science &amp; Systems Biology</p>
              <p class="org">Department of Biological Sciences &middot; Seton Hall University &middot; South Orange, NJ</p>
              <p>The Martin Lab builds AI and machine-learning tools that help biologists get more out of genomic data,
                 then uses them to answer questions about evolution, hybridization, and conservation. We write
                 open-source software that real people can actually install and use.</p>
              <div class="btn-row">
                <a class="btn" href="{CV_PDF}"><i class="fa-solid fa-file-pdf" aria-hidden="true"></i> Download CV</a>
                <a class="btn cyan" href="mailto:{EMAIL}"><i class="fa-solid fa-envelope" aria-hidden="true"></i> Email me</a>
                <a class="btn lime" href="{GITHUB}" {ext}><i class="fa-brands fa-github" aria-hidden="true"></i> GitHub</a>
                <a class="btn sky" href="{SCHOLAR}" {ext}><i class="fa-solid fa-graduation-cap" aria-hidden="true"></i> Google Scholar</a>
              </div>
            </div>
          </div>
        </div>

        <div class="wrap">
          <section class="grid grid-2" aria-label="About">
            <div class="card accent-pink">
              <h2>About Me</h2>
              <p>I'm a computational biologist who started out chasing box turtles. I earned my B.S. and M.S. in Biology at
                 the University of Texas at Tyler, studying the phylogeography of North American box turtles, and my Ph.D.
                 in Biological Sciences at the University of Arkansas (2021), where my dissertation examined the dynamics of
                 hybrid zones at a continental scale.</p>
              <p>Along the way I fell in love with coding. I built machine-learning models and AWS back-end tools as a Learning
                 Resources Developer at the University of Arkansas Global Campus, then worked in industry as a Senior
                 Bioinformatics Analyst at Asuragen (Bio-Techne), developing algorithms for clinical Oxford Nanopore
                 sequencing data. After a postdoc back at Arkansas, I joined Seton Hall University in 2024.</p>
              <p>Today my lab develops user-friendly AI software for population genomics, including
                 <a href="software.html#snpio">SNPio</a>, <a href="software.html#geogenie">GeoGenIE</a>,
                 <a href="software.html#pg-sui">PG-SUI</a>, and <a href="software.html#super-deli">Super Deli</a>,
                 and I teach Biostatistics, Genetics, Human Genetics, and AI for Biologists.</p>
              <p><strong>Prospective students:</strong> I'm recruiting motivated graduate and undergraduate researchers.
                 No prior coding experience required, just curiosity. <a href="contact.html">Get in touch!</a></p>
            </div>
            <div class="card accent-cyan">
              <h2>Fun Facts</h2>
              <ul class="facts">
                <li><span class="icon" style="background:var(--lime)"><i class="fa-solid fa-football" aria-hidden="true"></i></span>
                    <span>I'm an avid fantasy football player, currently in <strong>13 dynasty leagues</strong> (yes, thirteen).</span></li>
                <li><span class="icon" style="background:var(--sky)"><i class="fa-solid fa-baseball" aria-hidden="true"></i></span>
                    <span>I play fantasy baseball too.</span></li>
                <li><span class="icon" style="background:#FFB3DF"><i class="fa-solid fa-rocket" aria-hidden="true"></i></span>
                    <span>Lifelong Star Trek fan. <em>Deep Space Nine</em> and <em>The Next Generation</em> are the best Treks. Engage!</span></li>
                <li><span class="icon" style="background:var(--butter)"><i class="fa-solid fa-code" aria-hidden="true"></i></span>
                    <span>I've written my own fantasy football tools, like a dynasty trade calculator and a kicker draft-pick tracker.</span></li>
                <li><span class="icon" style="background:#8FF0CE"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i></span>
                    <span>My first research love was box turtles, and they still show up in my work.</span></li>
              </ul>
            </div>
          </section>

          <section class="grid grid-2" aria-label="Highlights">
            <div class="card accent-lime">
              <h2>Lab News</h2>
              <ul class="timeline">{news_items}</ul>
              <a class="btn pink" href="news.html">More Martin Lab news</a>
            </div>
            <div class="card accent-violet">
              <h2>Our Software</h2>
              <p>Open-source tools for population genomics, machine learning, and hybrid zone analysis.</p>
              <div class="btn-row small">{sw}</div>
            </div>
          </section>
        </div>"""
    head = f"""    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Bradley T. Martin",
        "honorificSuffix": "Ph.D.",
        "jobTitle": "Assistant Professor of Genomic Data Science & Systems Biology",
        "affiliation": {{"@type": "CollegeOrUniversity", "name": "Seton Hall University"}},
        "url": "{SITE}",
        "email": "mailto:{EMAIL}",
        "sameAs": ["{GITHUB}", "https://scholar.google.com/citations?user=0IVAuBoAAAAJ", "https://www.linkedin.com/in/bradleytmartin/"]
    }}
    </script>
"""
    page("index.html", "Home", body, head_extra=head)


def build_software():
    cards = []
    for s in SOFTWARE:
        sid = s["name"].lower().replace(" ", "-")
        logo = (f'<img class="logo" src="assets/images/{s["logo"]}" alt="{s["name"]} logo" loading="lazy">'
                if s["logo"] else
                '<div class="logo" style="display:grid;place-items:center;background:var(--mint)"><i class="fa-solid fa-scissors fa-3x" style="color:#1E1233" aria-hidden="true"></i></div>')
        tags = "".join(f'<span class="tag {c}">{t}</span>' for t, c in zip(s["tags"], ["cyan", "lime", "pink"]))
        links = "".join(f'<a class="btn {c}" href="{u}" {ext}>{l}</a>' for (l, u), c in zip(s["links"], ["", "cyan", "lime"]))
        cards.append(f"""          <article class="card accent-{s['accent']}" id="{sid}">
            <div class="item">
              {logo}
              <div>
                <h2>{s['name']}</h2>
                <p><strong>{s['tagline']}</strong></p>
                <div>{tags}</div>
                <p>{s['text']}</p>
                <div class="btn-row small">{links}</div>
              </div>
            </div>
          </article>""")
    body = banner("Software", "Free, open-source tools from the Martin Lab and our collaborators. Found a bug or want a feature? Open an issue on GitHub. We love hearing from users.") + \
        '\n        <div class="wrap">\n' + "\n".join(cards) + "\n        </div>"
    page("software.html", "Software", body)


def build_publications():
    out = grouped([(y, f'{txt} DOI: <a href="https://doi.org/{doi}" {ext}>{doi}</a>') for y, txt, doi in PUBS])
    prep = "".join(f"<li>{t}</li>" for t in IN_PREP)
    body = banner("Publications", f"Peer-reviewed articles, software papers, and work in progress. For the most current list and citation counts, see my <a href=\"{SCHOLAR}\" {ext}>Google Scholar profile</a>.") + f"""
        <div class="wrap">
          <label class="note" for="searchBar">Search by title, author, journal, or year</label>
          <input class="search" type="search" id="searchBar" placeholder="Search publications…">
          <p class="note"><span class="me">Bold</span> = Bradley T. Martin &middot; <span class="student">Name</span> = Seton Hall student mentee</p>
          <section data-searchable aria-label="Peer-reviewed publications">
            <h2>Peer-Reviewed</h2>
{chr(10).join(out)}
            <h2 style="margin-top:2.4rem">In Review &amp; In Preparation</h2>
            <ul class="pub-list">{prep}</ul>
            <h2 style="margin-top:2.4rem">Non-Refereed</h2>
            <ul class="pub-list"><li>{ME}, N.P. Bernstein, R.D. Birkhead, J.F. Koukl, S.M. Mussmann, J.S. Placyk Jr. 2014. <span class="title">On the reclassification of the <i>Terrapene</i> (Testudines: Emydidae): A response to Fritz and Hava&scaron;.</span> <em>Zootaxa</em> 3835(2): 292&ndash;294.</li></ul>
            <p class="empty-msg note">No publications match that search.</p>
          </section>
        </div>"""
    page("publications.html", "Publications", body)


def build_presentations():
    out = grouped(TALKS)
    body = banner("Talks &amp; Posters", "Conference presentations by me and my students.") + f"""
        <div class="wrap">
          <label class="note" for="searchBar">Search by title, author, meeting, or year</label>
          <input class="search" type="search" id="searchBar" placeholder="Search presentations…">
          <p class="note"><span class="me">Bold</span> = Bradley T. Martin &middot; <span class="student">Name</span> = Seton Hall student mentee</p>
          <section data-searchable aria-label="Presentations">
{chr(10).join(out)}
            <p class="empty-msg note">No presentations match that search.</p>
          </section>
        </div>"""
    page("presentations.html", "Talks & Posters", body)


def build_people():
    body = banner("People", "The Martin Lab is a mix of graduate and undergraduate researchers who like biology, code, or (ideally) both.") + f"""
        <div class="wrap">
          <section class="card accent-pink" aria-labelledby="pi">
            <div class="pi-card">
              <img src="assets/images/lab/bradley-martin-2025.jpg" alt="Portrait of Dr. Bradley T. Martin" loading="lazy">
              <div>
                <span class="tag pink">Principal Investigator</span>
                <h2 id="pi">Bradley T. Martin, Ph.D.</h2>
                <p class="role" style="font-weight:700">Assistant Professor of Genomic Data Science &amp; Systems Biology</p>
                <p>Bradley develops AI and machine-learning frameworks and user-friendly software for genomics, with a focus on
                   conservation, evolutionary, and ecological questions. Before Seton Hall he was a postdoc at the University
                   of Arkansas and a Senior Bioinformatics Analyst at Asuragen (Bio-Techne).</p>
                <div class="btn-row small">
                  <a class="btn" href="{CV_PDF}">CV (PDF)</a>
                  <a class="btn cyan" href="mailto:{EMAIL}">Email</a>
                  <a class="btn lime" href="{GITHUB}" {ext}>GitHub</a>
                </div>
              </div>
            </div>
          </section>

          <section aria-labelledby="grads">
            <h2 id="grads">Graduate Students</h2>
            <div class="card accent-cyan">
              <ul class="name-list">
                <li>Nimra Imran <span>&middot; M.S. student, Biology</span></li>
              </ul>
            </div>
          </section>

          <section aria-labelledby="ugrads">
            <h2 id="ugrads">Undergraduate Student Researchers</h2>
            <div class="card accent-lime">
              <ul class="name-list name-cols">
                <li>Alexander Gori</li>
                <li>Charli Higgins</li>
                <li>Falisha Johnson</li>
                <li>Zeniah Karim</li>
                <li>Ryan Korah</li>
                <li>Adriano P. La Bruno</li>
                <li>Matthew McAuliffe</li>
                <li>Abdullh Mohamed</li>
                <li>Domenico Monaco</li>
                <li>John-David Otalora</li>
                <li>Diego Ramirez</li>
                <li>Nadine Sharabi</li>
                <li>Aaron Tholborn</li>
                <li>Ayush Varma</li>
              </ul>
            </div>
            <div class="grid grid-3" style="margin-top:1.8rem">
              <div class="card accent-mint person">
                <img src="assets/images/lab/petersheim2026-team.jpg" alt="Domenico Monaco, Nadine Sharabi, and Adriano P. La Bruno at the 2026 Petersheim Biosymposium" loading="lazy">
                <h3>Adriano P. La Bruno</h3>
                <p class="role">Student researcher</p>
                <p>Presented at the Petersheim Biosymposium (2026).</p>
              </div>
              <div class="card accent-pink person">
                <img src="assets/images/lab/mcauliffe-lab.jpg" alt="Matthew McAuliffe working at a computer in the Martin Lab" loading="lazy" style="object-position:center 30%">
                <h3>Matthew McAuliffe</h3>
                <p class="role">Student researcher</p>
                <p>Doing computational research in the Martin Lab.</p>
              </div>
              <div class="card accent-orange person">
                <img src="assets/images/lab/petersheim2026-monaco.jpg" alt="Domenico Monaco with the SNPio poster" loading="lazy">
                <h3>Domenico Monaco</h3>
                <p class="role">SNPio development</p>
                <p>Co-author on the SNPio paper in <em>BMC Bioinformatics</em>; presented SNPio at the Petersheim Biosymposium.</p>
              </div>
              <div class="card accent-lime person">
                <img src="assets/images/lab/macub2026-ramirez.jpg" alt="Diego Ramirez with his SNPio poster" loading="lazy">
                <h3>Diego Ramirez</h3>
                <p class="role">SNPio: linkage disequilibrium &amp; effective population size</p>
                <p>Presented new SNPio features at the 59th MACUB conference (November 2026).</p>
              </div>
              <div class="card accent-violet person">
                <img src="assets/images/lab/petersheim2026-group.jpg" alt="Nadine Sharabi, Domenico Monaco, Adriano P. La Bruno and Dr. Martin with their poster" loading="lazy" style="object-position:center 40%">
                <h3>Nadine Sharabi</h3>
                <p class="role">SNPio development</p>
                <p>Co-author on the SNPio paper in <em>BMC Bioinformatics</em>; presented SNPio at the Petersheim Biosymposium.</p>
              </div>
            </div>
          </section>

          <section class="card accent-lime" aria-labelledby="join">
            <h2 id="join">Join the Lab!</h2>
            <p>I'm recruiting graduate (M.S. and Ph.D.) and undergraduate students interested in genomics, evolution, machine learning,
               or software development. You don't need to know how to code yet. If you're curious and motivated, send me an
               email with a little about yourself and what excites you.</p>
            <a class="btn pink" href="contact.html">Contact me</a>
          </section>
        </div>"""
    page("people.html", "People", body)


def build_news():
    items = []
    for n in NEWS:
        if n["img"]:
            img = f'<img src="assets/images/lab/{n["img"][0]}" alt="{n["img"][1]}" loading="lazy">'
            cls = "news-item"
        else:
            img, cls = "", "news-item no-photo"
        items.append(f"""          <article class="card {cls}">
            {img}
            <div>
              <p class="news-date">{n['date']}</p>
              <h2>{n['title']}</h2>
              <p>{n['text']}</p>
            </div>
          </article>""")
    body = banner("News &amp; Wins", "Papers, posters, prizes, and other good things happening in the Martin Lab.") + \
        '\n        <div class="wrap news-list">\n' + "\n".join(items) + """
          <section aria-labelledby="gallery">
            <h2 id="gallery">Photo Gallery</h2>
            <div class="gallery">
              <figure><img src="assets/images/lab/petersheim2026-group.jpg" alt="Nadine Sharabi, Domenico Monaco, Adriano P. La Bruno and Dr. Martin with their SNPio poster" loading="lazy"><figcaption>Petersheim Biosymposium, 2026</figcaption></figure>
              <figure><img src="assets/images/lab/petersheim2026-monaco.jpg" alt="Domenico Monaco with the SNPio poster" loading="lazy"><figcaption>Domenico and the SNPio poster, 2026</figcaption></figure>
              <figure><img src="assets/images/lab/petersheim2025-martin-monaco.jpg" alt="Dr. Martin and Domenico Monaco at the 2025 Petersheim Biosymposium" loading="lazy"><figcaption>Petersheim Biosymposium, April 2025</figcaption></figure>
              <figure><img src="assets/images/lab/mcauliffe-lab.jpg" alt="Matthew McAuliffe working in the lab" loading="lazy" style="object-position:center 30%"><figcaption>Matthew hard at work in the lab</figcaption></figure>
            </div>
          </section>
        </div>"""
    page("news.html", "News & Wins", body)


def build_teaching():
    cards = "".join(f"""
            <article class="card accent-{c['accent']}">
              <span class="tag {c['tag']}">{c['level']}</span>
              <h2>{c['name']}</h2>
              <p>{c['text']}</p>
            </article>""" for c in COURSES)
    body = banner("Teaching", "Courses I teach at Seton Hall University. I love bringing real data and computational tools into the classroom.") + f"""
        <div class="wrap">
          <section class="grid grid-2" aria-label="Courses">{cards}
          </section>
          <section class="card accent-orange">
            <h2>Syllabi</h2>
            <p>Syllabi for any of these courses are available on request. Just <a href="mailto:{EMAIL}?subject=Syllabus%20request">send me an email</a>
               and tell me which course you're interested in.</p>
          </section>
          <section class="card accent-mint">
            <h2>Teaching Experience</h2>
            <p>I've taught university biology since 2010: General Biology labs at the University of Texas at Tyler, and
               Principles of Biology, Human Anatomy, Human Physiology, and Biology of Global Change at the University of
               Arkansas, where I was instructor of record for more than 20 course sections before joining Seton Hall. At Seton Hall I have also taught Ethical Research in Biology and Senior Seminar.</p>
          </section>
        </div>"""
    page("teaching.html", "Teaching", body)


def build_collaborators():
    body = banner("Collaborators", "Science is a team sport. These are some of the people I'm lucky to work with.") + f"""
        <div class="wrap">
          <article class="card accent-cyan">
            <div class="item">
              <div class="logo" style="display:grid;place-items:center;background:var(--sky)"><i class="fa-solid fa-dna fa-3x" style="color:#1E1233" aria-hidden="true"></i></div>
              <div>
                <h2>Tyler K. Chafin, Ph.D.</h2>
                <p>Tyler is my longest-running collaborator and co-developer on SNPio, GeoGenIE, PG-SUI, Super Deli, ClineHelpR,
                   and FRAGMATIC. We've worked together since graduate school at the University of Arkansas on population genomics,
                   phylogenomics, hybridization, and bioinformatics software.</p>
                <div class="btn-row small">
                  <a class="btn lime" href="https://github.com/tkchafin" {ext}><i class="fa-brands fa-github" aria-hidden="true"></i> GitHub</a>
                  <a class="btn sky" href="https://scholar.google.com/citations?user=hWExMjwAAAAJ&amp;hl=en" {ext}><i class="fa-solid fa-graduation-cap" aria-hidden="true"></i> Google Scholar</a>
                </div>
              </div>
            </div>
          </article>
          <section class="card accent-pink">
            <h2>Want to collaborate?</h2>
            <p>I'm always happy to talk about projects involving population genomics, machine learning, or new software.
               <a href="contact.html">Reach out!</a></p>
          </section>
        </div>"""
    page("collaborators.html", "Collaborators", body)


def build_cv():
    body = banner("Curriculum Vitae", "Education, experience, and a downloadable CV.") + f"""
        <div class="wrap">
          <div class="btn-row" style="margin-top:0;margin-bottom:1.6rem">
            <a class="btn" href="{CV_PDF}"><i class="fa-solid fa-file-pdf" aria-hidden="true"></i> Download full CV (PDF)</a>
            <a class="btn sky" href="{SCHOLAR}" {ext}><i class="fa-solid fa-graduation-cap" aria-hidden="true"></i> Google Scholar</a>
          </div>
          <section class="grid grid-2">
            <div class="card accent-violet">
              <h2>Experience</h2>
              <ul class="timeline">
                <li><span class="when">2024 &ndash; present</span><strong>Assistant Professor of Genomic Data Science &amp; Systems Biology</strong><br>Department of Biological Sciences, Seton Hall University</li>
                <li><span class="when">2023 &ndash; 2024</span><strong>Postdoctoral Fellow</strong><br>Biological Sciences, University of Arkansas</li>
                <li><span class="when">2022 &ndash; 2023</span><strong>Senior Bioinformatics Analyst</strong><br>Asuragen (Bio-Techne), Austin, TX</li>
                <li><span class="when">2019 &ndash; 2022</span><strong>Learning Resources Developer</strong><br>Global Campus, University of Arkansas</li>
                <li><span class="when">2012 &ndash; 2019</span><strong>Graduate Instructor &amp; Research Assistant</strong><br>Biological Sciences, University of Arkansas</li>
              </ul>
            </div>
            <div class="card accent-lime">
              <h2>Education</h2>
              <ul class="timeline">
                <li><span class="when">2021</span><strong>Ph.D., Biological Sciences</strong>, University of Arkansas<br>
                  <em>Dynamics of Hybrid Zones at a Continental Scale.</em> <a href="https://scholarworks.uark.edu/etd/3954" {ext}>Dissertation</a></li>
                <li><span class="when">2012</span><strong>M.S., Biology</strong>, University of Texas at Tyler<br>
                  <em>Molecular Phylogenetics and Phylogeography of the American Box Turtles (Terrapene spp.).</em> <a href="http://hdl.handle.net/10950/74" {ext}>Thesis</a></li>
                <li><span class="when">2009</span><strong>B.S., Biology</strong>, University of Texas at Tyler, <em>cum laude</em></li>
              </ul>
            </div>
          </section>
          <section class="grid grid-2">
            <div class="card accent-pink">
              <h2>Skills</h2>
              <p><span class="tag pink">Python</span><span class="tag cyan">R</span><span class="tag lime">Unix / HPC</span><span class="tag">PyTorch</span><span class="tag mint">scikit-learn</span><span class="tag orange">AWS</span><span class="tag cyan">Git</span><span class="tag pink">Nanopore / NGS</span><span class="tag lime">GIS</span></p>
              <p>Machine and deep learning, population genomics and phylogenomics, software engineering, data visualization,
                 and more than 12 years of genomic data analysis in academia and industry.</p>
            </div>
          </section>
        </div>"""
    page("education.html", "CV", body)


def build_contact():
    body = banner("Contact", "Questions about my research, software, courses, or joining the lab? I'd love to hear from you.") + f"""
        <div class="wrap grid grid-2">
          <section class="card accent-cyan">
            <h2>Get in Touch</h2>
            <ul class="contact-list">
              <li><i class="fa-solid fa-envelope" aria-hidden="true"></i><a href="mailto:{EMAIL}">{EMAIL}</a></li>
              <li><i class="fa-solid fa-building-columns" aria-hidden="true"></i><span>Department of Biological Sciences<br>Seton Hall University<br>400 South Orange Avenue, South Orange, NJ 07079</span></li>
              <li><i class="fa-brands fa-github" aria-hidden="true"></i><a href="{GITHUB}" {ext}>github.com/btmartin721</a></li>
              <li><i class="fa-solid fa-graduation-cap" aria-hidden="true"></i><a href="{SCHOLAR}" {ext}>Google Scholar</a></li>
              <li><i class="fa-brands fa-linkedin" aria-hidden="true"></i><a href="https://www.linkedin.com/in/bradleytmartin/" {ext}>LinkedIn</a></li>
              <li><i class="fa-brands fa-x-twitter" aria-hidden="true"></i><a href="https://twitter.com/turtlePowerYo" {ext}>@turtlePowerYo</a></li>
            </ul>
          </section>
          <section class="card accent-pink">
            <h2>Send a Message</h2>
            <form id="contactForm" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field">
              <input type="hidden" name="form-name" value="contact">
              <input type="hidden" name="subject" value="Martin Lab Contact Inquiry Submitted!">
              <p style="display:none"><label>Don't fill this out: <input name="bot-field"></label></p>
              <p><label for="name">Your name</label><input type="text" name="name" id="name" autocomplete="name" required></p>
              <p><label for="email">Your email</label><input type="email" name="email" id="email" autocomplete="email" required></p>
              <p><label for="message">Message</label><textarea id="message" name="message" rows="6" required></textarea></p>
              <p><button class="btn lime" type="submit"><i class="fa-solid fa-paper-plane" aria-hidden="true"></i> Send</button></p>
              <p id="formMessage" role="status" aria-live="polite"></p>
            </form>
          </section>
        </div>"""
    page("contact.html", "Contact", body)


def build_research():
    blocks = [
        ("snpio-logo.png", "pink", "Population Genomic Data Infrastructure (SNPio)",
         "Population genomic workflows often depend on a tangle of command-line utilities and custom conversion scripts, "
         "which makes analyses hard to reproduce. SNPio consolidates SNP parsing, filtering, visualization, genotype "
         "encoding, and summary statistics into one Python framework. Current student projects are extending it with new "
         "estimators, such as linkage disequilibrium and effective population size."),
        ("geogenie-logo.png", "cyan", "Geographic Provenance from Genomes (GeoGenIE)",
         "Where did this sample come from? GeoGenIE uses deep learning to predict geographic origin from genome-wide SNPs, "
         "with data augmentation and outlier detection that reduce the reference panel needed and improve accuracy in "
         "undersampled regions. Applications include wildlife forensics, management, and conservation."),
        ("pg-sui-logo.png", "lime", "AI-enabled Missing Genotype Imputation (PG-SUI)",
         "Missing data is everywhere in population genomics and biases results. PG-SUI uses supervised and unsupervised "
         "machine- and deep-learning models to impute missing genotypes, so researchers can make full use of incomplete "
         "datasets without extra sequencing."),
        ("super-deli-logo.png", "orange", "Machine Learning Species Delimitation (Super Deli)",
         "Species boundaries drive conservation decisions, but traditional delimitation can be subjective. Building on our "
         "work in North American box turtles, Super Deli provides objective, reproducible machine-learning approaches that "
         "integrate genetic and ecological data."),
        ("hybrid-zone-logo.png", "violet", "Evolutionary Dynamics of Hybrid Zones",
         "Hybrid zones are natural laboratories for evolution. Combining genomic clines, landscape data, and population "
         "genomics, I study how hybridization and introgression shape species, from box turtles and massasauga rattlesnakes "
         "to desert fishes, and how human activity changes those dynamics."),
        ("collaboration-logo.png", "mint", "Collaborations & Future Directions",
         "I work with a variety of collaborators across various research fields ranging from biomedical to conservation "
         "genetics to evolutionary biology. Going forward, "
         "I want to keep making AI genuinely accessible to biologists through intuitive software, training, and teaching."),
    ]
    cards = "".join(f"""
          <article class="card accent-{a}">
            <div class="item">
              <img class="logo" src="assets/images/{logo}" alt="" loading="lazy">
              <div>
                <h2>{t}</h2>
                <p>{txt}</p>
              </div>
            </div>
          </article>""" for logo, a, t, txt in blocks)
    body = banner("Research", "We use AI and machine learning to study evolution, biodiversity, and conservation, and we turn those methods into open-source software anyone can use.") + \
        '\n        <div class="wrap">' + cards + '\n          <p style="margin-top:2rem"><a class="btn pink" href="software.html">Explore our software</a> <a class="btn cyan" href="publications.html">Read our papers</a></p>\n        </div>'
    page("research.html", "Research", body)


for f in [build_index, build_research, build_software, build_publications, build_presentations, build_people,
          build_news, build_teaching, build_collaborators, build_cv, build_contact]:
    f()
print("ok")
