"""Generate the Martin Lab static pages with a shared header/footer.

Run: python3 build.py <repo_dir>
Output is plain HTML committed to the repo (no build step on Netlify).
"""
import sys, pathlib, html, json

OUT = pathlib.Path(sys.argv[1])
SITE = "https://www.martin-lab.com"
YEAR = "2026"

NAV = [
    ("research.html", "Research"),
    ("impact.html", "Impact"),
    ("software.html", "Software"),
    ("publications.html", "Publications"),
    ("presentations.html", "Talks"),
    ("teaching.html", "Teaching"),
    ("education.html", "CV"),
    ("students.html", "Students"),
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
        f'                <li{" class=\"nav-students\"" if href == "students.html" else ""}><a href="{href}"{" aria-current=\"page\"" if href == fname else ""}>{label}</a></li>'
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
    dict(date="Spring 2027", title="New course: AI for Biologists", audience="both",
         img=None,
         text="My new course, <em>AI for Biologists</em>, launches in Spring 2027. It is a hands-on introduction to machine "
              "learning and AI for biological data, open to graduate students and undergraduate juniors and seniors. "
              "<a href=\"teaching.html\">See all courses</a>."),
    dict(date="November 2026", title="Diego Ramirez presents new SNPio features at MACUB", audience="student",
         img=("macub2026-ramirez.jpg", "Diego Ramirez holding his certificate of research presentation in front of his SNPio poster at MACUB 2026"),
         text="Diego presented his poster, <em>New SNPio Features for Estimating Linkage Disequilibrium and Effective "
              "Population Size</em>, at the 59th Annual Conference of the Metropolitan Association of College &amp; "
              "University Biologists (MACUB), hosted at Seton Hall University."),
    dict(date="July 2026", title="SNPio is published in BMC Bioinformatics!", audience="both",
         img=None,
         text=f"Our paper describing SNPio, the lab's Python toolkit for population genomic data processing, is out in "
              f"<em>BMC Bioinformatics</em>. Huge congratulations to Seton Hall student co-authors Domenico Monaco and "
              f"Nadine Sharabi. <a href=\"https://doi.org/10.1186/s12859-026-06546-5\" {ext}>Read the paper</a>."),
    dict(date="April 2026", title="Two poster prizes at the Petersheim Biosymposium!", audience="student",
         img=("petersheim2026-team.jpg", "Domenico Monaco, Nadine Sharabi, and Adriano P. La Bruno with the SNPio poster at the 2026 Petersheim Biosymposium"),
         text="Overall, the Martin Lab took <strong>2nd and 3rd place</strong> in the Petersheim Biosymposium poster "
              "competition. Domenico Monaco, Nadine Sharabi, and Adriano P. La Bruno presented <em>SNPio: A Python API for Population Genomic SNP "
              "Analysis</em>. So proud of you all!"),
    dict(date="2025", title="GeoGenIE is published in Bioinformatics Advances", audience="pro",
         img=None,
         text=f"GeoGenIE, our deep-learning tool for predicting the geographic origin of samples from genomic SNPs, is now "
              f"published in <em>Bioinformatics Advances</em>. <a href=\"https://doi.org/10.1093/bioadv/vbaf250\" {ext}>Read the paper</a> "
              f"or <a href=\"https://pypi.org/project/GeoGenIE/\" {ext}>pip install GeoGenIE</a>."),
    dict(date="2025", title="Seton Hall research grant for AI in genomics", audience="pro",
         img=None,
         text="The lab received a Seton Hall University Research Council grant, <em>Harnessing AI for Genomic Data "
              "Analysis</em>, to support our AI software development."),
    dict(date="April 2025", title="The lab's first student poster", audience="student",
         img=("petersheim2025-martin-monaco.jpg", "Dr. Bradley Martin and Domenico Monaco with the SNPio poster at the April 2025 Petersheim Biosymposium"),
         text="Domenico Monaco and Nadine Sharabi presented the lab's first student poster, <em>SNPio: A Python Package "
              "for Population Genomic Analysis</em>, at Seton Hall's Petersheim Biosymposium."),
    dict(date="Fall 2024", title="The Martin Lab opens at Seton Hall University", audience="pro",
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


IMPACT = json.loads((pathlib.Path(__file__).resolve().parent / "impact.json").read_text())
TOOLS = {t["name"]: t for t in IMPACT["tools"]}
CIT = IMPACT["citations"]

def fmt(n):
    return f"{n:,}"

def total(key):
    return sum(t[key] or 0 for t in IMPACT["tools"])

def floor_to(n, step):
    return fmt(n // step * step) + "+"

PYPI_ALL, DOCKER_ALL, CONDA_ALL, RELEASES = total("pypi_all"), total("docker"), total("conda"), total("releases")
PYPI_HEAD = floor_to(PYPI_ALL, 10000)      # e.g. 170,000+
DOCKER_HEAD = floor_to(DOCKER_ALL, 500)    # e.g. 31,500+
PRO_NEWS = [n for n in NEWS if n["audience"] in ("pro", "both")]
STUDENT_NEWS = [n for n in NEWS if n["audience"] in ("student", "both") and n["date"] != "Spring 2027"]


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

def stat(num, lbl, src="", cls="", href=None):
    src_html = f'<span class="src">{src}</span>' if src else ""
    inner = f'<span class="num">{num}</span><span class="lbl">{lbl}</span>{src_html}'
    if href:
        return f'<a class="stat {cls}" href="{href}">{inner}</a>'
    return f'<div class="stat {cls}">{inner}</div>'


def news_card(n, h="h3"):
    if n["img"]:
        img = f'<img src="assets/images/lab/{n["img"][0]}" alt="{n["img"][1]}" loading="lazy">'
        cls = "news-item"
    else:
        img, cls = "", "news-item no-photo"
    return f"""          <article class="card {cls}">
            {img}
            <div>
              <p class="news-date">{n['date']}</p>
              <{h}>{n['title']}</{h}>
              <p>{n['text']}</p>
            </div>
          </article>"""


def build_index():
    news_items = "".join(
        f'<li><span class="when">{n["date"]}</span><strong>{n["title"]}</strong></li>' for n in PRO_NEWS[:4])
    sw = "".join(
        f'<a class="btn {c}" href="software.html#{s["name"].lower().replace(" ", "-")}">{s["name"]}</a>'
        for s, c in zip(SOFTWARE, ["pink", "cyan", "lime", "", "sky", "mint"]))
    stats = "".join([
        stat(PYPI_HEAD, "PyPI downloads", "all time, SNPio + PG-SUI + GeoGenIE", "pink", "impact.html"),
        stat(DOCKER_HEAD, "Docker image pulls", "ClineHelpR, SNPio, PG-SUI", "", "impact.html"),
        stat(fmt(CIT["total"]), "Citations", f"h-index {CIT['h_index']} (OpenAlex)", "lime", "impact.html#citations"),
        stat(f"{IMPACT['countries_min']}+", "Countries", "where researchers cite our software", "violet", "impact.html#who"),
    ])
    body = f"""        <div class="hero">
          <div class="wrap hero-grid">
            <div class="hero-photo">
              <img src="assets/images/lab/bradley-martin-headshot.jpg" alt="Portrait of Dr. Bradley T. Martin" width="768" height="1024">
            </div>
            <div>
              <span class="tag pink">Genomic data science &middot; AI &middot; Open-source software</span>
              <h1>Bradley T. Martin, Ph.D.</h1>
              <p class="role">Assistant Professor of Genomic Data Science &amp; Systems Biology</p>
              <p class="org">Department of Biological Sciences &middot; Seton Hall University &middot; South Orange, NJ</p>
              <p>I build AI and machine-learning software that turns large, messy genomic datasets into answers for
                 conservation, wildlife management, and evolutionary biology. Software I've built or co-developed has been
                 downloaded more than {PYPI_HEAD.rstrip("+")} times and is cited by researchers in {IMPACT['countries_min']}+ countries.</p>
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
          <section aria-label="Impact at a glance">
            <div class="stats">{stats}</div>
            <p class="note">Numbers as of {IMPACT['as_of']}. <a href="impact.html">See the full impact breakdown</a>.</p>
          </section>

          <section aria-labelledby="bring">
            <h2 id="bring">What I Bring</h2>
            <div class="grid grid-3">
              <div class="card accent-pink">
                <h3>AI for genomic data</h3>
                <p>Machine- and deep-learning methods for some of the hardest steps in population genomics: filling in missing
                   genotypes, predicting where a sample came from, and delimiting species objectively.</p>
              </div>
              <div class="card accent-cyan">
                <h3>Research software people use</h3>
                <p>Documented, versioned, and packaged for PyPI, conda, and Docker. SNPio alone has shipped
                   {TOOLS['SNPio']['releases']} releases since {TOOLS['SNPio']['first_release']}, and my tools have
                   {fmt(RELEASES)} releases in all.</p>
              </div>
              <div class="card accent-lime">
                <h3>Academic and industry experience</h3>
                <p>More than 12 years of genomic data analysis, including algorithm development for clinical Oxford Nanopore
                   sequencing as a Senior Bioinformatics Analyst at Asuragen (Bio-Techne).</p>
              </div>
            </div>
          </section>

          <section class="grid grid-2" aria-label="About">
            <div class="card accent-violet">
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
            </div>
            <div class="card accent-orange">
              <h2>Work With Me</h2>
              <p>I'm open to research collaborations, joint grant proposals, invited talks and workshops, and partnerships
                 with agencies, museums, and other groups that need population genomic analysis or machine learning.</p>
              <ul class="facts">
                <li><span class="icon" style="background:var(--sky)"><i class="fa-solid fa-dna" aria-hidden="true"></i></span>
                    <span>Population genomics, phylogenomics, hybridization, and conservation genetics</span></li>
                <li><span class="icon" style="background:var(--lime)"><i class="fa-solid fa-brain" aria-hidden="true"></i></span>
                    <span>Machine learning and deep learning for genotype data</span></li>
                <li><span class="icon" style="background:#FFB3DF"><i class="fa-solid fa-code" aria-hidden="true"></i></span>
                    <span>Research software design, packaging, and documentation</span></li>
              </ul>
              <div class="btn-row small">
                <a class="btn pink" href="contact.html">Get in touch</a>
                <a class="btn cyan" href="research.html#collaborators">Current collaborators</a>
              </div>
            </div>
          </section>

          <section class="grid grid-2" aria-label="Highlights">
            <div class="card accent-lime">
              <h2>Latest News</h2>
              <ul class="timeline">{news_items}</ul>
              <a class="btn pink" href="news.html">More Martin Lab news</a>
            </div>
            <div class="card accent-cyan">
              <h2>Our Software</h2>
              <p>Open-source tools for population genomics, machine learning, and hybrid zone analysis.</p>
              <div class="btn-row small">{sw}</div>
              <p class="note" style="margin-top:1rem"><a href="impact.html">Who uses our software?</a></p>
            </div>
          </section>

          <section class="callout" aria-labelledby="prospective">
            <div>
              <h2 id="prospective">Prospective Students</h2>
              <p>Thinking about an M.S., a Ph.D., or undergraduate research? See why students join the Martin Lab, who's in
                 the lab, and how to apply.</p>
            </div>
            <a class="btn pink" href="students.html">Visit the Students page</a>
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
        "image": "{SITE}/assets/images/lab/bradley-martin-headshot.jpg",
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
        t = TOOLS.get(s["name"])
        bits = []
        if t:
            if t["pypi_all"]: bits.append(f"<strong>{fmt(t['pypi_all'])}</strong> PyPI downloads")
            if t["docker"]: bits.append(f"<strong>{fmt(t['docker'])}</strong> Docker pulls")
            if t["releases"] and t["releases"] > 5: bits.append(f"<strong>{t['releases']}</strong> releases")
            c = CIT["software_papers"].get(s["name"])
            if c and c >= 10: bits.append(f"cited <strong>{c}</strong> times")
        stats_line = (f'<p class="tool-stats">{" &middot; ".join(bits)} &middot; <a href="impact.html">Impact</a></p>' if bits else "")
        cards.append(f"""          <article class="card accent-{s['accent']}" id="{sid}">
            <div class="item">
              {logo}
              <div>
                <h2>{s['name']}</h2>
                <p><strong>{s['tagline']}</strong></p>
                <div>{tags}</div>
                {stats_line}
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


SHU_MS = "https://www.shu.edu/academics/ms-molecular-bioscience.html"
SHU_PHD = "https://www.shu.edu/academics/phd-molecular-bioscience.html"
SHU_DUAL = "https://www.shu.edu/academics/bs-major-biology-ms-molecular-bioscience.html"
SHU_APPLY = "https://www.shu.edu/graduate-affairs/apply.html"
SHU_TOWN = "https://www.shu.edu/visit/south-orange.html"

UNDERGRADS = ["Alexander Gori", "Charli Higgins", "Falisha Johnson", "Zeniah Karim", "Ryan Korah", "Adriano P. La Bruno",
              "Matthew McAuliffe", "Abdullh Mohamed", "Domenico Monaco", "John-David Otalora", "Diego Ramirez",
              "Nadine Sharabi", "Aaron Tholborn", "Ayush Varma"]


def build_students():
    ugrads = "\n".join(f"                <li>{n}</li>" for n in UNDERGRADS)
    wins = "\n".join(news_card(n) for n in STUDENT_NEWS)
    courses = "".join(f'<li>{c["name"]}</li>' for c in COURSES)
    body = banner("Students", "Join the Martin Lab and learn to turn genomic data into discoveries with machine learning, code, "
                  "and real research questions. Here is why students join, what you'll do, and how to apply.") + f"""
        <div class="wrap">
          <div class="btn-row" style="margin-top:0;margin-bottom:1.6rem">
            <a class="btn pink" href="#apply"><i class="fa-solid fa-list-check" aria-hidden="true"></i> How to join</a>
            <a class="btn cyan" href="#lab">Meet the lab</a>
            <a class="btn lime" href="mailto:{EMAIL}?subject=Joining%20the%20Martin%20Lab"><i class="fa-solid fa-envelope" aria-hidden="true"></i> Email me</a>
          </div>

          <section aria-labelledby="why">
            <h2 id="why">Why Train in the Martin Lab</h2>
            <div class="grid grid-3x">
              <div class="card accent-pink">
                <h3>Skills that travel</h3>
                <p>Python, machine learning, Unix and high-performance computing, Git, and reproducible workflows. That's the
                   toolkit behind modern biology, biotech, and data science jobs, and you'll use it every week.</p>
              </div>
              <div class="card accent-cyan">
                <h3>Your code gets used</h3>
                <p>Students add real features to software that has been downloaded more than {PYPI_HEAD.rstrip("+")} times.
                   Right now, students are adding linkage disequilibrium and effective population size estimators to SNPio.
                   <a href="impact.html">See who uses it</a>.</p>
              </div>
              <div class="card accent-lime">
                <h3>Publish as a student</h3>
                <p>Undergraduates Domenico Monaco and Nadine Sharabi are co-authors on our SNPio paper in
                   <em>BMC Bioinformatics</em> (2026). I want your work to end up in print with your name on it.</p>
              </div>
              <div class="card accent-orange">
                <h3>Present, and win</h3>
                <p>Lab members present at Seton Hall's Petersheim Biosymposium and at regional meetings like MACUB. In 2026 the
                   lab took 2nd and 3rd place overall in the Petersheim poster competition.</p>
              </div>
              <div class="card accent-violet">
                <h3>A mentor who has worked in industry</h3>
                <p>Before Seton Hall I was a Senior Bioinformatics Analyst at Asuragen (Bio-Techne). I can help you prepare for
                   an academic career, an industry career, or both.</p>
              </div>
              <div class="card accent-mint">
                <h3>No coding experience required</h3>
                <p>I'll teach you from the ground up. Curiosity and persistence matter far more than what you already know.</p>
              </div>
            </div>
          </section>

          <section class="card accent-cyan" aria-labelledby="shu">
            <h2 id="shu">Why Seton Hall</h2>
            <ul class="facts">
              <li><span class="icon" style="background:var(--lime)"><i class="fa-solid fa-graduation-cap" aria-hidden="true"></i></span>
                  <span><strong>Graduate degrees:</strong> the <a href="{SHU_MS}" {ext}>M.S. in Molecular Bioscience</a>, with a
                  research-thesis option, and the <a href="{SHU_PHD}" {ext}>Ph.D. in Molecular Bioscience</a>. Both are
                  STEM-designated. Seton Hall undergraduates can also earn a B.S. in Biology and the M.S. in five years through the
                  <a href="{SHU_DUAL}" {ext}>3+2 dual degree</a>.</span></li>
              <li><span class="icon" style="background:var(--sky)"><i class="fa-solid fa-hand-holding-dollar" aria-hidden="true"></i></span>
                  <span><strong>Funding:</strong> teaching and research assistantships, which include tuition benefits and a stipend,
                  are available on a competitive basis. For the M.S., teaching assistantships go to full-time students doing a
                  research thesis.</span></li>
              <li><span class="icon" style="background:#FFB3DF"><i class="fa-solid fa-train-subway" aria-hidden="true"></i></span>
                  <span><strong>Location:</strong> campus is <a href="{SHU_TOWN}" {ext}>14 miles from New York City</a>, and the
                  South Orange train station, a short walk away, has direct NJ Transit service to Penn Station.</span></li>
              <li><span class="icon" style="background:var(--butter)"><i class="fa-solid fa-flask" aria-hidden="true"></i></span>
                  <span><strong>Industry nearby:</strong> New Jersey's pharmaceutical and biotech corridor is next door. Seton Hall
                  lists Bristol Myers Squibb, Merck, Pfizer, and Hackensack Meridian Health among the employers of its
                  graduates.</span></li>
              <li><span class="icon" style="background:#8FF0CE"><i class="fa-solid fa-users" aria-hidden="true"></i></span>
                  <span><strong>Small and personal:</strong> the department reports a 6:1 student-to-faculty ratio, so you'll work
                  directly with faculty, not around them.</span></li>
            </ul>
          </section>

          <section aria-labelledby="projects">
            <h2 id="projects">Projects You Could Work On</h2>
            <div class="grid grid-2x">
              <div class="card accent-pink"><h3>Extend SNPio</h3><p>Add new population genomic estimators and analyses to a
                published Python toolkit, from linkage disequilibrium to effective population size.</p></div>
              <div class="card accent-lime"><h3>Deep learning for missing data</h3><p>Help build and benchmark PG-SUI's neural
                networks for imputing missing genotypes.</p></div>
              <div class="card accent-cyan"><h3>Where did this sample come from?</h3><p>Apply and improve GeoGenIE's
                geographic-provenance models for wildlife forensics and conservation.</p></div>
              <div class="card accent-orange"><h3>Machine-learning species delimitation</h3><p>Help develop Super Deli, our
                upcoming tool for objective, reproducible species and population boundaries.</p></div>
            </div>
            <p class="note" style="margin-top:1rem">Have your own question in genomics, evolution, or conservation? Bring it, and we'll design a project around it.</p>
          </section>

          <section class="grid grid-2" id="apply" aria-label="How to join">
            <div class="card accent-violet">
              <h2>How to Join: Graduate Students</h2>
              <ol class="steps">
                <li><span><strong>Email me</strong> at <a href="mailto:{EMAIL}?subject=Prospective%20graduate%20student">{EMAIL}</a>
                    with your CV and a few sentences about what interests you.</span></li>
                <li><span><strong>Let's talk.</strong> We'll set up a video call about possible projects and whether the lab is a
                    good fit for you.</span></li>
                <li><span><strong>Apply to Seton Hall</strong> through <a href="{SHU_APPLY}" {ext}>Graduate Affairs</a>.
                    Priority deadlines are March 15 for fall and September 15 for spring, and applying by then also counts for
                    assistantship consideration. Check the <a href="{SHU_MS}" {ext}>M.S.</a> and <a href="{SHU_PHD}" {ext}>Ph.D.</a>
                    pages for current requirements.</span></li>
              </ol>
            </div>
            <div class="card accent-lime">
              <h2>How to Join: Undergraduates</h2>
              <ol class="steps">
                <li><span><strong>Email me</strong> with your year, your major, and what you'd like to learn.</span></li>
                <li><span><strong>Meet with me</strong> to talk about current projects and how many hours you can commit.</span></li>
                <li><span><strong>Start learning.</strong> New members get hands-on training in Python and genomic data before
                    taking on their own project.</span></li>
              </ol>
            </div>
          </section>

          <section id="lab" aria-labelledby="mentor">
            <h2 id="mentor">Meet Your Mentor</h2>
            <div class="card accent-pink">
              <div class="pi-card">
                <img src="assets/images/lab/bradley-martin-headshot.jpg" alt="Portrait of Dr. Bradley T. Martin" loading="lazy">
                <div>
                  <span class="tag pink">Principal Investigator</span>
                  <h3>Bradley T. Martin, Ph.D.</h3>
                  <p>I'm a computational biologist who started out chasing box turtles and fell in love with coding along the way.
                     My mentoring is hands-on: we set clear goals together, and you get real ownership of your project.
                     <a href="index.html">More about me</a>.</p>
                  <ul class="facts">
                    <li><span class="icon" style="background:var(--lime)"><i class="fa-solid fa-football" aria-hidden="true"></i></span>
                        <span>I'm an avid fantasy football player, currently in <strong>13 dynasty leagues</strong> (yes, thirteen), and I play fantasy baseball too.</span></li>
                    <li><span class="icon" style="background:#FFB3DF"><i class="fa-solid fa-rocket" aria-hidden="true"></i></span>
                        <span>Lifelong Star Trek fan. <em>Deep Space Nine</em> and <em>The Next Generation</em> are the best Treks. Engage!</span></li>
                    <li><span class="icon" style="background:var(--butter)"><i class="fa-solid fa-code" aria-hidden="true"></i></span>
                        <span>I've written my own fantasy football tools, like a dynasty trade calculator and a kicker draft-pick tracker.</span></li>
                    <li><span class="icon" style="background:#8FF0CE"><i class="fa-solid fa-shield-halved" aria-hidden="true"></i></span>
                        <span>My first research love was box turtles, and they still show up in my work.</span></li>
                  </ul>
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
{ugrads}
              </ul>
            </div>
            <div class="grid grid-3x" style="margin-top:1.8rem">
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

          <section aria-labelledby="wins">
            <h2 id="wins">Student Wins</h2>
            <div class="news-list">
{wins}
            </div>
          </section>

          <section aria-labelledby="gallery">
            <h2 id="gallery">Photo Gallery</h2>
            <div class="gallery">
              <figure><img src="assets/images/lab/petersheim2026-group.jpg" alt="Nadine Sharabi, Domenico Monaco, Adriano P. La Bruno and Dr. Martin with their SNPio poster" loading="lazy"><figcaption>Petersheim Biosymposium, 2026</figcaption></figure>
              <figure><img src="assets/images/lab/petersheim2026-monaco.jpg" alt="Domenico Monaco with the SNPio poster" loading="lazy"><figcaption>Domenico and the SNPio poster, 2026</figcaption></figure>
              <figure><img src="assets/images/lab/petersheim2025-martin-monaco.jpg" alt="Dr. Martin and Domenico Monaco at the 2025 Petersheim Biosymposium" loading="lazy"><figcaption>Petersheim Biosymposium, April 2025</figcaption></figure>
              <figure><img src="assets/images/lab/mcauliffe-lab.jpg" alt="Matthew McAuliffe working in the lab" loading="lazy" style="object-position:center 30%"><figcaption>Matthew hard at work in the lab</figcaption></figure>
            </div>
          </section>

          <section class="grid grid-2" aria-label="Courses and questions">
            <div class="card accent-orange">
              <h2>Courses I Teach</h2>
              <ul class="chips">{courses}</ul>
              <p style="margin-top:1rem">My new course, <em>AI for Biologists</em>, starts in Spring 2027 and is open to graduate
                 students and undergraduate juniors and seniors. <a href="teaching.html">See course details</a>.</p>
            </div>
            <div class="card accent-cyan faq">
              <h2>Common Questions</h2>
              <details><summary>Do I need to know how to code?</summary>
                <p>No. You don't need any programming experience to start, just curiosity. I'll teach you.</p></details>
              <details><summary>Is the lab computational or wet lab?</summary>
                <p>Computational. We work with genomic data and build software, often alongside collaborators who collect the
                   samples and generate the data.</p></details>
              <details><summary>Do you take undergraduates?</summary>
                <p>Yes. Fourteen undergraduates did research in the lab in 2026.</p></details>
              <details><summary>Is funding available for graduate students?</summary>
                <p>Seton Hall offers teaching and research assistantships with tuition benefits and a stipend on a competitive
                   basis. Email me and we can talk about options for your situation.</p></details>
            </div>
          </section>

          <section class="callout" aria-labelledby="cta">
            <div>
              <h2 id="cta">Ready to Talk?</h2>
              <p>Send me an email with a little about yourself and what excites you. I'd love to hear from you.</p>
            </div>
            <a class="btn pink" href="mailto:{EMAIL}?subject=Joining%20the%20Martin%20Lab">Email Dr. Martin</a>
          </section>
        </div>"""
    page("students.html", "Students", body,
         desc="Prospective and current students in the Martin Lab at Seton Hall University: why join, projects, how to apply for the M.S. or Ph.D., lab members, and student wins.")


def build_impact():
    dash = '<span class="muted">&ndash;</span>'
    def cell(v):
        return fmt(v) if v else dash
    rows = []
    for t in IMPACT["tools"]:
        gh = (f"&#9733; {t['stars']} &middot; {t['forks']} fork{'s' if t['forks'] != 1 else ''}"
              if t["stars"] is not None else dash)
        cites = CIT["software_papers"].get(t["name"])
        if t["name"] == "SNPio":
            cite_cell = '<span class="muted">new (2026)</span>'
        elif t["name"] == "PG-SUI":
            cite_cell = '<span class="muted">in prep.</span>'
        else:
            cite_cell = fmt(cites) if cites else dash
        name = f'<a href="software.html#{t["anchor"]}"><strong>{t["name"]}</strong></a>'
        if t["name"] == "FRAGMATIC":
            name += ' <span class="muted">(co-developed)</span>'
        rows.append(f"""                <tr><td>{name}</td><td>{cell(t['pypi_all'])}</td><td>{cell(t['pypi_30d'])}</td>"""
                    f"""<td>{cell(t['docker'])}</td><td>{cell(t['conda'])}</td><td>{gh}</td><td>{cell(t['releases'])}</td><td>{cite_cell}</td></tr>""")
    rows = "\n".join(rows)
    tot30 = total("pypi_30d")
    maxc = max(CIT["by_year"].values())
    bars = "".join(
        f'<div class="bar-row"><span class="yr">{y}</span><div class="bar-track"><div class="bar" style="width:{v / maxc * 100:.1f}%"></div></div><span class="val">{v}</span></div>'
        for y, v in CIT["by_year"].items())
    top = "".join(
        f'<li><span class="title">{t}</span><br><em>{venue}</em> &middot; <strong>{n} citations</strong> &middot; '
        f'<a href="https://doi.org/{doi}" {ext}>DOI</a></li>'
        for t, venue, doi, n in CIT["top_papers"])
    nb = IMPACT["notable"]
    chips = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    examples = "\n".join(
        f"""                <tr><td><strong>{tool}</strong></td><td>{topic}</td><td><em>{venue}</em></td><td>{inst}</td><td><a href="https://doi.org/{doi}" {ext}>DOI</a></td></tr>"""
        for tool, topic, venue, inst, doi in nb["examples"])
    stats = "".join([
        stat(PYPI_HEAD, "PyPI downloads", "all time", "pink"),
        stat(DOCKER_HEAD, "Docker image pulls", "all time", ""),
        stat(fmt(tot30), "PyPI downloads, last 30 days", "excluding mirrors", "orange"),
        stat(fmt(CIT["total"]), "Citations", f"h-index {CIT['h_index']}, i10-index {CIT['i10_index']}", "lime"),
        stat(fmt(RELEASES), "Software releases", "on PyPI", "mint"),
        stat(f"{IMPACT['countries_min']}+", "Countries", "where researchers cite our software", "violet"),
    ])
    body = banner("Impact", "Who uses the Martin Lab's open-source software and research, and how much. "
                  "Everything here is free and open source, so these numbers come from public download and citation records.") + f"""
        <div class="wrap">
          <section aria-label="Headline numbers">
            <div class="stats six">{stats}</div>
          </section>

          <section aria-labelledby="usage">
            <h2 id="usage">Software Usage</h2>
            <p class="section-intro">Downloads, container pulls, and GitHub activity for each tool. Our Python packages install
               with <code>pip</code> or <code>conda</code>, and Docker images let people run the tools without installing anything.</p>
            <div class="table-wrap">
              <table class="data-table">
                <caption class="note" style="caption-side:bottom;text-align:left;padding:.6rem .85rem">Numbers as of {IMPACT['as_of']}.</caption>
                <thead><tr><th scope="col">Tool</th><th scope="col">PyPI, all time</th><th scope="col">PyPI, last 30 days</th><th scope="col">Docker pulls</th><th scope="col">conda</th><th scope="col">GitHub</th><th scope="col">Releases</th><th scope="col">Paper citations</th></tr></thead>
                <tbody>
{rows}
                </tbody>
                <tfoot><tr><td>Total</td><td>{fmt(PYPI_ALL)}</td><td>{fmt(tot30)}</td><td>{fmt(DOCKER_ALL)}</td><td>{fmt(CONDA_ALL)}</td><td></td><td>{fmt(RELEASES)}</td><td></td></tr></tfoot>
              </table>
            </div>
          </section>

          <section class="grid grid-2" id="citations" aria-label="Citations">
            <div class="card accent-pink">
              <h2>Citations per Year</h2>
              <p>{fmt(CIT['total'])} citations across {CIT['works']} indexed works (h-index {CIT['h_index']}), according to
                 OpenAlex. Google Scholar usually counts more, so see my <a href="{SCHOLAR}" {ext}>Scholar profile</a> for its numbers.</p>
              <div class="bars" role="img" aria-label="Bar chart of citations per year, 2013 to 2026">{bars}</div>
            </div>
            <div class="card accent-cyan">
              <h2>Most-Cited Papers</h2>
              <ul class="pub-list">{top}</ul>
            </div>
          </section>

          <section class="card accent-lime" id="who" aria-labelledby="who-h">
            <h2 id="who-h">Who Builds on Our Work</h2>
            <p>Researchers at these organizations have cited ClineHelpR, FRAGMATIC, or GeoGenIE in peer-reviewed papers,
               across at least {IMPACT['countries_min']} countries on four continents.</p>
            <h3>Government agencies, museums &amp; botanical gardens</h3>
            <ul class="chips">{chips(nb['agencies'])}</ul>
            <h3 style="margin-top:1.2rem">Universities &amp; research institutes</h3>
            <ul class="chips">{chips(nb['universities'])}</ul>
            <h3 style="margin-top:1.2rem">Journals publishing work that cites our software</h3>
            <ul class="chips">{chips(nb['journals'])}</ul>
          </section>

          <section aria-labelledby="examples">
            <h2 id="examples">Recent Examples</h2>
            <div class="table-wrap">
              <table class="data-table text-cols">
                <thead><tr><th scope="col">Tool</th><th scope="col">Study</th><th scope="col">Journal</th><th scope="col">Institutions</th><th scope="col">Link</th></tr></thead>
                <tbody>
{examples}
                </tbody>
              </table>
            </div>
          </section>

          <section class="grid grid-2" aria-label="Documentation and sources">
            <div class="card accent-violet">
              <h2>Documentation &amp; Support</h2>
              <p>Every release is versioned on PyPI, and the larger packages have full documentation with tutorials and API references.</p>
              <div class="btn-row small">
                <a class="btn" href="https://snpio.readthedocs.io/" {ext}>SNPio docs</a>
                <a class="btn cyan" href="https://pg-sui.readthedocs.io/" {ext}>PG-SUI docs</a>
                <a class="btn lime" href="{GITHUB}" {ext}>GitHub</a>
              </div>
            </div>
            <div class="card accent-mint">
              <h2>Where These Numbers Come From</h2>
              <p class="note">{IMPACT['sources_note']} A citation means a paper referenced our work; it does not always mean the
                 authors ran the software. Updated {IMPACT['as_of']}.</p>
            </div>
          </section>
        </div>"""
    page("impact.html", "Impact", body,
         desc="Usage and impact of the Martin Lab's open-source genomics software: downloads, container pulls, citations, and the organizations that build on it.")


def build_news():
    items = "\n".join(news_card(n, "h2") for n in PRO_NEWS)
    body = banner("News", "Papers, software, grants, and courses from the Martin Lab. Student posters and prizes are on the "
                  "<a href=\"students.html#wins\">Students page</a>.") + \
        '\n        <div class="wrap news-list">\n' + items + "\n        </div>"
    page("news.html", "News", body)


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
    body = banner("Contact", "Questions about my research, software, or a collaboration? I'd love to hear from you. Prospective students, the <a href=\"students.html#apply\">Students page</a> explains how to join the lab.") + f"""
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
    collab = f"""
          <section id="collaborators" aria-labelledby="collab-h" style="margin-top:2.4rem">
            <h2 id="collab-h">Collaborators</h2>
            <article class="card accent-cyan">
              <div class="item">
                <div class="logo" style="display:grid;place-items:center;background:var(--sky)"><i class="fa-solid fa-dna fa-3x" style="color:#1E1233" aria-hidden="true"></i></div>
                <div>
                  <h3>Tyler K. Chafin, Ph.D.</h3>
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
              <h3>Want to collaborate?</h3>
              <p>I'm always happy to talk about projects involving population genomics, machine learning, or new software.
                 <a href="contact.html">Reach out!</a></p>
            </section>
          </section>"""
    body = banner("Research", "We use AI and machine learning to study evolution, biodiversity, and conservation, and we turn those methods into open-source software anyone can use.") + \
        '\n        <div class="wrap">' + cards + '\n          <p style="margin-top:2rem"><a class="btn pink" href="software.html">Explore our software</a> <a class="btn cyan" href="impact.html">See the impact</a> <a class="btn lime" href="publications.html">Read our papers</a></p>' + collab + '\n        </div>'
    page("research.html", "Research", body)


for f in [build_index, build_research, build_impact, build_software, build_publications, build_presentations,
          build_students, build_news, build_teaching, build_cv, build_contact]:
    f()
print("ok")
