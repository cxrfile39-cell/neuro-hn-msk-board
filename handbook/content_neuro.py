# 內容來源檔（神經）：每一條 = (文字, "來源代號 來源代號")；純數字為 PMID，W_ 開頭為網頁
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("n-new", "先看這裡 What changed in 2025–2026", "Changes most likely to affect daily practice; details are in each chapter", [
 ("Neuroradiology", [
  T(["Topic", "What is new"], [
   ["Large-core stroke", "AHA/ASA 2026: EVT is class 1 for ASPECTS 3–10 within 0–6 h, and for ASPECTS 3–5 at 6–24 h in selected patients"],
   ["Medium vessel occlusion", "AHA/ASA 2026 finds no benefit for distal or nondominant branches; the later ORIENTAL-MeVO trial was positive when NIHSS was ≥6"],
   ["Beyond 24 hours", "LATE-MT: thrombectomy at 24–72 h improved function when imaging showed salvageable tissue, with more hemorrhage and deaths"],
   ["Spontaneous ICH", "AHA/ASA 2026 replaces the 2022 guideline and adds bundled “Code ICH” care"],
   ["Multiple sclerosis", "McDonald 2024: optic nerve is the fifth site; typical lesions in at least four sites are enough for diagnosis"],
   ["Chronic subdural hematoma", "SNIS 2026: middle meningeal artery embolization as an adjunct to surgery is class I"],
   ["Glioma response", "RANO 2.0: the post-radiotherapy MRI is the baseline, and progression within 12 weeks needs confirmation"],
   ["Head injury", "SNC 2026: less routine CT for patients on DOACs; blood biomarkers and observation are alternatives"],
   ["Anti-amyloid therapy", "ACR 2024 update adds imaging before and during treatment"]],
   "41582814 W_aha 42127389 42929656 43202381 40975102 42055825 40586994 43034829 40409878", ""),
 ]),
])

chap("nb-stroke", "腦｜急性中風 Acute ischemic stroke", "Imaging selection and reading; procedures are in the thrombectomy chapter", [
 ("Read the MRI: infarct or mimic", [
  ("Territorial infarct: high DWI with low ADC, downstream of a clot that is dark on T2*-GRE, with an occluded artery on TOF-MRA.", "29934921"),
  ("In the first hours, look for haematoma first, then confirm the infarct, then exclude a mimic. Parenchymal enhancement that early should suggest a mimic.", "29934921"),
  T(["Mimic", "Clue on MRI"], [
   ["Hyperacute hemorrhage", "High DWI like an infarct, but a dark rim on T2*-GRE or SWI"],
   ["Venous thrombosis", "Dark, enlarged vein on T2*-GRE; lesion outside an arterial territory; ADC varies; empty delta sign after contrast"],
   ["Hypoglycemia", "Bilateral symmetric white and gray matter change without arterial occlusion; thalamus usually spared; MRI may be normal"],
   ["PRES", "Symmetric posterior cortical and subcortical FLAIR change"],
   ["Herpes encephalitis", "Restricted diffusion with the basal ganglia typically spared, unlike MCA infarct"],
   ["Tumor", "Round or ovoid enhancing lesion with vasogenic edema"],
   ["Susac syndrome", "3–7 mm lesions, central callosal lesions and a “string of pearls” in the internal capsule"],
   ["Migraine aura", "Normal DWI; hypoperfusion on PWI in up to 70%"]],
   "29934921", ""),
 ]),
 ("ASPECTS, trials and AHA/ASA 2026 criteria", [
  ("ASPECTS: 10 points for 10 MCA regions — caudate, lentiform nucleus, internal capsule, insula and cortical M1–M6.", "28127292"),
  ("Score at two levels, ganglionic and supraganglionic, reviewing all sections.", "28127292"),
  ("In the original study, non-contrast CT ASPECTS ≤7 predicted functional dependence after thrombolysis.", "28127292"),
  ("DAWN: 6–24 h from last known well, clinical deficit–infarct mismatch; 90-day functional independence 49% vs 13%.", "29129157"),
  ("DEFUSE 3: 6–16 h; ischemic core <70 mL and ratio of ischemic tissue to core ≥1.8.", "29364767"),
  T(["EVT criteria (AHA/ASA 2026)", "Window", "COR"], [
   ["ICA/M1, NIHSS ≥6, mRS 0–1, ASPECTS 3–10", "0–6 h", "1"],
   ["ICA/M1, age <80, NIHSS ≥6, mRS 0–1, ASPECTS 3–5, no significant mass effect", "6–24 h", "1 (selected patients)"],
   ["ICA/M1, age <80, ASPECTS 0–2, no significant mass effect", "0–6 h", "2a"],
   ["Basilar artery, mRS 0–1, NIHSS ≥10, PC-ASPECTS ≥6", "Within 24 h", "1"],
   ["Dominant proximal M2, NIHSS ≥6, ASPECTS ≥6", "0–6 h", "2a"],
   ["Nondominant or codominant M2, distal MCA, ACA, PCA", "—", "3: No Benefit"]],
   "41582814 W_aha", "Replaces the 2018 guideline and 2019 update"),
  ("Imaging workflow (AHA/ASA 2026): brain imaging within about 25 min. If LVO is suspected, do not delay CTA or CTP for creatinine. Do not delay thrombolysis for CTA or perfusion.", "41582814 W_aha | 41582814 W_aha | 41582814 W_aha"),
  ("Extended-window thrombolysis: DWI-FLAIR mismatch for wake-up or unknown onset; automated CTP or DWI-PWI selection at 4.5–24 h (both 2a).", "41582814 W_aha"),
 ]),
 ("Hospital workflow and protocols", [
  ("Acute stroke imaging at small or satellite hospitals (BAC 2026): rapid CT plus CTA is essential; most experts regard perfusion imaging as optional, but recommended where available.", "43161039"),
  ("Head CT is used for rapid assessment of acute hemorrhage, bone and calcification. Secondary indications include cases in which MRI is unavailable or contraindicated (ACR–ASNR–SPR 2026).", "41748436"),
 ]),
 ("Reading large infarcts", [
  ("Net water uptake, the relative hypoattenuation of the infarct on admission CT, modified the effect of EVT in the TENSION trial (ASPECTS 3–5). Higher uptake independently predicted worse disability.", "41186468"),
  ("In large-core stroke treated within 6 h, EVT was associated with better outcome when mismatch was present (48.9% vs 28.4%) but not when it was absent (23.8% vs 27.3%). Interaction tests were not significant, so this is hypothesis-generating.", "41439308"),
 ]),
 ("Late-window thrombolysis: trials", [
  T(["Trial", "Population", "Result (tenecteplase vs control)"], [
   ["OPTION", "Non-large-vessel occlusion, 4.5–24 h, salvageable tissue", "mRS 0–1 43.6% vs 34.2%; symptomatic ICH 2.8% vs 0%"],
   ["TRACE-5", "Basilar occlusion within 24 h", "mRS 0–1 or back to baseline 38% vs 29%; symptomatic ICH 2% vs 3%"],
   ["TNK-PLUS", "Proximal MCA occlusion, 4.5–24 h, before EVT", "mRS 0–2 44.2% vs 43.2%; no benefit"],
   ["ATTENTION LATE", "Basilar occlusion, 4.5–24 h, before EVT", "mRS 0–2 30% vs 30%; no benefit"]],
   "41642827 41655588 42099212 42776543", "About half of the TRACE-5 patients also had thrombectomy; the last two trials tested tenecteplase in patients going straight to EVT"),
 ]),
])

chap("nb-hem", "腦｜出血與血管病灶 Hemorrhage and vessel disease", "", [
 ("Reading amyloid angiopathy", [
  ("Suspect it when lobar hemorrhage occurs without hypertension, or sulcal subarachnoid blood without trauma. Repeat bleeds are usually lobar, often in the same lobe.", "24519790"),
  T(["Finding", "What to look for"], [
   ["Microbleeds", "Cortical–subcortical dark foci on T2*-GRE or SWI; conventional GRE undercounts them in 25% of patients"],
   ["Superficial siderosis", "Gyriform dark lines along the sulci on GRE"],
   ["Convexity subarachnoid hemorrhage", "Thin sulcal hyperdensity on CT, bright on FLAIR, often near the precentral gyrus"],
   ["Related inflammation", "White matter vasogenic edema: low DWI with high ADC, plus microbleeds; reversible, unlike leukoaraiosis"],
   ["Silent infarcts", "Small round or ovoid bright DWI foci"]],
   "24519790", ""),
  ("Superficial siderosis and convexity hemorrhage can warn of a later intracranial bleed.", "24519790"),
 ]),
 ("Calcified lesions on CT", [
  T(["Pattern", "Think of"], [
   ["Popcorn", "Cavernous malformation (calcified in about 40–60%)"],
   ["Along serpentine vessels or in the nidus", "Arteriovenous malformation (25–30%)"],
   ["Round, dense, suprasellar or parasellar", "Calcified aneurysm"],
   ["Dense clumps in an intra-axial mass", "Oligodendroglioma (up to 90%)"],
   ["Extra-axial with cortical buckling", "Meningioma (up to 60%)"],
   ["Symmetric basal ganglia and cerebellum", "Endocrine or metabolic cause, Fahr syndrome"]],
   "24022617", ""),
 ]),
 ("Reading hemorrhage, microbleeds and venous thrombosis", [
  T(["Stage", "Hemoglobin", "T1", "T2"], [
   ["Hyperacute <24 h", "Oxyhemoglobin", "iso", "high"],
   ["Acute 1–3 days", "Deoxyhemoglobin", "iso", "low"],
   ["Early subacute 3–7 days", "Intracellular methemoglobin", "high", "low"],
   ["Late subacute 7–28 days", "Extracellular methemoglobin", "high", "high"],
   ["Chronic >1 month", "Ferritin, hemosiderin", "low", "low"]],
   "35766940 38784090 W_uw_ich", ""),
  ("CTA spot sign (1–2 mm focus of enhancement within the hematoma) is among the most reliable predictors of expansion.", "33902874"),
  ("Non-contrast CT expansion signs: blend, black hole, swirl, island, satellite, hypodensity, fluid level.", "33902874"),
  ("ABC/2 estimates volume quickly but is inaccurate for irregular hematomas.", "33902874"),
  ("Microbleeds: hypertensive — basal ganglia, pons, cerebellum; cerebral amyloid angiopathy — lobar, corticomedullary junction.", "33902874"),
  ("Boston 2.0 adds nonhemorrhagic white matter markers: >20 perivascular spaces in one centrum semiovale, or >10 bilateral subcortical multispot WMH.", "35841910"),
  ("Modified Fisher scale uses cisternal and intraventricular blood to predict symptomatic vasospasm.", "16823296"),
  ("Cerebral venous thrombosis: dense cord sign on NCCT (best in week 1; sensitivity 64%, specificity 97%); the empty delta sign must persist on several consecutive sections.", "36013394"),
  ("The left transverse sinus is often hypoplastic — poor filling alone is not thrombosis.", "36013394"),
  ("Spinal cord ischemia is rare with poor prognosis and harder to diagnose than brain ischemia, especially in children.", "25324492"),
 ]),
 ("Susceptibility-weighted imaging (ESMRMB 2026)", [
  ("Acquire SWI as a high-resolution 3D GRE sequence. Read it together with the magnitude, filtered phase and minIP images.", "42965692"),
  ("Add it when hemorrhagic or microvascular findings may change management: amyloid angiopathy, anti-amyloid monitoring, traumatic brain injury, neuro-oncology and multiple sclerosis.", "42965692"),
  ("Allow for blooming and for vendor-specific phase conventions.", "42965692"),
 ]),
 ("Intracranial atherosclerosis", [
  ("Asian recommendations (WSO/APSO 2026) define intracranial atherosclerotic stenosis as luminal narrowing of ≥50%.", "42758665"),
 ]),
 ("Carotid ultrasound", [
  T(["ICA stenosis (SRU)", "PSV", "Plaque"], [
   ["Normal", "<125 cm/s", "None"],
   ["<50%", "<125 cm/s", "Present"],
   ["50–69%", "125–230 cm/s", "Present"],
   ["≥70% to near occlusion", ">230 cm/s", "Present, lumen narrowed"],
   ["Near occlusion", "Velocity unreliable", "Markedly narrowed lumen"],
   ["Total occlusion", "No flow", "No patent lumen"]],
   "14500855", ""),
  ("If PSV may be unreliable, use the ICA/CCA PSV ratio and end-diastolic velocity.", "14500855"),
  ("NASCET compares with the distal normal ICA; ECST with the original carotid bulb.", "39202195"),
 ]),
 ("Guidelines", [
  ("Spontaneous ICH (AHA/ASA 2026): time-sensitive “Code ICH” bundles coordinate neuroimaging, anticoagulation reversal, neurosurgical consultation and blood pressure control. The guideline also covers eligibility for minimally invasive evacuation of lobar ICH.", "43202381"),
  ("Cerebral amyloid angiopathy causes lobar ICH, transient focal neurological episodes and convexity subarachnoid hemorrhage. It also affects decisions on antithrombotic drugs and anti-amyloid immunotherapy (International CAA Association/WSO 2025).", "40721902"),
  ("Cerebral venous thrombosis accounts for 0.5–3% of all strokes. Diagnosis rests on MRI with MR venography or CT with CT venography; death or dependence occurs in 10–15% despite intensive treatment (AHA 2024).", "38284265"),
  ("Cavernous malformations: the 2025 update has 53 recommendations, but only 3 rest on level A evidence.", "40396744"),
  ("Moyamoya (Chinese consensus 2024): diagnosis uses high-resolution imaging and a revised Suzuki staging supplemented by collateral grading.", "41344724"),
 ]),
])

chap("nb-tumor", "腦｜腦腫瘤與治療後 Brain tumors and post-treatment imaging", "", [
 ("Multiparametric MRI of a brain mass", [
  T(["Entity", "ADC", "Perfusion (rCBV)", "Other clue"], [
   ["High-grade glioma", "<1000", "Ratio >2", "Cho/Cr >1.8"],
   ["Low-grade glioma", ">1000", "Ratio <2", "Cho/Cr <1.8; no lipid or lactate"],
   ["Lymphoma", "Very low", "Low", "Homogeneous avid enhancement, no necrosis, high lipid and choline"],
   ["Pyogenic abscess", "<700", "Low", "The restricted part is the pus; MRS helps if in doubt"],
   ["Tuberculoma", "—", "May be raised", "T2 dark with rim enhancement; high lipid"]],
   "32681296", "ADC in 10⁻⁶ mm²/s; cut-offs vary between studies and scanners"),
  ("Low-grade glioma transforming to high grade: a focus of low ADC, high rCBV or high choline. The same focus is the best biopsy target when nothing enhances.", "32681296"),
  T(["After treatment", "ADC", "rCBV ratio", "Cho/Cr"], [
   ["Pseudoprogression or radiation effect", "High, >1000", "Low, about <2", "<1.8"],
   ["True progression or recurrence", "Low, <1000", "High, about >2", ">1.8"]],
   "32681296", "Read the parameters together, never one alone"),
 ]),
 ("Metastases on immunotherapy", [
  ("An enlarging lesion with low ADC, high rCBV and raised choline strongly suggests progression.", "41258375"),
  ("RANO-BM: measurable lesion ≥10 mm; response is a ≥30% fall in summed diameters; progression is a ≥20% rise with at least 5 mm in one lesion.", "41258375"),
  ("Radionecrosis is uncommon in the first 6 months after radiosurgery but can appear years later.", "41258375"),
  ("Also check for drug effects: enlarged enhancing pituitary (hypophysitis), encephalitis, meningeal enhancement and PRES.", "41258375"),
 ]),
 ("Glioma, WHO classification and pituitary", [
  ("T2-FLAIR mismatch sign: marker of non-enhancing lower-grade glioma that is IDH-mutant, 1p/19q non-codeleted (astrocytoma).", "29590424"),
  ("WHO classification, 5th edition (2021): greater role for molecular diagnostics.", "34185076"),
  ("Pituitary: dynamic MRI finds microadenomas and shows the normal gland displaced by a macroadenoma.", "36826759"),
  ("Macroadenoma growing up through the diaphragma sellae looks like a snowman; report chiasm compression, cavernous sinus invasion and position of the normal gland.", "36826759"),
 ]),
 ("Meningioma", [
  ("CT: sharply circumscribed, homogeneous, iso- to hyperdense dural-based mass, often with calcification and hyperostosis.", "38844366"),
  ("A dural tail reflects reactive fibrovascular tissue and does not necessarily mean dural invasion.", "38844366"),
  ("Features suggesting higher grade: irregular shape, non-skull-base location, heterogeneous enhancement, disrupted tumor–brain interface, necrosis, large volume and lower ADC.", "38844366"),
  ("TERT promoter mutation or homozygous CDKN2A/B deletion defines CNS WHO grade 3.", "38844366"),
  ("DOTATATE PET helps separate meningioma from mimics, detect recurrence and plan radiation therapy.", "38844366"),
 ]),
 ("Brain metastases", [
  ("Most common intracranial tumors; lung cancer, breast cancer and melanoma are the most frequent primaries.", "31214496"),
  ("After radiotherapy, a changing lesion may be progression or radiation necrosis. Serial structural MRI is the usual basis for judgment.", "31214496"),
  ("3D T1 turbo spin-echo after contrast is more sensitive than gradient echo, mainly for small metastases. For lesions ≥5 mm the two are similar (98.2% vs 94.4%); false positives from vessels are slightly more frequent with TSE.", "41819794"),
 ]),
 ("Treated glioma: pseudoprogression and recurrence", [
  ("Glioblastoma: irregular ring enhancement around central necrosis. Abscess, demyelination and lymphoma in immunocompromised patients can look similar.", "29696946"),
  ("Pseudoprogression: new or enlarging enhancement near a recently treated tumor. Almost 60% of cases occur within 3 months of completing treatment.", "30411280 30627060 | 30627060"),
  ("Focally raised rCBV on perfusion MRI favors tumor recurrence.", "30411280"),
 ]),
 ("RANO 2.0", [
  ("The baseline is the MRI obtained about 4 weeks (21–35 days) after radiotherapy, not the postoperative scan.", "40586994"),
  ("Measurable disease: clearly demarcated, short axis ≥10 mm, on at least two slices.", "40586994"),
  T(["Category", "2D change in target lesions", "3D change"], [
   ["Partial response", "More than 50% decrease", "—"],
   ["Minor response", "25–50% decrease", "—"],
   ["Progression", "More than 25% increase", "More than 40% increase"]],
   "40586994", "Bidirectional products; new measurable lesions or clinical decline also count toward progression"),
  ("Progression within 12 weeks after radiotherapy must be confirmed on a repeat scan. After 12 weeks confirmation is optional.", "40586994"),
  ("T2/FLAIR change is no longer used to judge enhancing high-grade tumors.", "40586994"),
 ]),
 ("PET RANO 1.0", [
  ("In IDH-wildtype glioblastoma, amino acid PET found measurable disease more often than MRI by RANO 2.0: 91.1% vs 50.9% at diagnosis and 95.7% vs 65.2% at the later time point.", "42599218"),
 ]),
 ("Radiation necrosis (EANO 2026)", [
  ("It occurs in 4–30% of patients, typically 6–24 months after radiotherapy.", "42423280"),
  ("Perfusion MRI and amino acid PET are the most suitable tests to separate it from recurrence. Histopathology is still the gold standard.", "42423280"),
  ("Bevacizumab is recommended for steroid-refractory symptoms.", "42423280"),
 ]),
 ("Pituitary incidentaloma (Pituitary Society 2025)", [
  ("The consensus sets out when dedicated pituitary imaging, hormone tests and visual assessment are needed for macroadenoma, microadenoma, cystic lesions and empty sella.", "40555795"),
 ]),
 ("Extent of resection in IDH-mutant grade 2 glioma (RANO)", [
  T(["Class", "Residual T2-FLAIR volume", "10-year survival"], [
   ["1 Supramaximal", "Resection beyond the T2-FLAIR border", "98%"],
   ["2 Maximal", "0–5 cm³", "82%"],
   ["3 Submaximal", "5–25 cm³", "75%"],
   ["4 Minimal", "More than 25 cm³", "48%"]],
   "41308678", "Patients without other first-line treatment"),
  ("Follow-up of IDH-mutant glioma should be spaced by risk of progression and should track growth rate. There is no evidence that IDH inhibitors call for closer follow-up than watch-and-wait.", "42750913"),
 ]),
])

chap("nb-dem", "腦｜失智與退化 Dementia and neurodegeneration", "", [
 ("Reading: structured dementia report", [
  ("Rate atrophy and white matter disease with validated visual scales, then judge whether the result is abnormal for age. The same scales can be used on CT.", "28004274"),
  T(["Look at", "Scale", "How to read it"], [
   ["Medial temporal lobe", "MTA 0–4", "MTA 2 is abnormal below 70 years; MTA 3 is abnormal below 80 years"],
   ["White matter", "Fazekas 0–3, axial T2 or FLAIR", "Pons and cerebellum are not scored, but mention lesions there. Thin caps and bands around the ventricles are normal"],
   ["Parietal lobe and precuneus", "Koedam", "Useful in early Alzheimer disease with little medial temporal atrophy"],
   ["Third ventricle", "Width", ">10 mm is abnormal at any age"]],
   "28004274", "Visual scales"),
  T(["Finding", "Suggests"], [
   ["Midbrain atrophy", "Progressive supranuclear palsy"],
   ["Asymmetric frontoparietal and basal ganglia atrophy", "Corticobasal degeneration"],
   ["Ventricles large out of proportion to brain atrophy", "Normal pressure hydrocephalus"],
   ["Cortical and basal ganglia hyperintensity on DWI", "Creutzfeldt-Jakob disease"]],
   "27833399", "Pattern to diagnosis"),
  ("Lacune: 3–15 mm, CSF-like center with a FLAIR-bright rim. An enlarged perivascular space is usually <3 mm and sits in the lower basal ganglia.", "27833399"),
  ("Microbleeds: deep location suggests hypertensive arteriopathy, lobar location suggests cerebral amyloid angiopathy. Cortical superficial siderosis also points to amyloid angiopathy.", "28004274"),
  ("Microbleed mimics: calcification, cavernous malformation, vessels in cross-section, hemorrhagic metastasis and diffuse axonal injury.", "27833399"),
  ("Medial temporal atrophy is not specific: it also occurs in Lewy body and frontotemporal dementia. Vascular dementia is unlikely without ischemic change, strategic infarct or microbleeds.", "28004274"),
 ]),
 ("MRI signs", [
  ("McDonald 2024: optic nerve becomes the fifth location; central vein sign and paramagnetic rim lesions can support diagnosis.", "40975101"),
  ("Dementia MRI: first exclude focal lesions and hydrocephalus, then medial temporal atrophy, then white matter disease and microbleeds, then atrophy pattern.", "27833399"),
  ("Medial temporal atrophy: Scheltens visual score 0–4, from CSF space width and hippocampal height.", "27833399"),
  ("Progressive supranuclear palsy: midbrain atrophy — hummingbird sign (sagittal), Mickey Mouse sign (axial).", "36645560"),
  ("MSA-C: “hot cross bun” sign in up to 80%, but also seen in spinocerebellar ataxia.", "36645560"),
  ("Dementia with Lewy bodies: loss of the swallow tail sign (nigrosome-1) on SWI.", "36645560"),
 ]),
 ("ARIA monitoring", [
  ("ARIA monitoring (ASNR 2025), 3 key sequences: T2* GRE for ARIA-H, 2D or 3D T2 FLAIR for ARIA-E, DWI to differentiate ARIA-E from acute ischemia. Keep the protocol standardized across follow-up.", "39179297"),
  T(["Finding", "What to separate it from"], [
   ["ARIA-E, parenchymal", "Acute infarct, PRES, PML, encephalitis, tumor edema, traumatic injury, seizure-related change"],
   ["ARIA-E, sulcal", "Subarachnoid hemorrhage, meningitis, ivy sign of arterial occlusion"],
   ["ARIA-H, microbleed", "Vessel flow voids, calcification, cavernous malformation, axonal injury"],
   ["ARIA-H, superficial siderosis", "Subarachnoid hemorrhage, trauma, previous subdural hematoma"]],
   "40189284", "Japanese MRI guideline 2025"),
  ("T2 FLAIR and T2* GRE (or SWI) are essential at every visit. MR angiography and coronal T2 are recommended at baseline.", "40189284"),
  ("Recent gadolinium, oxygen, motion and metal can cause false FLAIR signal in the sulci.", "40189284"),
 ]),
 ("Amyloid PET", [
  ("Negative: uptake stays in white matter, so gray–white contrast is preserved. Positive: cortical uptake equals or exceeds white matter and the contrast is lost.", "35649652"),
  ("Use for objectively confirmed cognitive impairment with uncertain cause. Do not use to grade dementia severity or to test unimpaired people.", "35649652"),
  ("Amyloid is common in older unimpaired adults, so positive predictive value falls with age.", "35649652"),
 ]),
 ("FDG PET patterns", [
  T(["Disease", "Hypometabolism"], [
   ["Alzheimer disease", "Posterior cingulate, precuneus, parietal and posterior temporal"],
   ["Dementia with Lewy bodies", "Occipital, with relative sparing of the posterior cingulate (cingulate island sign)"],
   ["Behavioral variant frontotemporal dementia", "Frontal, with preserved posterior cingulate and parietal lobe"]],
   "40903623", "Typical FDG PET patterns"),
 ]),
 ("Choosing the test", [
  ("ACR 2024: the dementia criteria now include mild cognitive impairment, rapidly progressive dementia, and imaging before and after anti-amyloid therapy.", "40409878"),
  ("Dementia with Lewy bodies: an international Delphi guideline states when dopaminergic imaging and cardiac MIBG are useful, and how comorbidities and drugs affect them.", "41797866"),
 ]),
])

chap("nb-ms", "腦｜脫髓鞘與白質 Demyelination and white matter", "", [
 ("Reading: central vein and paramagnetic rim", [
  T(["Sign", "Appearance", "Meaning"], [
   ["Central vein sign", "Dark vein inside a white matter lesion on T2*; easiest on FLAIR* (FLAIR combined with T2*) at 3 T", "Perivenular demyelination; helps when the presentation is atypical for MS"],
   ["Paramagnetic rim lesion", "Dark rim on phase images around an isointense or slightly dark core", "Chronic active (smoldering) lesion with iron-laden inflammatory cells at the edge"]],
   "36170753", "Susceptibility signs"),
  ("Shortcut for the central vein sign: look for three positive lesions on FLAIR*. This simplified method had excellent specificity.", "36170753"),
  ("At least one rim lesion is found in about 50% of relapsing-remitting and about 60% of progressive patients. Combining rim lesions with the central vein sign gave specificity above 90% in early disease.", "36170753"),
  ("A rim that persists about 3 months after lesion onset predicts poor remyelination.", "36170753"),
  ("Cortical lesions are seen best at 7 T and very rarely enhance.", "36170753"),
 ]),
 ("MS, NMOSD and MOGAD at a glance", [
  T(["Disease", "MRI clues"], [
   ["MS", "Dawson’s fingers; subcortical white matter and U-fiber lesions; unilateral optic nerve; peripheral or posterior cord"],
   ["AQP4-IgG NMOSD", "Optic chiasm and tract, area postrema, hypothalamus; longitudinally extensive cord lesion (≥3 segments); bright spotty cord lesions"],
   ["MOGAD", "Bilateral optic neuritis with perineural enhancement; conus involvement, H-sign; “fluffy” poorly defined lesions that may resolve"]],
   "40773034 35785363 34080180", ""),
 ]),
 ("MRI in the 2024 McDonald criteria (MAGNIMS–CMSC–NAIMS)", [
  ("Five sites: periventricular, juxtacortical or cortical, infratentorial, spinal cord and optic nerve. Typical lesions in at least four sites confirm MS without further evidence.", "40975102"),
  ("Diagnostic imaging should always cover the brain and spinal cord. Include a susceptibility sequence for the central vein sign and paramagnetic rim lesions.", "40975102"),
  ("Use fat-saturated sequences for a symptomatic optic nerve.", "40975102"),
  ("Radiologically isolated presentations are now part of the criteria.", "40975102"),
 ]),
 ("Protocol", [
  ("French OFSEP core brain protocol: isotropic 1 mm³ fat-suppressed 3D FLAIR, DWI with ADC, and a 3D susceptibility sequence. Add post-contrast 3D T1 spin echo at diagnosis.", "42250869"),
  ("Follow-up: repeat the same 3D FLAIR and keep gadolinium for targeted indications.", "42250869"),
 ]),
 ("NMOSD and MOGAD", [
  ("Cord lesions are short and peripheral in MS and longitudinally extensive in NMOSD (ACR 2026).", "41762178"),
  ("NMOSD (Latin American consensus 2026): brain and cord MRI at diagnosis, plus orbital MRI when optic neuritis is suspected. Contrast is not needed routinely in stable patients.", "42956555"),
  ("MOGAD needs compatible clinical and MRI features plus MOG antibodies on a cell-based assay. Relapses occur in 40–80%.", "41167090"),
  ("MAGNIMS 2026 gives core and optional sequences for both diseases, with timing for attacks, pseudo-relapses and recovery.", "42806097"),
 ]),
 ("Leukodystrophies", [
  ("X-linked adrenoleukodystrophy: confluent T2 hyperintensity in the parieto-occipital white matter and corpus callosum.", "38390857"),
  ("Alexander disease: extensive frontal white matter abnormality with a periventricular rim, basal ganglia, thalamic and brainstem changes.", "38390857"),
  ("Metachromatic leukodystrophy (arylsulfatase A deficiency) can show a tigroid or leopard-skin pattern.", "38390857"),
  ("Canavan disease: T2 hyperintensity involves the subcortical U-fibers.", "38390857"),
 ]),
])

chap("nb-epi", "腦｜癲癇與皮質發育 Epilepsy and cortical malformation", "", [
 ("Reading: search pattern for the epileptogenic lesion", [
  ("T2* or SWI shows calcification and hemosiderin and raises sensitivity for small lesions such as cavernous malformations.", "33809843 30862078"),
  T(["Lesion", "Key MRI signs"], [
   ["Hippocampal sclerosis", "Small hippocampus, bright on T2/FLAIR"],
   ["Focal cortical dysplasia type II", "Thick cortex, blurred gray–white interface, subcortical T2/FLAIR signal, sometimes a transmantle sign"],
   ["Focal cortical dysplasia type I", "Subtle and often hard to detect"],
   ["Schizencephaly", "Cleft lined by gray matter; a porencephalic cleft is not"],
   ["Cavernous malformation", "Salt-and-pepper center, hemosiderin ring, blooming on SWI"],
   ["Perinatal or old injury", "Volume loss with gliosis"]],
   "30862078", "Lesion table"),
  T(["Lesion", "Key MRI signs"], [
   ["DNET", "Well defined, dark T1, bright T2; internal septation and a FLAIR ring sign"],
   ["Hypothalamic hamartoma", "Low T1, high T2, no enhancement"],
   ["Rasmussen encephalitis", "One hemisphere: early swelling and T2/FLAIR signal, later atrophy"]],
   "33809843", "Tumor and inflammatory causes"),
  ("Pitfall: hippocampal sclerosis can come with a blurred, T2-bright anterior temporal lobe. This was seen in 32–66% of adults and can be miscalled dysplasia.", "30862078"),
  ("Pitfall: before about 6 months of age, dysplasia can look dark on T2 at the gray–white junction, and the transmantle sign is usually absent.", "30862078"),
  ("Use 3D FLAIR with thin slices, but add a 2D FLAIR optimized for contrast when a small dysplasia is suspected.", "30862078"),
  ("MRI-negative temporal lobe epilepsy: compare the amygdalae. An enlarged amygdala may be a clue.", "33809843"),
 ]),
 ("Epilepsy MRI", [
  ("Use coronal sequences perpendicular to the long axis of the hippocampus to show mesial temporal sclerosis.", "26375569"),
  ("Hippocampal sclerosis: T2 hyperintensity and hippocampal atrophy; the fornix and mammillary body may also be atrophic.", "26375569"),
  ("Focal cortical dysplasia: cortical thickening, blurred gray–white junction and T2/FLAIR hyperintensity. A wedge-shaped tail toward the ventricle is the transmantle sign.", "26375569"),
  ("3 T MRI is preferable in refractory epilepsy with a negative or equivocal 1.5 T scan.", "26375569"),
 ]),
 ("When to image", [
  ("ESNR: perform MRI in adults and children with recent epilepsy of unknown cause, or with a first seizure and negative CT.", "39699677"),
  ("Before surgery, an MRI abnormality counts as epileptogenic only if it matches the electrical pattern, semiology or other imaging.", "39699677"),
  ("Infants aged 1–24 months with new epilepsy (ILAE 2026): MRI was abnormal in 438 of 753 (58.2%).", "41894169"),
 ]),
 ("Malformations of cortical development", [
  ("Lissencephaly: thickened cortex with gyration ranging from absent to reduced.", "32779696"),
  ("Polymicrogyria: multiple small gyri, or a thick bumpy or paradoxically smooth surface. In unmyelinated brain it looks thin and bumpy (2–3 mm); after myelination it looks thicker (5–8 mm).", "32779696"),
  ("Schizencephaly: a transhemispheric cleft bordered by polymicrogyric cortex, with open or closed lips.", "32779696"),
  ("Heterotopia: nodules isointense to gray matter on T1 and T2 along the ventricle, or a subcortical band beneath the cortex.", "32779696"),
  ("Hemimegalencephaly: overgrowth of one entire or almost entire hemisphere.", "32779696"),
 ]),
 ("Tuberous sclerosis: brain", [
  ("Cortical tubers, radial migration lines, subependymal nodules and subependymal giant cell astrocytoma (SEGA).", "43189763"),
  ("SEGA versus nodule: >1 cm, growing, vividly enhancing, near the foramen of Monro.", "43189763"),
  ("Brain MRI at diagnosis, then every 1–3 years until age 25 to look for SEGA.", "43189763"),
 ]),
])

chap("nb-ped", "腦｜兒童與先天 Pediatric and congenital brain", "", [
 ("Reading: pediatric brain tumors", [
  T(["Tumor", "Typical site and look", "Diffusion"], [
   ["Medulloblastoma", "Fourth ventricle midline, sometimes eccentric; rounded; small cysts in 40–50%", "Restricted; ADC usually <1 × 10⁻³ mm²/s"],
   ["Pilocytic astrocytoma", "Cerebellar hemisphere; cyst with an enhancing mural nodule", "Not restricted; ADC about 1.7–1.8 × 10⁻³ mm²/s"],
   ["Ependymoma", "Fourth ventricle; pliable, extends through the foramina of Luschka or Magendie and encases nerves and vessels", "Between the two; mean ADC about 1.1 × 10⁻³ mm²/s"],
   ["Diffuse pontine glioma", "Expansile, poorly marginated, T2-bright pons with little or no enhancement", "No marked restriction"],
   ["Germ cell tumor or pineoblastoma", "Pineal region; heterogeneous signal and enhancement", "Both can restrict; ADC separates them poorly"]],
   "35454009", "Posterior fossa and pineal tumors"),
  ("Image the spine with contrast. High-resolution 3D T2 (CISS or FIESTA-C) helps find small or non-enhancing deposits.", "35454009"),
  ("Postoperative MRI: within 72 h, ideally within 24 h. Later, reactive enhancement can look like residual tumor.", "35454009"),
  ("Restricted diffusion at the margin soon after surgery may be postoperative change. Match it with later enhancement before calling tumor.", "35454009"),
 ]),
 ("Reading: neonatal hypoxia and abusive head trauma", [
  ("Term infant with hypoxic-ischemic injury: check the basal ganglia, thalami, perirolandic cortex and watershed zones on T1, T2 and DWI/ADC.", "35328199"),
  ("Look for normal bright signal in the posterior limb of the internal capsule. Its absence predicts severe motor outcome, but it can take up to 4 days to show on T1 and T2.", "35328199"),
  ("Diffusion and spectroscopy changes can normalize from day 4–5, so MRI in the second week can miss them.", "35328199"),
  ("Not every encephalopathic newborn has hypoxic injury: consider infection, metabolic disease, trauma and congenital disorders.", "35328199"),
  ("Suspected abusive head trauma: use T1, T2 in two planes, SWI or GRE, and DWI/ADC. Include the entire spine: spinal injury was found in 63% when the thoracolumbar spine was scanned and 24% with cervical imaging alone.", "33535601"),
  ("Look for clot on bridging veins at the vertex, and for hypoxic-ischemic injury on DWI, often in a watershed pattern.", "33535601"),
 ]),
 ("Hypoxic-ischemic encephalopathy MRI", [
  ("Basal ganglia–thalamus pattern: acute profound hypoxia (abruption, cord prolapse, uterine rupture); predicts severe motor disability.", "35328199"),
  ("Watershed/white matter pattern: partial, prolonged hypoxia.", "35328199"),
  ("DWI is most abnormal at days 3–5. It underestimates on day 1 and during pseudonormalization (days 6–8 without cooling, 11–12 with hypothermia).", "35328199"),
 ]),
 ("Neonatal brain and birth injury", [
  T(["Neonatal IVH", "Extent"], [
   ["Grade 1", "Confined to the germinal matrix (caudothalamic groove)"],
   ["Grade 2", "Opens into the ventricle"],
   ["Grade 3", "With ventricular dilation"],
   ["Venous infarct (PHI)", "Periventricular, fan-shaped, usually unilateral parenchymal venous infarct; formerly grade 4"]],
   "34012859", ""),
  ("About 90% of germinal matrix–intraventricular hemorrhages are identifiable by 72 h of life. Follow the ventricular index and anterior horn width.", "32218535"),
  ("Scalp swelling after birth: caput succedaneum, subgaleal hemorrhage or cephalohematoma. Subgaleal bleeding can cause major blood loss.", "29356945"),
 ]),
 ("Chiari malformations", [
  T(["Type", "Imaging features"], [
   ["0", "Syringohydromyelia without tonsillar herniation"],
   ["I", "Tonsils ≥5 mm below the foramen magnum, peg-like; syrinx in about 50–75%"],
   ["1.5", "Type I plus obex below the foramen magnum and a medullary kink"],
   ["II", "Tonsils, cerebellum, brainstem and fourth ventricle descend; tectal beaking, towering cerebellum, hydrocephalus; myelomeningocele in >90%"],
   ["III", "Type II features plus low occipital or high cervical encephalocele"]],
   "32943418 35465876", "Chiari malformations on MRI"),
  ("Tonsillar descent <5 mm without other findings is called low-lying tonsils.", "32943418"),
  ("Tonsillar crowding impedes CSF flow at the foramen magnum; phase-contrast MRI can study this.", "35465876"),
 ]),
 ("Cystic posterior fossa malformations", [
  T(["Fetal MRI group", "Vermis", "Brainstem–vermis angle"], [
   ["Normal range", "Normal area", "<25°"],
   ["Intermediate", "Reduced area and/or wider angle", "25–45°"],
   ["Dandy-Walker malformation", "Reduced area", ">45°"]],
   "31595598", "Grouping by vermis size and angle"),
  ("Dandy-Walker malformation, vermian hypoplasia and Blake pouch remnant form a continuum. The tegmentovermian angle is largest in Dandy-Walker malformation (mean 109.5°, versus 52.13° and 32.1°).", "34266871"),
  ("Other cystic posterior fossa conditions to separate: mega cisterna magna and arachnoid cyst.", "31595598"),
 ]),
 ("Posterior fossa tumors", [
  ("Medulloblastoma has a lower ADC ratio than ependymoma, pilocytic astrocytoma and diffuse intrinsic pontine glioma.", "33906305"),
 ]),
 ("Neurofibromatosis type 1", [
  ("Imaging-related features in the diagnostic criteria: neurofibroma, optic pathway glioma, sphenoid dysplasia, and anterolateral bowing or pseudarthrosis of a long bone.", "34012067"),
 ]),
 ("Headache and contrast (ESNR)", [
  ("Do not image children with primary headache or low-risk mild head injury. If imaging is needed, prefer techniques without radiation or sedation.", "41817704"),
  ("Decide on gadolinium case by case and consider unenhanced alternatives.", "42944874"),
 ]),
 ("Suspected abuse and cerebral palsy", [
  ("Under 24 months (ACR 2025): skeletal survey and non-contrast head CT are usually appropriate even without apparent injury. If the first survey is negative, repeat it after about 2 weeks.", "41860516"),
  ("Suspected abusive head trauma in infants: skeletal survey for all, repeated at about 2 weeks for most.", "35483021"),
  ("Metaphyseal corner fractures are highly specific; subdural hemorrhage, retinal hemorrhage and bridging vein injury are the main head findings.", "35483021"),
  ("Infants at high risk of cerebral palsy: brain MRI is the preferred test (ORITEL 2026).", "43155042"),
 ]),
])

chap("nb-inf", "腦｜感染與發炎 Infection and inflammation", "", [
 ("Pattern of enhancement and diffusion", [
  T(["Lesion", "MRI pattern"], [
   ["Pyogenic abscess", "Restricted center with a rim; “dual rim sign” on T2 or SWI in about 75% (dark outer, bright inner); perfusion not raised"],
   ["Ventriculitis", "Restricted debris in the ventricles, with linear ependymal enhancement"],
   ["Tuberculous meningitis", "Thick basal cistern enhancement, hydrocephalus, infarcts"],
   ["Noncaseating tuberculoma", "Dark on T1 and T2, homogeneous enhancement"],
   ["Caseating tuberculoma", "Bright T2 center with rim enhancement"],
   ["Miliary tuberculosis", "2–5 mm T2-dark enhancing nodules with edema"],
   ["CMV", "Linear or dotted periventricular restricted diffusion"]],
   "38893591", ""),
  ("Dual rim plus low perfusion separates abscess from high-grade glioma. Leptomeningeal enhancement is present in only about half of meningitis; always consider carcinomatosis.", "38893591"),
 ]),
 ("Encephalitis by location", [
  T(["Location", "Think of"], [
   ["Medial temporal, insula and inferior frontal, asymmetric; cortical restriction", "Herpes simplex"],
   ["Hippocampi and amygdalae, subtle at first; after marrow transplant", "HHV-6"],
   ["Basal ganglia and thalami", "EBV or flavivirus"],
   ["Basal ganglia “bubbles”", "Cryptococcal gelatinous pseudocysts"],
   ["Dorsal pons and medulla", "Enterovirus rhombencephalitis"]],
   "38893591 36194350", ""),
  ("Anti-NMDA receptor encephalitis: brain MRI is normal in about half of patients. Use imaging to exclude mimics and to search for an underlying tumor.", "38312349"),
  ("Congenital CMV: anterior temporal cysts, peritrigonal white matter change, periventricular calcification and polymicrogyria.", "36194350"),
 ]),
 ("Invasive fungal sinusitis reaching the brain", [
  ("Mucormycosis: non-enhancing “black turbinate”, T2-dark sinus contents and infiltrated fat behind the maxillary antrum. Bone destruction is seen in only about 40%, so intact bone does not exclude it.", "34767092"),
  ("Check the pterygopalatine fossa, orbital apex, cavernous sinus and carotid flow void. The black turbinate sign is not specific; normal turbinate tissue can mimic it but fills in on later images.", "34767092"),
 ]),
 ("Infection and encephalitis", [
  ("DWI of a ring-enhancing mass: pyogenic abscess cavities were all bright, cystic or necrotic tumors all dark, in one series.", "12223380"),
  ("Herpes simplex encephalitis in adults: temporal and frontal lobes, usually HSV-1. Japanese encephalitis: bilateral thalamic T2/FLAIR hyperintensity, sometimes hemorrhagic.", "30271050"),
  ("Autoimmune encephalitis: findings vary, but limbic involvement should raise the possibility.", "28183838"),
 ]),
 ("Guidelines", [
  ("Brain abscess (ESCMID 2023): MRI is recommended for diagnosis. In patients without severe disease, antibiotics may wait for aspiration or excision if it can be done within about 24 hours.", "37648062"),
  ("Neurosarcoidosis (UK 2026): exclude mimics and assess systemic disease before treatment. Corticosteroids are first line, with early TNF-α inhibition in severe or high-risk disease.", "43098727"),
  ("Encephalitis (UK Joint Societies 2026): separate adult and child guidelines now cover both infectious and autoimmune causes.", "42863638 43025661"),
 ]),
])

chap("nb-csf", "腦｜水腦與顱內壓 Hydrocephalus and CSF pressure", "", [
 ("Reading: high pressure or low pressure", [
  T(["Sign in intracranial hypertension", "Reported performance"], [
   ["Pituitary/sella height ratio <0.5", "Sensitivity 82%, specificity 67%"],
   ["Optic nerve sheath distention", "Sensitivity up to 84%, specificity up to 100%"],
   ["Optic nerve head enhancement", "Sensitivity 6.7–50%, specificity up to 98.2–100%"],
   ["Bilateral transverse sinus stenosis", "Present in up to 94%"],
   ["Slit-like ventricles", "Not sensitive: as low as 3.3%"]],
   "39801664", "Idiopathic intracranial hypertension"),
  ("An empty sella alone is commonly incidental. Look for several signs together, and exclude another cause of raised pressure first.", "39801664"),
  ("One hypoplastic transverse sinus is a normal variant: its diameter is below 50% of the other side.", "39801664"),
  T(["Feature", "Chiari I", "Spontaneous intracranial hypotension"], [
   ["Tonsil shape", "Peg-like", "Normal"],
   ["Midbrain", "No descent", "Descends"],
   ["Pons", "Normal", "Flattened, prepontine space effaced"],
   ["Dural enhancement", "None", "Pachymeningeal: smooth and non-nodular"],
   ["Subdural collection", "None", "Common"],
   ["Syrinx or hydrocephalus", "Associated", "Rare"]],
   "38106851", "Low tonsils: which one?"),
  ("Bern score: ≤2 low, 3–4 intermediate, ≥5 high probability of a CSF leak. It uses brain findings only, so read the spine separately.", "38106851"),
  ("After treatment, venous distention, pituitary enlargement and dural enhancement clear within about a month. Subdural collections may take a few weeks longer.", "38106851"),
 ]),
 ("Reading: normal pressure hydrocephalus", [
  ("DESH score: grade five markers from 0 to 2 — ventriculomegaly, wide Sylvian fissures, tight high convexity, acute callosal angle and focal sulcal dilation.", "37238936"),
  ("The callosal angle was the best single marker for separating normal pressure hydrocephalus from its mimics.", "37238936"),
  ("An aqueduct flow void is characteristic but not pathognomonic.", "37238936"),
  ("Pitfall: midbrain area also falls in normal pressure hydrocephalus. Check the other hydrocephalus signs before suggesting progressive supranuclear palsy.", "37238936"),
  ("DESH supports a shunt response, but its absence should not exclude a patient from surgery.", "37238936"),
 ]),
 ("NPH, IIH, PRES and RCVS", [
  ("Idiopathic normal pressure hydrocephalus: Evans index ≥0.3; callosal angle roughly <90°, versus brain atrophy.", "37238936"),
  ("DESH: wide Sylvian fissures with tight sulci at the high convexity.", "37238936"),
  ("Idiopathic intracranial hypertension: empty sella, flattened posterior globe, distended optic nerve sheath, transverse sinus stenosis.", "39801664"),
  ("PRES: typically symmetric parietal and occipital vasogenic edema. Atypical forms involve the brainstem, deep gray matter or cord; cytotoxic edema and hemorrhage are complications.", "31551919 | 31551919"),
  ("RCVS: beaded medium-to-large arteries, often with small convexity subarachnoid hemorrhage. Angiography can be normal in the first 4–5 days; diagnosis is often confirmed when it resolves within 1–3 months.", "25614476"),
 ]),
 ("Hydrocephalus in children (ACR 2026)", [
  ("Open fontanelle: cranial ultrasound gives a rapid view of ventricular size.", "41973891"),
  ("MRI is generally preferred to show ventricular size and the site of obstruction; rapid MRI may avoid sedation. Use non-contrast CT when speed matters or MRI is not feasible.", "41973891"),
 ]),
 ("Spontaneous intracranial hypotension", [
  ("First-line imaging: brain MRI with contrast and whole-spine MRI. Normal MRI does not exclude it.", "37147116"),
  T(["Brain MRI sign", "Bern score"], [
   ["Engorged venous sinuses", "2"],
   ["Pachymeningeal enhancement", "2"],
   ["Suprasellar cistern ≤4 mm", "2"],
   ["Subdural fluid collection", "1"],
   ["Prepontine cistern ≤5 mm", "1"],
   ["Mamillopontine distance ≤6.5 mm", "1"]],
   "34297176", "Bern score: ≤2 low, 3–4 intermediate, ≥5 high probability of a spinal CSF leak"),
  ("Spinal longitudinal extradural fluid suggests a ventral dural tear: use prone dynamic myelography.", "34297176 30923083"),
  ("No extradural fluid: use lateral decubitus myelography to look for a CSF-venous fistula.", "34297176 30923083"),
  ("First-line treatment is a non-targeted epidural blood patch.", "37147116"),
 ]),
])

chap("nb-tbi", "腦｜頭部外傷 Head trauma", "", [
 ("Reading: MRI after head injury", [
  T(["Injury", "What to look for"], [
   ["Diffuse axonal injury", "T2-bright foci, dark on T2* if hemorrhagic, at the gray–white junction, corpus callosum, internal capsule, brainstem and cerebellum"],
   ["Cortical contusion", "Focal cortical FLAIR signal; dark on T2* when hemorrhagic"],
   ["Subarachnoid hemorrhage", "Blood in sulci, cerebellar fissures and basal or perimesencephalic cisterns"]],
   "30577545", "MRI findings"),
  ("Epidural hematoma typically presents acutely. Subdural hematoma can present with blood of any age.", "30577545"),
  ("CT perfusion in severe injury added information in 60% of patients and changed management in 10%.", "30577545"),
  ("Diffusion tensor imaging shows group differences, but there is not enough evidence to diagnose an individual patient with it.", "30577545"),
 ]),
 ("Who needs CT (SNC 2026)", [
  ("CT and admission: GCS 9–13; or GCS 14–15 with post-traumatic seizure, new focal deficit, or signs of depressed or basilar skull fracture.", "43034829"),
  ("CT or structured observation: GCS 14; GCS 15 with a shunt or dual antiplatelet therapy; or GCS 15 with at least two of anticoagulant, single antiplatelet, suspected LOC, repeated vomiting, scalp wound, age ≥65.", "43034829"),
  ("Biomarker below threshold rules out the need for CT, only at age ≤65: S100B ≤6 h from injury without extracranial injury; GFAP (± UCH-L1) ≤12 h.", "43034829"),
  ("Observe at least 6 h. No routine repeat CT unless GCS drops ≥2 points or new deficits appear.", "43034829"),
 ]),
 ("Traumatic hemorrhage and axonal injury", [
  T(["Lesion", "CT appearance", "Boundaries and sites"], [
   ["Epidural hematoma", "Biconvex, hyperattenuating; low-attenuation swirl sign suggests active bleeding", "Rarely crosses sutures, can cross the midline"],
   ["Subdural hematoma", "Crescent-shaped, hyperdense when acute", "Crosses sutures but not dural reflections"],
   ["Contusion", "Small high-attenuation foci in gyral crests, often with edema", "Inferior frontal and anterior temporal lobes"],
   ["Diffuse axonal injury", "Often subtle: punctate high-density or low-attenuation foci", "Gray–white junction, corpus callosum, brainstem"]],
   "26607650", "Traumatic brain lesions on non-contrast CT"),
  ("Epidural hematoma is commonly associated with skull fracture and arterial bleeding, such as the middle meningeal artery. Subdural hematoma is commonly caused by shearing of bridging veins.", "30577545"),
  ("Diffuse axonal injury: non-contrast CT has low sensitivity. Gradient-echo MRI shows small hemorrhages and DWI is most sensitive acutely.", "26607650"),
  ("About 25–45% of contusions enlarge over time.", "26607650"),
  ("Subfalcine herniation: midline shift, compressed ipsilateral ventricle, dilated contralateral ventricle. Descending transtentorial herniation: effaced ambient and suprasellar cisterns. Tonsillar herniation: effaced cisterna magna.", "26607650"),
 ]),
 ("Severe head injury in pregnancy (EANS/WSES 2026)", [
  ("Severe isolated TBI, acute or life-threatening phase: brain CT without delay, with or without contrast, using a dose-minimizing protocol. Do not shield the abdomen; with modern scanners this can paradoxically increase maternal and fetal dose.", "43145426"),
  ("Non-acute phase: consider non-contrast brain MRI rather than CT. Avoid gadolinium unless there is no alternative study and waiting until after delivery would directly harm mother or fetus.", "43145426"),
 ]),
 ("Reporting (NIH-NINDS 2025)", [
  ("An imaging working group recommends updated definitions of key findings and structured reporting, within a classification meant to replace grouping by Glasgow Coma Scale alone.", "40393517"),
 ]),
])

chap("ns-degen", "脊｜退化與背痛 Degenerative spine and back pain", "", [
 ("MRI report checklist", [
  T(["Item", "How to describe it"], [
   ["Alignment", "Spondylolisthesis: Meyerding grade; isthmic or degenerative"],
   ["Disc", "Bulge when >25% of the circumference; otherwise protrusion, extrusion or sequestration, with migration"],
   ["Site", "Central, paramedian, foraminal or extraforaminal"],
   ["Ligamentum flavum", "Report if >4 mm or if it adds to stenosis"],
   ["Canal stenosis grade 1", "Reduced sac; rootlets still separate"],
   ["Canal stenosis grade 2", "Rootlets aggregated; some CSF remains"],
   ["Canal stenosis grade 3", "Rootlets form one bundle with no CSF"]],
   "33575851", "Italian position paper; lumbar grades shown"),
  ("Cervical or thoracic grade 3: more than 50% loss of surrounding CSF with cord compression and signal change.", "33575851"),
  ("Indirect signs of instability on supine MRI: facet fluid, synovial cyst, interspinous fluid, facet hypertrophy and disc vacuum.", "29569215"),
  ("Lumbar flexion–extension radiographs: 10° of rotation or 4 mm of translation is the usual threshold for instability.", "29569215"),
  T(["Modic type", "T1", "T2", "Meaning"], [
   ["1", "Low", "High", "Edema; may enhance"],
   ["2", "High", "Iso to high", "Fatty marrow"],
   ["3", "Low", "Low", "Sclerosis"]],
   "29569215", ""),
 ]),
 ("Postoperative lumbar spine", [
  ("Recurrent disc: central non-enhancement with a rim of enhancement on early images. Scar enhances throughout; do not delay the post-contrast scan, because contrast diffuses into the disc.", "26432098"),
  ("Nerve root enhancement is common early and is abnormal only beyond 6 months. Endplate edema and posterior disc enhancement can also be normal.", "26432098"),
  ("Infection: T2 signal through the whole disc, not only at the curettage site, and increasing on follow-up.", "26432098"),
  ("Pseudarthrosis: T1-dark and T2-bright signal between graft and vertebra for more than 6 months. Cage subsidence means >3 mm through the endplate.", "26432098"),
  ("Metal artifact: scan at 1.5 T; titanium causes less artifact than stainless steel or cobalt–chrome.", "26432098"),
 ]),
 ("Who needs imaging", [
  ("Low back pain (ACR 2021): uncomplicated acute pain or radiculopathy needs no imaging. Consider it after 6 weeks of failed treatment, or with red flags for cauda equina syndrome, cancer, fracture or infection.", "34794594"),
  ("Thoracic back pain (ACR 2024): the same 6-week rule applies. Image early with cancer, infection, immunosuppression, trauma, myelopathy or previous thoracic fusion.", "39488357"),
  ("Nonspecific neck pain (German guideline 2025): imaging should generally not be performed without warning signs.", "40665902"),
  ("Children: imaging rarely helps in transient back pain with a normal examination. Image promptly if infection or tumor is suspected.", "40409897"),
 ]),
 ("Terminology", [
  ("Lumbar disc disease: use the consensus nomenclature, version 2.0.", "24768732"),
 ]),
 ("Sacroiliac joint pain", [
  ("Multisociety guideline 2025: evidence for imaging as a diagnostic test is unclear or negative. Intra-articular injection can diagnose intra-articular pain but not extra-articular pain.", "41318933"),
 ]),
 ("Advanced techniques (ASSR 2026)", [
  ("Advanced spine imaging may not be necessary for routine back pain. It can help with complex diagnosis and interventional planning.", "41887744"),
 ]),
])

chap("ns-trauma", "脊｜外傷 Spine trauma", "", [
 ("Reading: craniocervical junction measurements", [
  T(["Interval", "Abnormal in adults", "Abnormal in children"], [
   ["Basion–dens", ">10 mm", ">12 mm"],
   ["Condyle–C1", ">2 mm", ">5 mm"],
   ["Atlas–dens", ">3 mm", ">5 mm"]],
   "27815845", "CT measurements"),
  ("A wide atlas–dens interval without a fracture suggests transverse ligament disruption and warrants MRI.", "27815845"),
  ("A retroclival epidural hematoma points to tectorial membrane injury and a distraction mechanism.", "27815845"),
  ("Fracture mimic: a C1 arch cleft is well corticated. Most are posterior and 97% of those are midline; anterior clefts are rare.", "27815845"),
  ("CT technique: 0.75 mm source data with multiplanar reformats of 2 mm or less. On MRI, add an isotropic T2 sequence for the ligaments.", "27815845"),
  ("Occipital condyle fracture: check for vertebral artery dissection. Lower cranial nerve palsy (IX–XII) is a reported complication.", "27815845"),
 ]),
 ("Reading: thoracolumbar TLICS", [
  T(["Item", "Points"], [
   ["Morphology", "Compression 1; burst 2; rotation/translation 3; distraction 4"],
   ["Posterior ligamentous complex", "Intact 0; indeterminate 2; injured 3"],
   ["Neurology", "Intact 0; nerve root 1; complete cord 2; incomplete cord 3"]],
   "40963995", "TLICS"),
  ("Total <4: conservative. 4: surgeon’s decision. >4: surgical.", "40963995"),
  ("The ligament item is the least reliable part of the score and typically needs MRI. Look at the ligamentum flavum, interspinous and supraspinous ligaments on sagittal T2 and STIR.", "40963995"),
  ("Facet dislocation on axial CT: look for the reversed hamburger sign. Check the vertebral artery flow void as well.", "40963995"),
 ]),
 ("First test", [
  ("Acute spinal trauma (ACR AC, 2024 update): CT is generally first line — fast, accurate, easily accessible.", "40409895"),
  ("AO Spine 2026: CT and MRI are strongly recommended as the standard for imaging cervical spine injury.", "41580985"),
  ("Children: a German consensus algorithm uses the pediatric Glasgow Coma Scale to assign three pathways, then age, mechanism and examination.", "42301328"),
 ]),
 ("Cervical spine trauma", [
  ("Basion–dens interval >10 mm in adults or >12 mm in children suggests atlanto-occipital injury.", "27815845"),
  ("Jefferson fracture: C1 burst from axial loading. Hangman’s fracture may be stable if displaced <3 mm, angled <15° and the C2–3 disc space is normal.", "24338595"),
  ("Flexion teardrop fracture disrupts all supporting ligaments and is highly unstable. Bilateral facet dislocation is the most severe flexion–distraction injury.", "24554380"),
  ("An os odontoideum has a corticated convex margin and a rounded, hypertrophied anterior C1 arch. A type II dens fracture has a flat, sharp, uncorticated margin.", "27815845"),
 ]),
 ("Thoracolumbar injury", [
  ("TLICS and AOSpine both treat posterior ligamentous complex integrity as critical.", "38590587"),
  ("CT shows the posterior ligamentous complex only indirectly and misses up to 30% of injuries; MRI is the reference standard.", "38590587"),
 ]),
 ("Craniocervical junction", [
  ("Basilar invagination: type I has atlantoaxial dislocation and is unstable; type II does not. The McRae line, Chamberlain line and Boogard angle are the most reliable measurements.", "40331793"),
 ]),
])

chap("ns-cord", "脊｜脊髓病變 Myelopathy and cord lesions", "", [
 ("Cord lesion: length, location, enhancement", [
  T(["Pattern", "Think of"], [
   ["Short, several, peripheral, no expansion", "Multiple sclerosis"],
   ["Long, ill-defined, heterogeneous; lens-shaped enhancement on sagittal images", "NMOSD"],
   ["Long, more than two-thirds of the cross-section", "Transverse myelitis"],
   ["Long, dorsal columns, inverted V", "Subacute combined degeneration"],
   ["Long, anterior horns “owl eyes”, restricted diffusion", "Anterior spinal artery infarct; check the aorta"],
   ["Long, reaching the conus, with surface flow voids", "Dural arteriovenous fistula"],
   ["Short, popcorn, dark rim, blooming", "Cavernoma"],
   ["Focal, at a stenotic disc level", "Compressive myelopathy"]],
   "29949034", ""),
  T(["Cord tumor", "Clue"], [
   ["Ependymoma", "Homogeneous enhancement, polar cysts, dark hemorrhagic “cap sign” in about one third"],
   ["Astrocytoma", "Heterogeneous enhancement"],
   ["Hemangioblastoma", "Intense nodule with a flow-void feeding vessel"],
   ["Metastasis", "Short, often multiple enhancing foci"]],
   "29949034", ""),
 ]),
 ("Intradural extramedullary masses", [
  ("Meningioma: iso-intense, homogeneous enhancement, dural tail. Neurofibroma may show a T2 “target sign” with a dark center.", "34574050"),
  ("In children, about 30% of cord astrocytomas do not enhance.", "34574050"),
 ]),
 ("Degenerative cervical myelopathy (AO Spine)", [
  T(["Severity", "mJOA score"], [
   ["Mild", "15–17"],
   ["Moderate", "12–14"],
   ["Severe", "≤11"]],
   "42784504", ""),
  ("Evidence is too weak to use MRI parameters routinely to predict decline or to time surgery in mild disease.", "42784504"),
  ("Diffusion-weighted cord signal may be used to estimate prognosis after surgery (conditional recommendation).", "40257837"),
 ]),
 ("Cauda equina syndrome", [
  ("One Delphi study required at least one of leg weakness, bowel or bladder dysfunction, or saddle anesthesia, plus confirmatory MRI. The panel was a single practice with 18 respondents.", "42933725"),
 ]),
 ("Cord tumors", [
  ("Ependymoma: commonest intramedullary tumor in adults; central and well defined. Astrocytoma: commonest in children; eccentric and ill defined.", "39777329"),
  ("Cord hemangioblastoma: intensely enhancing nodule with feeding-vessel flow voids.", "29949034"),
 ]),
 ("Chiari and syrinx", [
  ("MRI is the standard for tonsillar herniation and a crowded posterior fossa. Asymptomatic or mildly symptomatic patients can be managed conservatively (WFNS).", "39925305"),
 ]),
])

chap("ns-inf", "脊｜感染 Spinal infection", "", [
 ("Discitis or a mimic", [
  T(["Feature", "Infection", "Modic 1"], [
   ["Disc on T2", "Bright throughout, loss of the nuclear cleft", "Not bright"],
   ["Endplate", "Blurred or destroyed", "Irregular but intact"],
   ["DWI in the vertebrae", "Diffuse, amorphous", "Paired linear bands: “claw sign”"],
   ["Soft tissue", "Epidural or paraspinal abscess", "None"]],
   "34862958", ""),
  ("MRI sensitivity is up to 92%, or 95% with contrast, and specificity up to 96%.", "34862958"),
  ("Other mimics: Andersson lesion, SAPHO syndrome, neuropathic spine, gout and CPPD. Use CT to show crystals, bone debris or sclerosis.", "34862958"),
 ]),
 ("Tuberculous or pyogenic", [
  T(["Feature", "Tuberculous", "Pyogenic"], [
   ["Extent", "≥3 vertebral bodies, subligamentous spread", "Usually ≤2 bodies"],
   ["Posterior elements", "Can be involved", "Usually spared"],
   ["Paraspinal signal", "Well defined", "Ill defined"],
   ["Abscess wall", "Thin, smooth", "Thick, irregular"],
   ["Vertebral enhancement", "Focal, heterogeneous", "Diffuse, homogeneous"]],
   "38792723", ""),
 ]),
 ("Tuberculosis", [
  ("MRI is the primary test but cannot reliably identify the cause, so tissue diagnosis with drug-susceptibility testing is needed. Six months of rifampicin-based treatment is enough in clinical responders (ICM 2025).", "42678288"),
  ("Add FDG PET/CT when MRI is inconclusive, contraindicated or degraded by implants, or when the end of treatment is uncertain (AO Spine 2026, conditional).", "42533326"),
 ]),
 ("Pyogenic spondylodiscitis (ICM 2025)", [
  ("MRI is the gold standard for initial diagnosis but has a limited role in monitoring. Radiological progression in a clinically stable patient does not require surgery.", "42678285"),
  ("The panel rejected empirical treatment without tissue diagnosis, even early. ESR and CRP are the most reliable blood tests.", "42678285"),
 ]),
])

chap("ns-met", "脊｜腫瘤與脊髓壓迫 Spine tumors and cord compression", "", [
 ("Solitary vertebral lesion", [
  T(["Lesion", "Clue"], [
   ["Hemangioma", "Polka-dot trabeculae on CT; bright T1 and T2 with fat suppression"],
   ["Bone island", "Dark on all sequences, no enhancement"],
   ["Osteoid osteoma", "Nidus under 1.5–2 cm with sclerosis"],
   ["Osteoblastoma", "Larger than 1.5–2 cm; secondary aneurysmal bone cyst in 10–20%"],
   ["Giant cell tumor", "Low to intermediate T2 from fibrosis or hemosiderin"],
   ["Metastasis", "Dark T1 without fat signal, no signal loss from fat"]],
   "32601958", ""),
  ("MRI found spinal metastases better than CT: sensitivity 98.5% against 66.2%.", "32601958"),
 ]),
 ("Malignant cord compression", [
  ("Perform MRI within 24 hours of suspicion. If surgery is indicated, it is ideally done within 8–24 hours.", "42228280"),
  ("Malignant spinal cord compression (Spanish consensus 2025): covers indications and time intervals; recommends compression and instability scales plus structured reports.", "40412852"),
 ]),
 ("After spine SBRT", [
  ("Use risk-adapted rather than fixed follow-up. Prioritize early MRI only if salvage treatment is feasible.", "42009281"),
 ]),
 ("Chordoma", [
  ("Metastases develop in 40–60% over the disease course. The 2026 global consensus advises maximal safe surgery followed by high-dose conformal radiotherapy at experienced centers.", "42424068"),
 ]),
])

chap("ns-nerve", "脊｜周邊神經 Peripheral nerves", "", [
 ("Nerve entrapment on ultrasound and MRI", [
  ("Entrapped nerve: enlarged and T2-bright just proximal to the compression; hypoechoic on ultrasound. High T2 signal alone may be magic angle, avoided by keeping the limb under 30° to the main field.", "36224295"),
  ("Always report denervation edema or fatty atrophy; the muscle pattern shows which nerve and level. Then look for a cause: ganglion, mass, tenosynovitis or accessory muscle.", "36224295"),
  T(["Site", "Nerve", "Look for"], [
   ["Quadrilateral space", "Axillary", "Teres minor atrophy; posteroinferior paralabral cyst"],
   ["Suprascapular notch", "Suprascapular", "Cyst or ossified ligament"],
   ["Arcade of Frohse", "Posterior interosseous", "Focal thickening at the proximal radius"],
   ["Distal humerus", "Median", "Supracondylar spur with ligament of Struthers"],
   ["Cubital tunnel", "Ulnar", "Anconeus epitrochlearis"]],
   "36224295", ""),
  ("Morton neuroma: usually the third intermetatarsal space, isointense to muscle on T1, low to intermediate on T2, with enhancement.", "37782348"),
  ("Saphenous nerve at the knee can be compressed by a parameniscal cyst or ganglion, or injured at surgery.", "37782348"),
 ]),
 ("Peripheral nerve injury", [
  ("Ultrasound suits superficial nerves. It shows whether the nerve is completely or partly severed, stump position, scar, hematoma and neuroma.", "37780718"),
  ("Cubital tunnel syndrome: ulnar nerve thickening, hypoechoic fascicles on ultrasound and high T2 signal on MRI.", "37780718"),
  ("Chronic denervation leads to fatty infiltration of muscle, which MRI can quantify.", "31700612"),
 ]),
 ("Grading trauma on ultrasound", [
  ("Loss of fascicular echotexture was seen in 73.8% of high-grade injuries and 9.4% of low-grade injuries. The review included only 74 patients.", "42706744"),
 ]),
 ("Carpal tunnel syndrome", [
  ("AAOS: this is a clinical diagnosis. Ultrasound and nerve conduction tests are kept for diagnostic uncertainty or possible recurrence.", "42970225"),
  ("Ultrasound-guided steroid injection gave better function and symptom scores, with fewer adverse events, than landmark guidance.", "42803940"),
 ]),
 ("Guillain-Barré syndrome", [
  ("Ultrasound shows enlarged nerve cross-sectional area, including the cervical and peroneal nerves.", "40782205"),
 ]),
 ("Neurofibromatosis type 1", [
  ("At-risk nerve sheath tumors are defined by combining histology, molecular findings and imaging. Prior radiotherapy, internal tumor burden and genotype mark higher-risk patients.", "43021633"),
 ]),
])

chap("ni-evt", "介入｜取栓 Thrombectomy", "AHA/ASA 2026 criteria are in the stroke chapter", [
 ("Reading: before thrombectomy", [
  T(["Measure", "Threshold", "Caution"], [
   ["CT perfusion core", "rCBF <30% of the other side", "Combine with collaterals, time and deficit"],
   ["Hypoperfused tissue", "Tmax >6 s", "The difference from core is the penumbra"],
   ["MRI core", "ADC <620 × 10⁻⁶ mm²/s", "DWI change can reverse after thrombectomy: pooled 23% of patients"],
   ["ASPECTS", "0–10", "One score is not a fixed infarct size; change can be rapid"]],
   "43146265", "Core and penumbra"),
 ]),
 ("Reading: CT after thrombectomy", [
  ("High density right after thrombectomy is usually contrast staining, not blood. In one series 74.5% of patients had high density on mixed images, but only 10.4% had hemorrhage on dual-energy CT.", "33117268"),
  T(["Dual-energy CT", "Virtual non-contrast", "Iodine map"], [
   ["Contrast staining only", "No high density", "High"],
   ["Hemorrhage only", "High density", "No iodine"],
   ["Mixed", "High density", "High"]],
   "33117268", "Blood or contrast?"),
  ("Most new hemorrhage appeared within 24 h: 10.4% immediately, 30.2% at 24 h. Repeat imaging at 24 h.", "33117268"),
  ("Staining is not harmless: 30.9% of patients with pure staining later had hemorrhagic transformation.", "33117268"),
  ("Without dual-energy CT, a hemosiderin-sensitive MRI sequence can help, because iodine is unlikely to mimic blood on it.", "33117268"),
  ("Reperfusion on angiography: mTICI 2b is at least 50% of the territory, mTICI 3 is complete.", "43146265"),
  ("Early malignant edema: loss of gray–white differentiation and sulcal effacement.", "43146265"),
 ]),
 ("Medium and distal vessel occlusion", [
  T(["Trial", "Population", "Good outcome (EVT vs medical)", "Symptomatic ICH"], [
   ["ORIENTAL-MeVO", "Moderate to severe deficit, median NIHSS 10", "mRS 0–2 58.6% vs 46.6%", "4.7% vs 2.2%"],
   ["DISCOUNT", "Median NIHSS 8", "62% vs 68%", "11% vs 3%"],
   ["DISTAL, 12 months", "Median NIHSS 6", "No difference in mRS (OR 0.81)", "—"]],
   "42127389 42485024 42105785", "DISCOUNT hemorrhage rates compare patients who actually had thrombectomy with those who did not"),
  T(["SVIN 2026", "Class"], [
   ["Proximal or dominant M2, disabling, salvageable tissue", "IIa"],
   ["Nondominant or codominant M2, disabling, NIHSS ≥6", "IIb"],
   ["Nondominant M2, mild and nondisabling", "III: no benefit"],
   ["M3/M4, routine", "III: no benefit"],
   ["Isolated PCA, routine", "III: no benefit"]],
   "42404835", "Differs from AHA/ASA 2026, which was written before ORIENTAL-MeVO"),
 ]),
 ("Large core, mild deficit and very late window", [
  T(["Setting", "Trial result (EVT vs medical)"], [
   ["ASPECTS 0–2, age <80, within 6.5 h", "mRS 0–3 31.4% vs 8.5%; mortality 38.4% vs 59.6%"],
   ["Mild stroke with LVO and at-risk tissue (MILD-MT)", "mRS 0–1 69.4% vs 50.0%; serious procedural complications 13.2%"],
   ["24–72 h with salvageable tissue (LATE-MT)", "Common OR 1.74; symptomatic ICH 4.8% vs 0%; deaths 6.0% vs 1.8%"],
   ["Basilar occlusion at 3 years (ATTENTION)", "mRS 0–3 38.4% vs 18.3%"]],
   "41979451 42929671 42929656 41460644", ""),
  ("For LVO with NIHSS 0–5, experts weigh disability from the specific symptom, such as aphasia or vision loss. Proximal occlusion, poor collaterals and large penumbra suggest later deterioration.", "41084289"),
 ]),
 ("After reperfusion", [
  T(["Adjunct", "Trial", "Result vs control"], [
   ["Intra-arterial alteplase", "CHOICE-2", "mRS 0–1 57.5% vs 42.5%; mortality 12.1% vs 6.4%"],
   ["Tirofiban", "ATTRACTION", "mRS 0–2 49% vs 43%; symptomatic ICH 12% vs 9%, not significant"],
   ["Reperfusion-guided blood pressure", "2026 JAMA Neurol trial", "Favorable outcome 60.0% vs 47.1%"]],
   "42096239 42341797 42258192", ""),
  ("No-reflow means open large arteries with impaired microvascular perfusion. Experts prefer CBF or CBV over Tmax to assess it, ideally within 6 hours.", "42861924"),
 ]),
 ("Underlying intracranial stenosis", [
  ("Occlusion from intracranial atherosclerosis has more re-occlusion and more often needs adjunctive treatment than embolic occlusion.", "42974351"),
 ]),
])

chap("ni-aneu", "介入｜動脈瘤、AVM 與頸動脈 Aneurysm, AVM and carotid disease", "", [
 ("Reading: which aneurysm study, and its blind spots", [
  T(["Test", "Strength", "Blind spot"], [
   ["DSA with 3D rotation", "Gold standard; shows aneurysms <3 mm", "Invasive"],
   ["CTA", "Sensitivity 93.3–97.2% above 3 mm", "Small aneurysms next to the skull base: sensitivity 61%"],
   ["TOF MRA", "No contrast; 3 T is better than 1.5 T (sensitivity 76.6% vs 53.6%)", "Flow-dependent signal"],
   ["Contrast MRA", "Flow-independent", "Needs gadolinium"]],
   "35242823", "Modality table"),
  ("Report size, neck width, depth/neck ratio, irregular shape and location.", "35242823"),
  ("Vessel wall MRI: no wall enhancement is strongly associated with stability (negative predictive value 96.2%). Enhancement alone does not prove instability.", "35242823"),
  ("In subarachnoid hemorrhage with several aneurysms, thick wall enhancement can point to the one that ruptured.", "35242823"),
  ("False wall enhancement: slow or stagnant flow, flow artifact and contrast leakage.", "35242823"),
 ]),
 ("Unruptured aneurysm (SNIS 2026)", [
  ("Unruptured aneurysm (SNIS 2026): control hypertension and smoking (Class 1). Size, irregular shape, growth and aneurysm wall enhancement may identify higher rupture risk (Class 2B).", "43212077"),
  ("Aneurysm screening with non-invasive imaging: two or more affected first-degree relatives, or ADPKD (Class 1).", "43212077"),
  ("Screening can also help in type IV Ehlers-Danlos, Marfan and Loeys-Dietz syndromes and fibromuscular dysplasia (Class 2A). With one affected first-degree relative, decide individually (Class 2B).", "43212077"),
  ("Follow untreated aneurysms with noninvasive imaging that limits radiation and contrast. If an infundibulum is uncertain, MRA, CTA or catheter angiography may help.", "43212077"),
 ]),
 ("Imaging and grading", [
  ("CTA sensitivity depends on size: about 53% below 2 mm and 95% above 7 mm.", "39443148"),
  ("Most ruptured aneurysms are smaller than 7 mm, so small size alone is not reassuring.", "39443148"),
  ("MRA is the main noninvasive follow-up for coiled aneurysms.", "39443148"),
  ("Wall enhancement is associated with inflammation and growth, but its positive predictive value for instability is only 55.8%.", "39443148"),
  ("Spetzler–Martin grading of brain AVM uses lesion size, eloquent location and venous drainage.", "30911574"),
 ]),
 ("Ruptured aneurysm (ESO/EANS 2026)", [
  ("If coiling and clipping are equally suitable in a patient in good condition, coiling is recommended.", "42095754"),
  ("Expert consensus: treat within 24 hours, at a center with at least 70 cases a year.", "42095754"),
 ]),
 ("AVM and dural fistula", [
  ("Conservatively managed brain AVMs in the TOBAS registry had 1.7 poor outcomes per 100 patient-years; the rate was 1.1 in unruptured AVMs. Prior rupture raised the risk (HR 5.6).", "39393100"),
  ("Radiosurgery for Spetzler–Martin IV–VI AVMs obliterated 34.2% over a median of 50 months. Later hemorrhage occurred in 12.2%.", "39919274"),
  ("Spinal dural arteriovenous fistula: surgery gives more complete occlusion and less recurrence than endovascular treatment. Neurological improvement is similar.", "39835409"),
 ]),
 ("Intracranial and carotid stenosis", [
  ("ESO 2022: angioplasty or stenting is not first choice in high-grade symptomatic intracranial stenosis.", "36082254"),
  ("If intracranial angioplasty is done, a drug-coated balloon had less 6-month restenosis than a bare-metal stent (11% vs 29%).", "41557900"),
  ("ECST-2: adding revascularization to optimized medical therapy showed no benefit at 2 years in asymptomatic or low-to-intermediate-risk symptomatic carotid stenosis.", "40252662"),
 ]),
 ("Children", [
  ("Elective pediatric neurointervention should be done in high-volume centers, defined as at least 20 endovascular treatments in children a year.", "40500125"),
 ]),
])

chap("ni-mma", "介入｜慢性硬膜下血腫栓塞 Middle meningeal artery embolization", "", [
 ("Reading: chronic subdural hematoma before and after embolization", [
  T(["CT type (Nakaguchi)", "Meaning"], [
   ["Homogeneous, laminar", "Thought to be younger"],
   ["Separated", "Older; highest recurrence after burr-hole drainage and slower resolution after embolization alone"],
   ["Trabecular", "Resolution stage with membrane fibrosis"]],
   "38725642", "Internal architecture"),
  T(["Membrane grade (dual-energy CT)", "Finding"], [
   ["I", "Enhancing outer membrane"],
   ["II", "Early inner membrane with a spandrel sign (triangular tissue between the two membranes)"],
   ["III", "Outer membrane plus a complete inner membrane"]],
   "38725642", "Membrane maturity"),
  ("Contrast MRI or contrast dual-energy CT shows the membranes. Non-contrast CT can miss solid membranes, because they look like low-density fluid.", "38725642"),
  ("Why it matters: a hematoma made of solid membrane will not drain, and craniotomy with membranectomy is preferred.", "38725642"),
  ("Density alone cannot always separate a chronic subdural hematoma from a hygroma.", "38725642"),
 ]),
 ("Recommendations (SNIS 2026)", [
  ("As an adjunct to surgical drainage it is recommended to lower recurrence (class I, level A).", "42055825"),
  ("Alone, it is reasonable for high surgical risk, bleeding tendency or older patients (class IIa).", "42055825"),
  ("Look for dangerous collaterals before embolization (class I).", "42055825"),
  ("Evidence does not support its use in acute or asymptomatic subdural hematoma (ARISE III).", "42097871"),
 ]),
 ("Trials", [
  T(["Trial", "Recurrence or failure (embolization vs control)"], [
   ["EMBOLISE", "4.1% vs 11.3% at 90 days"],
   ["EMMA-Can", "4.3% vs 28% at 90 days"],
   ["STEM", "16% vs 36% at 180 days"],
   ["MEMBRANE", "11.6% vs 22.1%"],
   ["MAGIC-MT", "6.7% vs 9.9% at 90 days, not significant"],
   ["EMPROTECT", "14.8% vs 21.0% at 6 months, not significant"]],
   "41608698 42060283 42295790 40471557", "Endpoints and populations differ between trials"),
  ("On CT/MRI in EMBOLISE, hematoma volume was 20.6 mL vs 28.9 mL at 90 days. The prespecified imaging endpoints did not differ.", "41591252"),
 ]),
])

chap("ni-spine", "介入｜脊椎介入 Spine intervention", "", [
 ("Reading: vertebroplasty planning and follow-up", [
  ("Before: look for nerve compression as well. Vertebroplasty does not treat nerve compression pain.", "35943687"),
  ("Kümmell disease (nonunion): gas or fluid in a cleft inside the vertebral body. Ambulatory patients without it had limited benefit from vertebroplasty.", "35943687"),
  ("Warn about posterior wall damage and four or more fractures: both are relative contraindications.", "35943687"),
  T(["Look for afterwards", "Reported rate"], [
   ["Cement leak", "34–91.3% of vertebral bodies; symptomatic 1.08%"],
   ["Pulmonary cement embolism", "1–6.8% on radiographs, 2.1–26% on CT; symptomatic 0.4%"],
   ["New vertebral fracture", "4.9–19% of patients"],
   ["Re-collapse of the treated level", "0.56–3.2%"],
   ["Infection", "0.1–0.46%"]],
   "35943687", "Post-procedure checklist"),
  ("Describe any cement in the spinal canal, veins, heart or lungs.", "35943687"),
 ]),
 ("Vertebral augmentation", [
  ("CIRSE: results are best when done 3–6 weeks after an osteoporotic fracture. Vertebroplasty is more accessible; kyphoplasty restores height better but takes more time and resources.", "41184540"),
  ("Spanish Delphi 2026: start with radiographs and add MRI in symptomatic patients. The panel did not agree on whether vertebroplasty and kyphoplasty are equivalent.", "41699302"),
  ("Cement leakage is the most common complication of vertebroplasty; most are asymptomatic. Leak into paravertebral veins can cause pulmonary embolism.", "37763655"),
  ("Local infection and untreated hematogenous infection are absolute contraindications to vertebroplasty.", "37763655"),
 ]),
 ("Facet joint injection (ESSR/ESNR 2025)", [
  ("All guidance methods are safe. Facet joint injection and medial branch block give similar results, and the best evidence is for the lumbar spine.", "40338342"),
 ]),
 ("Before the procedure", [
  ("SIR 2019: low and high bleeding risk procedures. Low risk: no routine tests; INR up to about 3.0 acceptable; transfuse platelets if <20,000.", "W_sir W_sir2 | W_sir W_sir2"),
  ("Low risk: do not withhold aspirin or clopidogrel; most anticoagulants can restart about 24 h after the procedure.", "W_sir"),
 ]),
])
