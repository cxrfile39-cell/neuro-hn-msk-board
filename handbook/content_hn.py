# 內容來源檔（頭頸）：每一條 = (文字, "來源代號 來源代號")；純數字為 PMID，W_ 開頭為網頁
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("h-new", "先看這裡 What changed in 2025–2026", "Changes most likely to affect daily practice; details are in each chapter", [
 ("Head and neck", [
  T(["Topic", "What is new"], [
   ["Nasopharyngeal carcinoma, version 9", "T3 needs unequivocal bone invasion; advanced imaging-detected extranodal extension is N3; M1 is split at 3 lesions"],
   ["HPV-associated oropharyngeal cancer, version 9", "Unequivocal imaging-detected extranodal extension now enters clinical N staging"],
   ["Oral cavity, larynx, hypopharynx, HPV-negative oropharynx, thyroid", "UICC ninth edition applies from 2026; the 2026 AJCC list still uses the eighth"],
   ["Salivary gland carcinoma, version 9", "One system for major and minor glands; N depends on node count and extranodal extension; stage IV means M1 only"],
   ["Post-treatment follow-up", "NI-RADS MRI v2025 adds MRI-specific descriptors to the 2018 CT and PET/CT version"],
   ["Differentiated thyroid cancer", "ATA 2025 is now separate from the thyroid nodule guideline"],
   ["Retinoblastoma", "European 2025 update: contrast-enhanced high-resolution MRI within two weeks of diagnosis; CT no longer used"],
   ["Acute infection", "ESHNR 2025: no imaging for uncomplicated sinus, ear, tonsil or dental infection"]],
   "40304669 42599168 W_uicc9 W_ajcc26 41787039 40754125 40844370 40770140 40702317", ""),
 ]),
])

chap("hc-npc", "腫瘤｜鼻咽癌 Nasopharyngeal carcinoma", "", [
 ("Reading: tumor or adenoids, and what the oncologist needs", [
  ("MRI: scan from above the skull base to C3. Include T1 without fat suppression, fat-suppressed T2, contrast T1 and DWI with b ≥800 s/mm².", "40214770"),
  T(["Feature", "Nasopharyngeal carcinoma", "Adenoidal hyperplasia"], [
   ["Symmetry", "Asymmetric size: the most accurate sign (89.5%)", "Symmetric"],
   ["Deep mucosal white line", "Focal loss", "Preserved"],
   ["Contrast pattern", "Septa absent or distorted", "Vertical stripes and septa"],
   ["T2 signal", "Intermediate", "Cysts are common (41%)"]],
   "40214770", "Tumor or adenoids"),
  ("Tumor and adenoids can coexist, and adult smokers may have benign tissue in the nasopharynx.", "40214770"),
  ("Report perineural spread, nodal necrosis and radiologic extranodal extension: they affect prognosis and the radiation field.", "40214770"),
 ]),
 ("Reading: after radiotherapy", [
  T(["Finding", "Recurrence", "Mature fibrosis"], [
   ["T2", "Intermediate", "Dark"],
   ["Contrast", "Moderate", "None"],
   ["Diffusion", "Restricted", "Not restricted"]],
   "40214770", "Recurrence or scar"),
  ("An ADC cutoff of 887 × 10⁻⁶ mm²/s separated recurrence from benign change with sensitivity 87.2% and specificity 94.1%.", "40214770"),
  ("Retropharyngeal mimic: a hypertrophied superior cervical ganglion. It is elongated on coronal images, has a central dot in over 90%, and has higher ADC than a node (1.80 vs 0.73 × 10⁻³ mm²/s).", "40214770"),
  ("New clival or skull base marrow signal can be radiation injury and may persist for years. It does not always mean tumor.", "40214770"),
  ("Nasoseptal flap: a dark deep layer under a smooth, thin, T2-bright enhancing mucosal layer.", "40214770"),
 ]),
 ("Imaging and nodes", [
  ("Nasopharyngeal carcinoma most often arises in the fossa of Rosenmüller and tends to extend up to the skull base.", "21161030"),
  ("Metastatic node by MRI short axis: lateral retropharyngeal ≥5 mm, jugulodigastric ≥11 mm, other neck nodes ≥10 mm. Necrosis or extracapsular spread counts whatever the size.", "21161030"),
 ]),
 ("AJCC/UICC version 9", [
  T(["T", "Extent"], [
   ["T1", "Nasopharynx, or extension to nasal cavity or oropharynx"],
   ["T2", "Parapharyngeal space or soft tissue such as the pterygoid and prevertebral muscles"],
   ["T3", "Unequivocal invasion of skull base (including pterygoid structures), sinuses or cervical vertebrae"],
   ["T4", "Intracranial extension, cranial nerves, hypopharynx, orbit (including inferior orbital fissure), parotid, or soft tissue beyond the lateral pterygoid muscle"]],
   "41669725", ""),
  T(["N and M", "Definition"], [
   ["N1", "Unilateral cervical and/or any retropharyngeal nodes, ≤6 cm, above the lower border of the cricoid"],
   ["N2", "Bilateral cervical nodes, same limits"],
   ["N3", ">6 cm, below the cricoid, or advanced extranodal extension into muscle, skin or neurovascular structures"],
   ["M1a / M1b", "≤3 / >3 metastatic lesions"]],
   "41669725", ""),
  T(["Stage", "Nasopharynx"], [
   ["IA / IB", "T1–2 N0 / T0–2 N1"],
   ["II", "T0–2 N2; T3 N0–2"],
   ["III", "T4 any N; any T N3"],
   ["IVA / IVB", "M1a / M1b"]], "W_t9pha"),
  ("Sclerosis alone no longer makes T3: look for cortical destruction, marrow extension or an intraosseous mass.", "41669725"),
  ("Advanced extranodal extension of retropharyngeal nodes does not count as N3. Irregular margins or matting alone are not enough either.", "41669725"),
 ]),
 ("After treatment", [
  ("MRI NI-RADS agreement was moderate (κ = 0.41). On the first follow-up scan, enhancement was read inconsistently between an expert and residents, but DWI agreed well (κ = 0.79).", "40167934"),
 ]),
])

chap("hc-opc", "腫瘤｜口咽癌與口腔癌 Oropharyngeal and oral cavity cancer", "", [
 ("Reading: oropharynx and oral cavity", [
  T(["MRI feature", "HPV-positive", "HPV-negative"], [
   ["Exophytic primary", "73%", "63%"],
   ["Ulceration", "10%", "20%"],
   ["Primary necrosis", "9%", "19%"],
   ["Cystic nodes (two studies)", "45%; 39.4%", "32%; 18.5%"],
   ["Clustered nodes", "38%", "28%"],
   ["Mean ADC", "Lower", "Higher"]],
   "38893224", "HPV status on MRI"),
  ("These are group differences and they overlap. MRI can suggest HPV status but does not prove it.", "38893224"),
  ("Depth of invasion is measured from a reference line along the adjacent normal epithelium. Unlike tumor thickness, it does not change with exophytic or endophytic growth.", "38273911"),
  ("In tongue cancer, MRI overestimated depth by 1.90 mm on average compared with pathology. Mention this when the value is close to a T-stage cutoff.", "38273911"),
  ("Most of the pooled depth-of-invasion studies had a high risk of bias.", "38273911"),
 ]),
 ("HPV-associated oropharyngeal cancer", [
  ("HPV-positive primary tumors are smaller, more often exophytic, and less often ulcerated or necrotic than HPV-negative tumors.", "34455992"),
  ("Extranodal extension in HPV-positive disease: CT has a pooled sensitivity of 77% and specificity of 60%; no imaging gold standard exists.", "36071683"),
 ]),
 ("HPV-associated (p16-positive) oropharynx: AJCC/UICC version 9", [
  T(["Category", "Clinical definition"], [
   ["T1 / T2", "≤2 cm / >2 to 4 cm"],
   ["T3", ">4 cm, or lingual surface of the epiglottis"],
   ["T4", "Larynx, deep tongue muscle, pterygoid muscles or plates, hard palate, mandible, nasopharynx, skull base, or encased carotid"],
   ["N1", "Ipsilateral nodes ≤6 cm without extranodal extension"],
   ["N2", "Contralateral or bilateral nodes ≤6 cm without extension, or ipsilateral with unequivocal extension"],
   ["N3", "Any node >6 cm, or contralateral or bilateral with unequivocal extension"]], "W_t9pha W_ajhpv"),
  ("Rule of thumb: unequivocal extranodal extension raises clinical N1 or N2 by one category.", "W_ajhpv"),
  T(["Clinical stage", "TNM"], [
   ["I", "T0 N1; T1–2 N0–1"], ["II", "T0–2 N2; T3 N0–2"], ["III", "Any T N3; T4 any N"], ["IV", "M1"]], "W_t9pha"),
 ]),
 ("HPV-independent (p16-negative) oropharynx: UICC ninth edition", [
  T(["T", "Extent"], [
   ["T1 / T2", "≤2 cm / >2 to 4 cm"],
   ["T3", ">4 cm, or lingual surface of the epiglottis"],
   ["T4a", "Larynx, deep tongue muscle, medial pterygoid, hard palate or mandible"],
   ["T4b", "Lateral pterygoid, pterygoid plates, nasopharynx, skull base, or encased carotid"]], "W_t9pha"),
 ]),
 ("Extranodal extension on imaging", [
  ("Version 9 counts only unequivocal imaging-detected extranodal extension. Read it cautiously, because reader variability is high.", "42599168"),
  ("In the PATHOS trial, imaging had at best 56.4% sensitivity for pathological extranodal extension. Reader agreement rose from fair (0.34) to very good (0.88) after a second review.", "41310164"),
 ]),
 ("Oral cavity: UICC ninth edition", [
  T(["T", "Size and depth of invasion (DOI)"], [
   ["T1", "≤2 cm and DOI ≤5 mm"],
   ["T2", "≤2 cm with DOI >5 to 10 mm, or >2 to 4 cm with DOI ≤10 mm"],
   ["T3", ">2 to 4 cm with DOI >10 mm, or >4 cm with DOI ≤10 mm"],
   ["T4a", ">4 cm with DOI >10 mm, or through cortical bone, maxillary sinus or facial skin"],
   ["T4b", "Masticator space, pterygoid plates, skull base, or encased internal carotid artery"]],
   "W_t9oral 41669739", "Same T cutoffs as AJCC eighth edition"),
  T(["Clinical N", "Definition"], [
   ["N1", "One ipsilateral node ≤3 cm"],
   ["N2a / N2b / N2c", "One ipsilateral >3 to 6 cm / several ipsilateral ≤6 cm / bilateral or contralateral ≤6 cm"],
   ["N3a / N3b", ">6 cm / any node with clinical extranodal extension"]], "W_t9oral W_t9lar", "N1–N3a: without extranodal extension. Also used for larynx"),
  T(["Stage", "Oral cavity, p16-negative oropharynx, larynx and hypopharynx"], [
   ["I / II", "T1 N0 / T2 N0"], ["III", "T3 N0; T1–3 N1"], ["IVA", "T4a N0–2; T1–3 N2"], ["IVB", "T4b any N; any T N3"], ["IVC", "M1"]], "W_t9oral W_t9pha W_t9lar"),
  ("In the ninth edition, unequivocal extranodal extension for clinical N3 may be defined by imaging.", "W_t9upd"),
  ("Measure radiologic DOI from a plane just beneath the closest intact mucosa to the deepest point. Tumor thickness starts at the tumor surface instead.", "W_t9upd | W_t9upd"),
  ("The 2026 AJCC list keeps the eighth edition for oral cavity, larynx, hypopharynx and p16-negative oropharynx, so state which system you report.", "W_ajcc26"),
  ("Superficial erosion of bone or tooth socket by a gingival tumor is not T4.", "41669739"),
  ("Contrast-enhanced MRI is preferred for tongue and floor of mouth; post-contrast T1 correlates best with pathological DOI. Edema and inflammation can exaggerate it.", "41669739"),
  ("CT is best for cortical bone. The puffed-cheek technique separates mucosa from the alveolar ridge.", "41669739"),
  ("Elective neck dissection thresholds cluster around a DOI of 4 mm, or 3 mm in high-risk subsites.", "41749951"),
 ]),
])

chap("hc-lar", "腫瘤｜喉癌與下咽癌 Larynx and hypopharynx", "", [
 ("Vocal cord paralysis: signs and search path", [
  ("Most specific signs: wide laryngeal ventricle, medially displaced thick aryepiglottic fold and dilated piriform sinus on the paralyzed side.", "25315036"),
  ("Scan contrast-enhanced CT from the midbrain to the aortic arch, including the aortopulmonary window. Acquire it in quiet breathing and reformat parallel to the true cords.", "25315036"),
  ("Use MRI for the medulla, cisterns and jugular foramen, especially when other cranial nerves are affected.", "25315036"),
  ("Mimics: cord tumor, arytenoid dislocation after intubation and cord fibrosis. On FDG PET, uptake in the healthy cord can look like tumor.", "25315036"),
 ]),
 ("Staging points", [
  ("Laryngeal cancer reaching the pre-epiglottic or paraglottic space is at least T3; these spaces cannot be seen at laryngoscopy.", "28627987"),
  ("Laryngeal cartilage invasion: MRI is more sensitive than CT, but peritumoral inflammation can mimic it. Inflamed cartilage is brighter on T2 and enhances more than the tumor.", "28627987"),
  ("Supraglottic tumors drain mainly to upper jugular nodes; glottic tumors have sparse lymphatic drainage.", "28627987"),
 ]),
 ("Larynx T category: UICC ninth edition", [
  T(["T", "Supraglottis", "Glottis"], [
   ["T1", "One subsite, mobile cords", "Cords only, mobile (T1a one, T1b both)"],
   ["T2", "More than one subsite, glottis or outside supraglottis; not fixed", "Supraglottis or subglottis, or impaired mobility"],
   ["T3", "Fixed cord, postcricoid area, pre-epiglottic or paraglottic space, or inner thyroid cortex", "Fixed cord, paraglottic space or inner thyroid cortex"],
   ["T4a", "Through thyroid cartilage or beyond the larynx", "Through outer thyroid cortex or beyond the larynx"],
   ["T4b", "Prevertebral space, encased carotid or mediastinum", "Same"]], "W_t9lar"),
  ("Subglottis: T2 reaches the cords, T3 has cord fixation, and T4a invades cricoid or thyroid cartilage or goes beyond the larynx.", "W_t9lar"),
 ]),
 ("Hypopharynx T category: UICC ninth edition", [
  T(["T", "Extent"], [
   ["T1", "One subsite and ≤2 cm"],
   ["T2", "More than one subsite or adjacent site, or >2 to 4 cm; hemilarynx not fixed"],
   ["T3", ">4 cm, fixed hemilarynx, or esophageal mucosa"],
   ["T4a", "Thyroid or cricoid cartilage, hyoid, thyroid gland, esophagus beyond mucosa, or central soft tissue"],
   ["T4b", "Prevertebral fascia, encased carotid or mediastinum"]], "W_t9pha"),
  ("Stage groups are the same as for oral cavity.", "W_t9pha W_t9oral"),
 ]),
 ("Larynx preservation", [
  ("A 2025 international Delphi process approved 137 statements covering T2–T4a disease, salvage surgery and surveillance.", "40318658"),
 ]),
 ("Metastatic work-up in early disease", [
  ("In 30 patients with T1–T2 N0 laryngeal cancer at one center, systemic imaging found no metastasis but found 2 other primary tumors.", "40709667"),
 ]),
])

chap("hc-sal", "腫瘤｜唾液腺 Salivary glands", "", [
 ("Parotid mass on MRI", [
  T(["Tumor", "T2", "ADC", "Dynamic curve"], [
   ["Pleomorphic adenoma", "Bright, lobulated, dark capsule", "High (means 1.35–2.15)", "Slow, little or no washout"],
   ["Warthin tumor", "Low to intermediate; T1-bright cysts", "Low, mostly <1.0", "Early peak with marked washout"],
   ["Malignant tumor", "Often low if cellular; ill-defined", "Low to intermediate (means 0.8–1.53)", "Fast peak ≤120 s, washout <30%"],
   ["Schwannoma or neurofibroma", "Target or fascicular sign", "1.41–1.91 (neurofibroma)", "—"]],
   "36160835", "ADC in 10⁻³ mm²/s. Benign and malignant values overlap"),
  ("Bright T2, sharp margin, lobulation and a dark rim predicted pleomorphic adenoma with 95% specificity but only 43.9% sensitivity.", "36160835"),
  ("Low-grade mucoepidermoid carcinoma can look benign: smooth margin and mucin cysts bright on T1 and T2.", "36160835"),
 ]),
 ("Tumor types and spread", [
  ("Most parotid tumors are benign (about 80%). The smaller the gland, the higher the malignancy rate: 40–50% in the submandibular gland.", "17485257"),
  ("Pleomorphic adenoma is the commonest parotid tumor, followed by Warthin tumor. Warthin tumor can have a lower ADC than malignant tumors.", "29770262 | 17485257"),
  ("Perineural tumor spread mostly follows the trigeminal and facial nerves. Look for obliterated fat pads and denervated muscles; up to 40% of patients are asymptomatic.", "30446949"),
 ]),
 ("AJCC/UICC version 9", [
  ("Major and minor salivary gland carcinomas now share one staging system.", "41787039"),
  T(["N", "Definition"], [
   ["N0", "No nodal disease"],
   ["N1", "1–3 nodes without extranodal extension"],
   ["N2", ">3 nodes, or any extranodal extension"]],
   "41787039 41678147", "Clinical staging uses the node count and extranodal extension seen on imaging"),
  T(["T", "Extent"], [
   ["T1 / T2", "≤2 cm / >2 to 4 cm, inside the gland"],
   ["T3", ">4 cm, or gross extension outside the gland"],
   ["T4a", "Adjacent skin, bone, cartilage, solid organ, esophagus, trachea or a named nerve"],
   ["T4b", "Encased carotid, skull base, spine, intracranial, orbital apex, prevertebral or masticator space, or mediastinum"]], "W_t9sal"),
  T(["Stage", "TNM"], [
   ["I / II", "T1 N0 / T2 N0"], ["IIIA", "T3–4 N0; T1–2 N1"], ["IIIB", "T1–2 N2; T3–4 N1–2"], ["IV", "M1"]], "W_t9sal"),
  ("Five-year survival in the derivation cohort was 87.2% for N0 and 41.4% with pathological extranodal extension.", "41678147"),
 ]),
 ("AI on ultrasound", [
  ("Pooled sensitivity 0.91 and specificity 0.86 for malignancy. For pleomorphic adenoma versus Warthin tumor they were 0.81 and 0.88.", "41485242"),
 ]),
])

chap("hc-fu", "腫瘤｜淋巴結與治療後追蹤 Nodes and post-treatment surveillance", "", [
 ("Reading: post-treatment PET/CT pitfalls", [
  T(["Looks like recurrence", "Clue that it is not"], [
   ["Mucosal and muscle uptake in the radiation field", "Diffuse and symmetric; no mass on CT; falls over time"],
   ["Focal uptake in the remaining tongue", "Physiologic after partial resection"],
   ["Abscess or fistula", "Fluid with an air pocket; linear uptake along the tract"],
   ["Osteoradionecrosis", "Bone erosion and fragmentation on CT; FDG avidity is not specific"],
   ["Uptake at the flap donor site", "Chest or abdominal wall inflammation can mimic metastasis"]],
   "25210280", "PET/CT traps"),
  ("Wait about 12 weeks after radiotherapy: earlier scans can mislead, and later scans can make salvage surgery harder. No uptake at the primary and nodes has a high negative predictive value.", "25210280"),
  ("Fat-containing flaps are expected. An enhancing, FDG-avid nodule in the flap or at its margin is suspicious.", "25210280"),
  ("Review the whole body: second primaries and rare sites such as skin, muscle and the gastrostomy tract.", "25210280"),
 ]),
 ("NI-RADS categories", [
  T(["Category", "Meaning", "Recurrence: primary / node", "Linked action"], [
   ["1", "No evidence of recurrence", "4.2% / 3.5%", "Routine surveillance"],
   ["2", "Low suspicion; primary 2a mucosal, 2b deep", "29.0% / 14.3%", "2a: direct inspection; 2b or node: short-term follow-up"],
   ["3", "High suspicion", "74.4% / 73.3%", "Biopsy"],
   ["4", "Known recurrence", "—", "Clinical management"]],
   "41519917", "Recurrence rates are for CT and PET/CT, not MRI"),
  ("NI-RADS 0: relevant prior imaging is missing and would change the reading.", "41519917"),
  ("If perineural recurrence is a concern, MRI is preferred, because FDG PET is insensitive to it.", "41519917"),
  ("MRI: recurrence tends to show intermediate T2 signal and an ADC below about 1.3 × 10⁻³ mm²/s; scar is dark on T1 and T2.", "41519917"),
 ]),
 ("When to scan and when to stop", [
  ("PET/CT at 12 weeks has pooled sensitivity of 86.2% and specificity of 82.3% at the primary site.", "41519917"),
  ("Surveillance imaging can stop when PET with contrast-enhanced CT is negative at 8–12 weeks and again six months later.", "41519917"),
  ("About 95% of asymptomatic squamous cell recurrences are found within 2 years. Adenoid cystic carcinoma can recur late.", "41519917"),
 ]),
 ("Reader agreement", [
  ("MRI NI-RADS after oropharyngeal cancer: agreement was moderate (κ = 0.53). The first post-treatment MRI was hardest to read.", "41910910"),
 ]),
 ("Extranodal extension: pathology", [
  ("Viable tumor must cross the original node capsule and directly contact the tissue outside. Matting by tumor is major extranodal extension; fusion by fibrosis or inflammation is not.", "39918634"),
 ]),
 ("Unknown primary", [
  ("FAPI PET/CT detected primary sites better than FDG PET/CT in head and neck unknown primary. The review pooled only four studies.", "40714678"),
 ]),
])

chap("hc-sb", "腫瘤｜顱底與小腦橋腦角 Skull base and cerebellopontine angle", "", [
 ("Perineural spread checklist", [
  ("Protocol: thin sections of 3 mm or less with a field of view of 18 cm or less, plus 3D imaging. Scan within 1 month before surgery.", "34255618"),
  T(["Step", "Look for"], [
   ["1. Fat pads", "Lost fat in the pterygopalatine fossa, retroantral region, foramen ovale level or stylomastoid foramen"],
   ["2. Foramina", "Widening or excess enhancement"],
   ["3. Nerve", "Diffuse enhancement with loss of the normal “target” or “tram-track” venous plexus"],
   ["4. Ganglion and sinus", "Enhancing or full Meckel cave and cavernous sinus"],
   ["5. Muscles", "Acute denervation (<1 month): T2-bright, swollen, enhancing"]],
   "34255618", ""),
  ("Enhancement of the facial nerve in the cisternal, canalicular or proximal extracranial segment is always suspicious. The geniculate and tympanic segments can enhance normally.", "34255618"),
  ("Adenoid cystic carcinoma has the highest relative rate. 3 T MRI reached 95% sensitivity and 84% specificity for large nerves in one study.", "34255618"),
 ]),
 ("Cerebellopontine angle", [
  ("Vestibular schwannoma: 70–80% of extra-axial cerebellopontine angle masses; avid enhancement; moderate or large tumors tend to widen the internal auditory canal.", "28546250"),
  ("Meningioma instead has a dural base, may calcify and may show a dural tail.", "28546250"),
  ("Enlargement soon after radiosurgery is usually edema and rarely means treatment failure.", "28546250"),
 ]),
 ("Vestibular schwannoma follow-up", [
  ("British Skull Base Society: use high-resolution MRI with T1, T2 and FIESTA/CISS. Contrast is not needed in untreated tumors, and linear measurement is sufficient.", "41140421"),
  ("Scan less often over time. Surveillance may stop when the remaining lifetime growth risk is below 0.5% (about 8.5 years).", "41140421"),
  T(["Serviceable hearing kept", "2 y", "5 y", "10 y"], [
   ["Observation", "78%", "59%", "47%"],
   ["Radiosurgery", "71%", "59%", "38%"],
   ["Microsurgery", "48%", "40%", "32%"]],
   "40470934", "Congress of Neurological Surgeons 2025"),
 ]),
 ("Paraganglioma", [
  ("Carotid body paraganglioma splays the internal and external carotid arteries (lyre sign); glomus vagale displaces them together. Flow voids and a “salt and pepper” appearance are typical.", "30830483"),
  ("Pheochromocytoma and paraganglioma: tracer choice depends on site and genotype; options include ⁶⁸Ga-DOTA-SSA, ¹⁸F-FDOPA, ¹²³I-MIBG and FDG.", "38206185"),
 ]),
 ("Skull base chordoma", [
  ("Treat at experienced centers with maximal safe surgery followed by high-dose conformal radiotherapy (2026 global consensus).", "42424068"),
 ]),
])

chap("ht-tb", "顳骨｜膽脂瘤、聽力與耳鳴 Temporal bone, hearing and tinnitus", "", [
 ("Chronic otitis media: which scan", [
  ("CT with 0.625–1.25 mm sections and a sharp kernel shows ossicles, bone erosion and mastoid air cells.", "40901344"),
  ("Add MRI with DWI for cholesteatoma and suspected intracranial spread: abscess, meningitis or sigmoid sinus thrombosis. Reported DWI sensitivity is 88% and specificity 96%.", "40901344"),
  ("Labyrinthitis: focal loss of fluid signal in the vestibule or semicircular canals on 3D CISS.", "40901344"),
 ]),
 ("Cholesteatoma", [
  ("Cholesteatoma: high signal on non-echo-planar DWI with low ADC; lesions as small as 2 mm detectable without contrast.", "27558789"),
  ("DWI false positives: cerumen, proteinaceous fluid, nonspecific inflammation.", "27558789"),
  ("Pars flaccida cholesteatoma: lateral to the ossicles, malleus displaced medially, scutum eroded.", "31578644"),
  ("Report lateral semicircular canal fistula and the clinically hidden anterior epitympanic recess and sinus tympani.", "31578644"),
  ("ESHNR: CT is first line before surgery; MRI is for selected cases. Non-echo-planar DWI is the best sequence for residual disease.", "39186104"),
  T(["Postoperative MRI", "Timing"], [
   ["Acquired cholesteatoma", "First scan more than 12 months after surgery"],
   ["Congenital cholesteatoma", "First scan more than 18 months after surgery"],
   ["Duration", "At least 5 years"]],
   "39186104", "Earlier scans can miss residual disease smaller than 2–3 mm"),
  ("DWI mimics after surgery include cerumen, bone or cartilage graft and Silastic sheeting.", "39186104"),
 ]),
 ("Otosclerosis", [
  ("Fenestral type: hypodense focus at the fissula ante fenestram. Retrofenestral (cochlear) type: double-ring appearance around the cochlea (Valvassori sign).", "40534439"),
  ("High-resolution CT sensitivity ranges from 60% to 95%, so a normal CT does not exclude it.", "40534439"),
 ]),
 ("Inner ear malformation and cochlear implant", [
  ("Enlarged vestibular aqueduct (Valvassori): >1.5 mm at the midpoint between labyrinth and operculum. Always report the cochlear nerve.", "34196909"),
  ("In a 16-country survey, all centers used both CT and MRI before cochlear implantation. MRI was valued for diagnosis and candidacy, CT for surgical planning.", "41696991"),
 ]),
 ("Tinnitus", [
  T(["Presentation", "Imaging"], [
   ["Unilateral, non-pulsatile", "MRI for retrocochlear disease such as vestibular schwannoma"],
   ["Pulsatile, vascular mass behind the eardrum", "High-resolution temporal bone CT"],
   ["Pulsatile, normal otoscopy", "CTA, or MR with MRA and MRV"]],
   "38040471 39747584", ""),
  ("Image every patient with pulsatile tinnitus. If the first test is negative but suspicion of objective pulsatile tinnitus remains, use a second one.", "39747584"),
  ("Targeted imaging finds a cause in more than 75% of pulsatile tinnitus.", "42880154"),
 ]),
 ("Temporal bone fracture", [
  ("Classify as otic capsule sparing or otic capsule disrupting; this predicts complications.", "27648399"),
  ("Check for facial nerve injury, CSF leak and hearing loss.", "27648399"),
 ]),
])

chap("ht-sinus", "鼻竇與鼻腔 Sinonasal", "", [
 ("Sinonasal mass: CT and MRI clues", [
  ("Use both: CT for bone, MRI to separate T2-dark tumor from T2-bright mucosa and secretions. Dural thickening ≥2 mm or nodular enhancement suggests dural invasion.", "40860819"),
  T(["Tumor", "Clue"], [
   ["Inverted papilloma", "Convoluted cerebriform pattern on T2 and enhanced T1"],
   ["Juvenile angiofibroma", "Flow voids with bright stroma: “salt and pepper”"],
   ["Schwannoma", "T2 target sign: dark center, bright rim"],
   ["Mucosal melanoma", "T1 bright and T2 dark if pigmented; septate pattern on T1"],
   ["Rhabdomyosarcoma", "ADC about 0.99 × 10⁻³ mm²/s, lower than sinus carcinoma"],
   ["Osteosarcoma", "Ivory, cotton-wool or sunburst tumor bone"]],
   "40860819", ""),
  ("After surgery, scar is T2 dark; recurrence is brighter or enhances more. Add ADC and dynamic imaging when unsure.", "40860819"),
 ]),
 ("When to image", [
  ("Acute rhinosinusitis is a clinical diagnosis and does not need imaging. Severe headache, proptosis, visual change or facial swelling suggests a complication and calls for prompt imaging.", "40702317"),
  ("Nasal obstruction (ESHNR 2026): history and endoscopy first; CT for structural causes, especially before surgery. In epistaxis, image severe, recurrent or posterior bleeding.", "41697295"),
  ("CT shows bone and anatomical variants. MRI shows orbital and intracranial complications and separates tumor from secretions (ACR 2021).", "35550800"),
 ]),
 ("Infection", [
  T(["Fungal sinusitis", "Imaging"], [
   ["Acute invasive", "Unilateral opacification; periantral fat infiltration may precede bone erosion; non-enhancing mucosa, “black turbinate”"],
   ["Allergic", "Hyperattenuating mucin filling several sinuses; expansion and bone remodeling"],
   ["Fungus ball", "One sinus, usually maxillary; dense central focus; dark on T1 and T2"]],
   "23961027", ""),
  ("Chandler classification: preseptal cellulitis, orbital cellulitis, subperiosteal abscess, orbital abscess, cavernous sinus thrombosis.", "26253983"),
  ("Intracranial complications of bacterial sinusitis: epidural or subdural empyema, cerebritis, abscess, meningitis.", "26253983"),
 ]),
 ("Sinonasal tumors", [
  ("Squamous cell carcinoma is the most common malignant sinonasal tumor (80%), followed by adenocarcinoma.", "22571851"),
  ("Unenhanced T1 and T2 MRI help separate tumor from mucus or fluid-filled sinuses.", "22571851"),
  ("Bone remodeling does not exclude malignancy: sarcoma, minor salivary gland carcinoma, plasmacytoma, large cell lymphoma and olfactory neuroblastoma can remodel bone.", "22571851"),
  ("Juvenile nasopharyngeal angiofibroma: adolescent male, tumor at the pterygoid plates that grows into and widens the pterygopalatine fossa.", "22571851"),
  ("On CT always check the orbital walls, cribriform plate, pterygopalatine fossa, pterygoid plates and posterior wall of the frontal sinus.", "22571851"),
 ]),
 ("Sinonasal squamous cell carcinoma (REFCOR 2026)", [
  ("Use facial CT plus MRI for local extent. Follow for at least 5 years: four times a year in years 1–2, three times in year 3, then twice a year.", "42409684"),
  ("Resect inverted papilloma because it can become malignant.", "42409684"),
 ]),
])

chap("ht-orbit", "眼眶 Orbit", "", [
 ("Orbital mass: diffusion and signal", [
  T(["Lesion", "Clue"], [
   ["Lymphoma", "Molds around the globe; ADC usually 0.44–0.92"],
   ["Orbital inflammation", "T2 iso to dark; ADC 1.02–2.28"],
   ["IgG4-related disease", "Dark on T1 and T2 with marked enhancement"],
   ["Optic nerve sheath meningioma", "Tram-track or doughnut enhancement around the nerve"],
   ["Optic glioma", "Nerve itself enlarged; high ADC; variable enhancement"],
   ["Cavernous malformation", "Well defined; enhancement starts at one point"],
   ["Schwannoma", "Well defined; enhancement starts over a wide area"],
   ["Uveal melanoma", "Bright T1, dark T2"],
   ["Rhabdomyosarcoma", "Low ADC (mean 0.72 in one series)"]],
   "26518678 36292065", "ADC in 10⁻³ mm²/s"),
  ("An ADC threshold of 1.0–1.15 × 10⁻³ mm²/s predicted malignancy with 95% sensitivity and 91% specificity in one study.", "26518678"),
 ]),
 ("Orbital trauma CT", [
  ("Orbital emphysema is an indirect sign of a subtle medial wall fracture. Report floor defects larger than 50% or 1 cm², herniated fat and muscle entrapment.", "35022818"),
  ("Open globe: altered contour, volume loss, scleral gap, intraocular foreign body or gas. CT sensitivity is only a little above 75%, so a normal scan does not exclude it.", "35022818"),
  ("Wood can look like linear air. Plastic is often invisible, so gas in the globe may be the only clue.", "35022818"),
  ("With sudden visual loss, check the orbital apex, optic canal and retrobulbar hematoma. Do not mistake drusen, scleral plaques, lens implants or a scleral buckle for injury.", "35022818"),
 ]),
 ("Orbital masses", [
  ("Cavernous hemangioma is the commonest benign orbital lesion in adults. Orbital lymphoma has lower ADC than benign masses.", "26518678"),
 ]),
 ("Retinoblastoma", [
  ("Most common intraocular tumor in children. Ultrasound shows an echogenic mass with fine calcifications.", "21850471"),
  ("MRI evaluates postlaminar optic nerve invasion, massive choroidal or scleral invasion and anterior segment involvement, the key risk factors for metastasis and recurrence.", "21850471"),
  ("Include the brain: trilateral retinoblastoma (an associated intracranial PNET) occurs in 5–15% of the hereditary group.", "21850471"),
  ("CT is no longer indicated in children with leukocoria: it adds ionizing radiation without diagnostic value.", "21850471"),
 ]),
 ("Retinoblastoma MRI protocol (Europe 2025)", [
  ("Do high-resolution contrast-enhanced MRI under general anesthesia within two weeks of diagnosis. Use 3 T with a head coil, or 1.5 T with surface coils.", "40770140"),
  T(["Sequence", "Key requirement"], [
   ["3D heavily T2-weighted", "≤0.5 mm slices; preferably include the pineal gland"],
   ["2D T1 before and after contrast", "Along the optic nerve; ≤2 mm slices, ≤0.3 × 0.3 mm in plane"],
   ["DWI", "Multi-shot or non-echo-planar, <4 mm slices"],
   ["Post-contrast 3D T1 of the brain", "Pineal and suprasellar regions, leptomeninges"]],
   "40770140", ""),
  ("Add the whole spine if a midline intracranial embryonal tumor is suspected.", "40770140"),
 ]),
 ("Thyroid eye disease", [
  ("MRI separated active from inactive disease with a pooled AUC of 0.84. Extraocular muscles were the most useful tissue; all studies had a high risk of bias.", "41808083"),
 ]),
])

chap("ht-jaw", "顎骨、顳顎關節與顏面骨折 Jaw, TMJ and facial fractures", "", [
 ("Jaw lesion on CT and MRI", [
  ("Ameloblastoma: expansile, with high T2 and enhancing septa or mural nodules. Keratocyst: lucent, scalloped, often around a posterior mandibular molar crown, without internal enhancement.", "31312967"),
  T(["Facial bone lesion in a child", "Clue"], [
   ["Langerhans cell histiocytosis", "Well-defined lysis, T2 bright, strong enhancement, ADC >1.2"],
   ["Fibrous dysplasia", "Ground glass blending with normal bone; bone shape preserved"],
   ["Ossifying fibroma", "Similar matrix, but a well-defined border"],
   ["Ewing sarcoma", "Marked restriction, ADC below 0.9–1.0"],
   ["Lymphoma", "Very low ADC, 0.4–0.7"]],
   "28289810", "ADC in 10⁻³ mm²/s"),
 ]),
 ("Jaw cysts", [
  ("Dentigerous cyst: unilocular, sclerotic border, around the crown of an unerupted tooth.", "24323536"),
  ("Odontogenic keratocyst: grows along the length of the mandible with little expansion; about 30% are associated with an unerupted tooth.", "30066143"),
 ]),
 ("Temporomandibular joint", [
  ("MRI is the modality of choice. Use sagittal oblique and coronal images with the mouth closed and open.", "35454054"),
  ("Closed mouth: the posterior band of the disc should lie near 12 o’clock. More than 30° anterior to vertical means anterior displacement.", "35454054"),
  ("Disc displacement is the main cause of internal derangement.", "35454054"),
 ]),
 ("Facial fractures", [
  T(["Le Fort", "Distinguishing break (all involve the pterygoid plates)"], [
   ["I", "Anterolateral margin of the nasal fossa"],
   ["II", "Inferior orbital rim"],
   ["III", "Zygomatic arch"]],
   "32193796", ""),
  ("Orbital fracture: report the position and shape of the inferior rectus, since entrapment causes diplopia.", "32193796"),
  ("Naso-orbito-ethmoid fracture: classified by injury at the medial canthal tendon attachment; the nasofrontal duct may be disrupted.", "32193796"),
 ]),
 ("Facial pain (ESHNR 2025)", [
  ("The mouth and teeth are the usual source. Use CT or MRI selectively in non-dental pain when a structural cause is suspected.", "41137919"),
 ]),
 ("Osteonecrosis of the jaw", [
  ("Medication-related osteonecrosis (MASCC/ISOO 2025): radiographs, cone-beam CT, CT, MRI and nuclear imaging are all in use. The statement describes how to choose among them.", "40944737"),
  ("Osteoradionecrosis (ISOO–MASCC–ASCO 2024): evidence for hyperbaric oxygen is limited and its use remains largely unjustified.", "38691821"),
 ]),
])

chap("ht-inf", "頸部｜感染、先天與假性病灶 Neck infection, congenital and pseudolesions", "", [
 ("Vascular anomalies of the neck", [
  T(["Lesion", "MRI clue"], [
   ["Infantile hemangioma, growing", "T2 bright, avid enhancement, flow voids; fat appears as it involutes"],
   ["Venous malformation", "T2 bright tubules, delayed enhancement; phleboliths are highly specific"],
   ["Lymphatic malformation", "Transspatial cysts, macrocystic >2 cm or microcystic <2 cm; at most rim enhancement; fluid levels after bleeding"],
   ["Arteriovenous malformation", "Flow voids on T1 and T2 with early venous filling, no solid mass"]],
   "32034537", ""),
 ]),
 ("Deep neck infection", [
  ("Retropharyngeal space extends to the upper mediastinum; the danger space extends to the diaphragm. Both can carry infection into the mediastinum.", "34331114"),
  ("CT may not separate reactive edema from a true abscess; MRI has high accuracy.", "34331114"),
  ("Retropharyngeal edema and larger abscess diameter independently predict the need for intensive care; mediastinal edema predicts a longer stay.", "34331114"),
 ]),
 ("Choosing the test (ESHNR 2025)", [
  ("Uncomplicated dental, tonsillar, sinonasal and middle ear infections need no cross-sectional imaging.", "40702317"),
  ("Contrast-enhanced CT in the venous phase is the emergency test, from skull base to thoracic inlet. Include the upper mediastinum, or the whole chest if descending mediastinitis is suspected.", "40702317"),
  ("MRI is better for orbital, skull base and intracranial complications. An abscess has T2-bright or isointense fluid, no central enhancement and low ADC.", "40702317"),
  ("Necrotizing fasciitis: widespread edema, fluid along fascial planes and gas.", "40702317"),
 ]),
 ("Congenital neck masses", [
  ("Thyroglossal duct cyst: the commonest congenital neck mass; carcinoma within it occurs in <1%.", "30725193"),
  ("Second branchial cleft cyst: about 95% of branchial anomalies; most often deep to the sternocleidomastoid and lateral to the carotid space.", "30627236"),
 ]),
 ("Pseudolesions (ESHNR 2025)", [
  ("Ectopic tissue has the same signal or density as the parent organ wherever it lies. Tracing a possible vascular origin often solves the problem; mention the pseudolesion in the report.", "40111491"),
 ]),
])

chap("hh-nod", "甲狀腺｜結節 Thyroid nodule", "", [
 ("Ultrasound report checklist", [
  ("Record size, site, composition, echogenicity, margin, calcification and flow. Score the most suspicious nodule, not the largest, and always scan the neck nodes.", "26611469"),
  ("Spongiform texture is a strong benign sign (specificity 99.7%). Comet-tail foci mean colloid, but malignant features take precedence when both are present.", "26611469"),
  ("Microcalcification is specific but insensitive for cancer (26–59%). Size and number do not separate benign from malignant.", "26611469"),
 ]),
 ("ACR TI-RADS and incidental nodules", [
  ("Work up incidental nodules only with high-risk imaging features or clinical indicators, using a validated system (ACR TI-RADS or EU-TIRADS) for FNA decisions.", "41258456"),
  ("Focal thyroid uptake on 1–2.5% of PET/CT; pooled malignancy risk 34.6%.", "41258456"),
  T(["Feature", "Points"], [
   ["Composition", "0 cystic or spongiform; 1 mixed; 2 solid"],
   ["Echogenicity", "0 anechoic; 1 hyper- or isoechoic; 2 hypoechoic; 3 very hypoechoic"],
   ["Shape", "0 wider than tall; 3 taller than wide"],
   ["Margin", "0 smooth or ill-defined; 2 lobulated or irregular; 3 extrathyroidal extension"],
   ["Echogenic foci (additive)", "0 none or large comet tail; 1 macrocalcification; 2 peripheral; 3 punctate"]],
   "39239024 28372962", ""),
  T(["Level", "Points", "FNA", "Follow-up"], [
   ["TR1", "0–1", "No", "No"],
   ["TR2", "2", "No", "No"],
   ["TR3", "3", "≥2.5 cm", "≥1.5 cm"],
   ["TR4", "4–6", "≥1.5 cm", "≥1 cm"],
   ["TR5", "≥7", "≥1 cm", "≥0.5 cm"]],
   "39239024 28372962", ""),
 ]),
 ("ACR TI-RADS or EU-TIRADS", [
  T(["FNA threshold", "ACR TI-RADS", "EU-TIRADS"], [
   ["Category 3", "≥2.5 cm", ">20 mm"],
   ["Category 4", "≥1.5 cm", ">15 mm"],
   ["Category 5", "≥1.0 cm", ">10 mm"]],
   "41258456", ""),
  ("ACR TI-RADS avoids more unnecessary FNA; EU-TIRADS is simpler and more sensitivity-driven.", "41258456"),
  ("Incidental nodules are found on 16–25% of cross-sectional neck imaging. Malignancy risk is 1.6–2.8% when found on CT, MRI or ultrasound.", "41258456"),
 ]),
 ("Multiparametric ultrasound (EFSUMB 2025)", [
  ("The guidelines add microvascular flow, elastography, contrast-enhanced ultrasound and AI to B-mode assessment, including indeterminate nodules and cervical nodes.", "41330556 41330557"),
 ]),
 ("Scintigraphy", [
  ("Thyroid scan is the reference test for autonomously functioning nodules; consider it when TSH is low.", "38625504"),
  ("A cold nodule is not necessarily malignant (up to 90% of nodules are nonhyperfunctioning): go on to ultrasound, with or without FNA.", "38625504"),
 ]),
])

chap("hh-ca", "甲狀腺｜甲狀腺癌與消融 Thyroid cancer and ablation", "", [
 ("Reading: staging and follow-up of thyroid cancer", [
  ("CT and MRI do not separate benign from malignant thyroid nodules. Use them for invasion, retrosternal extension and nodes that US cannot reach.", "33660459"),
  T(["Situation", "KSThR 2020"], [
   ["Before surgery", "US of the neck; add contrast CT for invasive disease or hidden nodes"],
   ["Node biopsy before surgery", "Suspicious ≥3–5 mm; indeterminate >5 mm (short axis), if it changes surgery"],
   ["Node biopsy after surgery", "≥8–10 mm short axis"],
   ["First US after surgery", "6–12 months"],
   ["Chest CT", "High-risk patients with Tg >10 ng/mL or rising anti-Tg antibodies"]],
   "33660459", "Imaging steps"),
  ("Metastatic node on CT: strong or heterogeneous enhancement, cystic change or calcification. Up to 61% are <10 mm, so do not rely on size.", "33660459"),
  ("Iodinated contrast is not contraindicated, but it alters iodine uptake for months and may delay radioiodine.", "33660459"),
 ]),
 ("Thyroid cancer TNM: UICC ninth edition", [
  T(["Category", "Definition"], [
   ["T1a / T1b", "≤1 cm / >1 to 2 cm, inside the thyroid"],
   ["T2 / T3a", ">2 to 4 cm / >4 cm, inside the thyroid"],
   ["T3b", "Gross extension into strap muscles"],
   ["T4a", "Subcutaneous tissue, larynx, trachea, esophagus or recurrent laryngeal nerve"],
   ["T4b", "Prevertebral fascia, mediastinal vessels or encased carotid"],
   ["N1a / N1b", "Level VI or upper mediastinum / levels I–V or retropharyngeal"]], "W_t9thy"),
  T(["Papillary or follicular", "Stage"], [
   ["Under 55 years", "I: M0. II: M1"],
   ["55 years or older", "I: T1–2 N0. II: T3 N0 or T1–3 N1. III: T4a. IVA: T4b. IVB: M1"]], "W_t9thy"),
  ("The 2026 AJCC list still keeps the eighth edition for thyroid.", "W_ajcc26"),
 ]),
 ("Reading: active surveillance by ultrasound", [
  ("Ideal tumor: solitary papillary microcarcinoma inside the gland, away from the capsule, without nodal metastasis.", "40140733"),
  ("Always report contact with the capsule, the angle with the trachea, and whether normal tissue separates the tumor from the tracheoesophageal groove. Surgery is advised for tumors >7 mm with an obtuse angle to the trachea or next to the recurrent laryngeal nerve.", "40140733"),
  ("Growth: ≥3 mm in the largest diameter, or ≥2 mm in two dimensions.", "40140733"),
  ("Consider surgery (KSThR 2024): 13 mm in diameter, or 12 mm in two dimensions, or a new feature that makes surveillance unsuitable.", "40140733"),
 ]),
 ("Guidelines and follow-up", [
  ("Differentiated thyroid cancer (ATA 2025) is now published separately from the thyroid nodule guideline.", "40844370"),
  ("Active surveillance of locoregional recurrence: pooled progression was 23% over a mean of 51.6 months. After adjusting for loss to follow-up it could be 35–70%.", "41791888"),
 ]),
 ("Thermal ablation", [
  T(["RFA for low-risk papillary cancer", "T1a", "T1b"], [
   ["Complete disappearance", "89.2%", "58.8%"],
   ["Persistent tumor", "0.02%", "2.2%"]],
   "42849890", "Disease progression and complication rates were similar"),
  ("Compared with ablation, surgery for T1N0M0 papillary cancer had more complications (OR 2.75) but less recurrence (OR 0.64). Tumor progression and nodal metastasis did not differ.", "42644737"),
  ("International consensus documents now cover ablation of T1N0M0 papillary cancer and of benign nodules.", "40261172 41661947"),
 ]),
 ("Thyroid artery embolization (NASIT 2026)", [
  ("Most useful for nodules above 30 mL, goiters above 50 mL and substernal extension. Volume falls by 32–73% at 6 months.", "42600844"),
 ]),
])

chap("hh-pth", "副甲狀腺 Parathyroid", "", [
 ("Parathyroid lesion on 4D-CT, ultrasound and MRI", [
  ("Adenoma on 4D-CT: darker than thyroid before contrast, bright in the arterial phase, washes out in the venous phase; look for a feeding vessel.", "39061231"),
  ("On MRI: oval, homogeneous or marbled T2-bright, with a fat line between it and the thyroid on out-of-phase images.", "39061231"),
  ("Suspect carcinoma when the lesion is >3 cm, irregular, heterogeneous, calcified or invasive. Without nodes or metastases, imaging cannot separate it from adenoma.", "39061231"),
  ("Superior glands usually lie posterolateral to the upper pole at the cricothyroid level.", "39061231"),
 ]),
 ("Parathyroid localization", [
  ("Imaging is for surgical planning, not for diagnosing hyperparathyroidism.", "35283807"),
  ("Adenoma on ultrasound: oval, uniformly hypoechoic, with an echogenic capsule and hypervascularity.", "35283807"),
  ("4D-CT adds enhancement information but gives the thyroid a much higher radiation dose than other examinations.", "35283807"),
 ]),
 ("Tests", [
  ("ACR: ultrasound, CT neck without and with contrast, and nuclear scans are used to localize glands before surgery.", "34794597"),
  ("Parathyroid: sestamibi plus neck US detects 81–95%; sensitivity is better for adenoma than hyperplasia. Fluorocholine PET/CT is a second-line option; about 16% of glands are ectopic.", "33839893"),
 ]),
])
