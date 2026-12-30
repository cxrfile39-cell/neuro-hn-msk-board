# 內容來源檔（骨骼肌肉）：每一條 = (文字, "來源代號 來源代號")；純數字為 PMID，W_ 開頭為網頁
CH = []
def chap(id, name, note, secs): CH.append(dict(id=id, name=name, note=note, secs=secs))
def T(head, rows, refs, cap=""): return dict(t="table", head=head, rows=rows, refs=refs.split(), cap=cap)

chap("m-new", "先看這裡 What changed in 2025–2026", "Changes most likely to affect daily practice; details are in each chapter", [
 ("Musculoskeletal", [
  T(["Topic", "What is new"], [
   ["Meniscus reports", "SSR 2026: describe the tear in words, give extrusion in millimeters, and do not call it traumatic, degenerative or repairable"],
   ["Rotator cuff reports", "SSR 2026: standard terms for tendon degeneration, tears, atrophy and the postoperative cuff"],
   ["Soft-tissue masses", "Soft Tissue-RADS (ACR work in progress): MRI categories 0–6 with linked management"],
   ["Muscle injury", "Muscle-RADS 1.0 proposal: categories follow the highest injured structure"],
   ["Bone marrow edema", "2026 Delphi: transient osteoporosis of the hip and regional migratory osteoporosis are grouped as bone marrow edema syndrome"],
   ["CPPD terms", "G-CAN 2026: “pseudogout” is dropped; “chondrocalcinosis” is kept for radiographs only"],
   ["Delayed fracture healing", "New ACR topic: combine time, clinical and imaging criteria"],
   ["Genicular artery embolization", "A sham-controlled trial found no benefit at 12 months, while societies published supportive documents"]],
   "42283751 43158863 41296918 43198429 43228175 42264993 43142325 42009866", ""),
 ]),
])

chap("mj-shl", "關節｜肩 Shoulder", "", [
 ("Adhesive capsulitis on imaging", [
  T(["Sign", "Threshold", "Sensitivity / specificity"], [
   ["Coracohumeral ligament", ">4 mm", "59% / 95%"],
   ["Rotator interval capsule", "7 mm", "64% / 86%"],
   ["Axillary pouch capsule", ">4 mm", "65% / 90%"],
   ["Lost fat under the coracohumeral ligament", "Complete", "32% / 100%"],
   ["Bright inferior glenohumeral ligament on fat-saturated T2", "Present", "85–88% / 88%"]],
   "27107871", ""),
 ]),
 ("Rotator cuff", [
  ("Goutallier: 5 CT stages of cuff fatty degeneration; infraspinatus degeneration strongly worsens supraspinatus repair results.", "8020238"),
  ("Infraspinatus degeneration does not recover even after effective repair, so operate before it develops.", "8020238"),
  ("Rotator cuff report: site, extent, pattern, fatty atrophy, retraction; for partial tears, articular, bursal or intratendinous, with 50% thickness as the divider.", "38411840"),
  ("Classify tears by size, tendons involved, thickness, fatty infiltration and retraction (2026 international consensus).", "42770373"),
  ("Partial-thickness posterosuperior tears (ESSKA–ESA 2026): describe location, depth and tendon involved. Progression is unpredictable, and current imaging has limits.", "42704696"),
 ]),
 ("Instability", [
  ("Anterior shoulder dislocation: Hill-Sachs lesion is a posterosuperior humeral head compression fracture; Bankart lesion is an inferior labral avulsion from the glenoid rim.", "28932699"),
  ("Glenoid bone loss of 20–25% of the inferior width usually needs bony repair. CT measures the fragment best.", "28932699"),
  ("Posterior shoulder dislocation is missed in about 50%: the AP view may look nearly normal. Look for a reverse (anterior) Hill-Sachs lesion and get an axillary or scapular Y view.", "28932699"),
  ("Primary anterior dislocation: image before and after reduction. Surgery may be discussed at age <40 years, in contact athletes or with significant bone loss.", "42573533"),
 ]),
 ("Acute pain (ACR 2024)", [
  ("Radiographs come first. If they are normal or inconclusive, choose ultrasound, MRI, CT or arthrography by the suspected injury.", "40409888"),
 ]),
])

chap("mj-elw", "關節｜肘、腕與手 Elbow, wrist and hand", "", [
 ("Wrist ligaments and occult carpal fracture", [
  ("Scapholunate gap >4 mm, scapholunate angle >60° or capitolunate angle >30° on radiographs suggests instability.", "39281114"),
  ("Consensus: start with dorsopalmar and lateral radiographs, then stress views or dynamic fluoroscopy. CT or MR arthrography is most accurate for ligament and cartilage; ultrasound is not part of the standard work-up.", "34100996"),
  ("Fractures of the lunate, triquetrum, trapezoid, capitate and hamate are often invisible on radiographs. Use CT when suspicion remains.", "35071978"),
  ("Missing hook “ring” of the hamate on the frontal view suggests a hook fracture. No marrow edema on fat-saturated MRI excludes a recent fracture.", "35071978"),
  ("With a distal radius fracture, look for scapholunate, lunotriquetral and TFCC injury.", "35071978"),
 ]),
 ("Elbow MRI", [
  ("FABS position (flexed, abducted, supinated) shows the distal biceps insertion. Its long and short heads can insert separately, so assess both.", "32999696"),
  ("Ulnar collateral ligament: contrast tracking under the ligament along the sublime tubercle is the “T sign” of a partial tear.", "32999696"),
  ("The capitellar pseudodefect is normal. Osteochondritis dissecans is anterolateral, at 11–15 years; fluid behind the fragment means instability.", "32999696"),
  ("Bright ulnar nerve signal alone occurs in 60% of people without symptoms; rely on nerve size as well.", "32999696"),
 ]),
 ("Scaphoid", [
  ("Scaphoid: radiographs detect no more than 70%. If they are negative and suspicion remains, do MRI (or CT) within 3–5 days.", "32175096"),
  ("Scaphoid: CT with coronal and sagittal reconstructions is best for classification, displacement and union.", "32175096"),
  ("Scaphoid: the proximal pole has a single vascular supply, which carries 70–80% of the intraosseous flow. Proximal fractures should generally be treated with internal fixation.", "32175096"),
  T(["Question", "Best test"], [
   ["First test", "Radiographs"],
   ["Occult fracture", "MRI (highest sensitivity) or CT"],
   ["Acute or chronic", "CT, then MRI if still unclear"],
   ["Union, malunion, humpback deformity", "CT"],
   ["Vascularity of nonunion", "Contrast-enhanced MRI"],
   ["After surgery", "CT"]],
   "42277387", "2026 interdisciplinary Delphi"),
  ("Reported radiograph miss rates vary; this Delphi document cites 16–19%. Pooled sensitivity is 94.2% for MRI and 81.5% for CT; specificity is 97.7% and 96.0%.", "42277387"),
 ]),
 ("Wrist and distal radius", [
  ("Distal radius: report radial inclination, volar or dorsal tilt, intra-articular step or gap, and ulnar variance or radial shortening.", "26568715"),
  ("TFCC: blood supply is concentrated at the peripheral insertions and the central disc is relatively avascular, which affects healing.", "42002607"),
  ("Chronic hand or wrist pain: radiography is usually the first study (ACR 2023).", "38823956"),
 ]),
 ("Elbow", [
  ("Elbow: the anterior band of the ulnar collateral ligament resists valgus; the lateral ulnar collateral ligament is the key lateral stabilizer.", "30945023"),
 ]),
])

chap("mj-hip", "關節｜髖與鼠蹊 Hip and groin", "", [
 ("Reading: hip MRI", [
  ("Use a small field of view (15–20 cm) and slices ≤3.5 mm in three planes.", "33101554"),
  T(["Marrow finding", "Osteonecrosis", "Transient osteoporosis", "Non-displaced or insufficiency fracture"], [
   ["Key sign", "Double-line sign on T2 (up to 80%)", "Edema without a focal defect or subchondral change", "Dark T1 line with surrounding edema"],
   ["Note", "Bilateral in up to 40%: image both hips", "Resolves within 6–12 months", "After collapse, it can look the same as osteonecrosis"]],
   "33101554", "Edema in the femoral head"),
  ("Contrast can help when doubt remains: the proximal fragment beyond the band enhances in fracture but not in osteonecrosis.", "26885391"),
  ("Labral normal variants: a cleft at 4 o’clock (sublabral sulcus), and round, flat or absent labra in people without symptoms.", "33101554 26885391"),
  T(["Measurement", "Reading"], [
   ["Lateral center-edge angle", "<20° dysplasia; 20–25° borderline; 25–39° normal; ≥40° overcoverage"],
   ["Head–neck offset", "<10 mm fits cam morphology"],
   ["Supra-acetabular fossa", "12 o’clock roof defect; normal variant in up to 10%"]],
   "33101554", "Shape"),
  ("Pigmented villonodular synovitis: effusion with synovium that is dark on T1 and T2 from hemosiderin. Synovial chondromatosis can cause an apple-core femoral neck.", "33101554"),
  ("Joint space on radiographs: 3–5 mm is normal; <2 mm is narrowed.", "26885391"),
  ("Slipped epiphysis: Klein’s line along the lateral femoral neck does not cross the femoral head on the AP view.", "26885391"),
 ]),
 ("Impingement and instability", [
  ("Femoroacetabular impingement: cam, pincer or, most often, mixed. Alpha angle >55° is a risk factor, but these shapes occur in up to 25% of asymptomatic people.", "26715128"),
  ("Hip instability (2026 Delphi): use AP pelvis, false-profile and Dunn views, with MRI and CT. Instability can exist without typical radiographic signs.", "41926199"),
  ("No agreement was reached on the FEAR index, crescent sign or anterior capsule thickness.", "41926199"),
 ]),
 ("Groin pain in active adults (ESSKA 2026)", [
  ("Use the terms adductor-, iliopsoas-, inguinal-, pubic- or hip joint-related pain. Radiographs or ultrasound come first; MRI, CT and diagnostic injection are second line.", "42704670"),
 ]),
 ("Acute pain (ACR 2024)", [
  ("Examination alone cannot exclude a hip fracture. Start with radiographs and add CT or MRI in selected scenarios.", "40409883"),
 ]),
])

chap("mj-knee", "關節｜膝 Knee", "", [
 ("Cysts and fat pad around the knee", [
  T(["Location", "Usual lesion"], [
   ["Between medial gastrocnemius and semimembranosus", "Baker cyst; edema along fascial planes if ruptured"],
   ["Joint line, touching a meniscus", "Parameniscal cyst; look for the tear"],
   ["Along the dorsal PCL", "PCL ganglion, multilocular"],
   ["Proximal tibiofibular joint", "Ganglion; check the peroneal nerve and anterior compartment muscles"]],
   "23479129", ""),
  ("A “cyst” in an unusual place needs contrast: synovial sarcoma and myxoid tumors can be uniformly T2 bright but enhance inside.", "23479129"),
  ("Hoffa fat pad edema at the superolateral corner suggests impingement. Edema can also be asymptomatic, so correlate it before calling it the cause of pain.", "27000624"),
  ("A nodule or synovium that is dark on all sequences in the fat pad suggests tenosynovial giant cell tumor (PVNS).", "27000624"),
 ]),
 ("Meniscus", [
  ("Meniscal tear: signal reaching the articular surface on two consecutive sagittal images; on one only, report “possible tear”.", "26883139"),
  ("Bucket-handle and radial tears need coronal and axial images too; do not miss the posterior root.", "26883139"),
  T(["MRI accuracy vs arthroscopy", "Sensitivity", "Specificity"], [
   ["Medial", "91.0%", "87.7%"],
   ["Lateral", "78.5%", "94.0%"]],
   "42048590", "75 studies, 8507 patients"),
  ("Using both a surfacing signal and distortion gave the best sensitivity for lateral tears. Requiring two or more images made no difference.", "42048590"),
 ]),
 ("Reporting the meniscus (SSR 2026)", [
  ("Use words such as horizontal, longitudinal-vertical, radial or complex instead of numerical grades.", "42283751"),
  ("Place the finding in the outer, middle or inner third, or at the meniscocapsular junction. Describe root lesions by distance from the tibial insertion.", "42283751"),
  ("Report extrusion in millimeters with the compartment and the coronal slice, preferably at the mid-tibial plateau.", "42283751"),
  ("Discoid lateral meniscus: body width ≥15 mm on a mid-coronal slice. The “three bow-ties” rule should be abandoned with thin slices.", "42283751"),
  ("“Complete” and “incomplete” need the tear pattern and extent to be clear. Do not infer cause, age or repairability.", "42283751"),
 ]),
 ("Ligaments", [
  ("Complete ACL tear, direct signs: nonvisualization, discontinuity, wavy contour or abnormal orientation.", "39385973"),
  ("ACL tear, indirect signs: bone contusion of the lateral femoral condyle and posterolateral tibial plateau; Segond fracture and anterior tibial translation on radiographs.", "39385973"),
  ("Posterolateral corner: MRI, varus-stress radiographs and bilateral hip-to-ankle radiographs have diagnostic value. No useful classification exists yet.", "40414466"),
 ]),
 ("Protocol and chronic pain", [
  ("ESSR: examine three orthogonal planes with T2-weighted fluid-sensitive and T1-weighted images.", "38536461"),
  ("Chronic knee pain (ACR 2026): radiographs first. Consider subchondral insufficiency fracture, osteochondral lesion and patellofemoral maltracking as well as osteoarthritis.", "42340275"),
 ]),
])

chap("mj-ank", "關節｜踝與足 Ankle and foot", "", [
 ("Ankle ligaments and marrow edema", [
  T(["Structure", "Normal", "Injury"], [
   ["Anterior talofibular ligament", "2–3 mm", "Weakest; first to tear in inversion"],
   ["Calcaneofibular ligament", "2 mm", "Next in inversion injury; check the peroneal tendons"],
   ["Posterior tibiotalar (deep deltoid)", "6–11 mm, striated", "Eversion; loss of striation"],
   ["Tibiofibular recess fluid", "5–7 mm", "Above 12 mm: syndesmotic injury"]],
   "30662202", ""),
  ("Acute tear: blurred, wavy or interrupted fibers with edema. Chronic tear: thin or thick irregular ligament without edema.", "30662202"),
  ("Use the marrow edema pattern as a footprint of the mechanism. No dark T1 line means no complete fracture.", "32804284"),
  ("In marrow edema without trauma, consider stress injury, osteonecrosis (double line sign), enthesitis, coalition, impingement, infection and tumor.", "32804284"),
  ("Normal look-alikes: red marrow in children, vascular remnant in the calcaneus at the sinus tarsi, and artifact in the lateral malleolus.", "32804284"),
 ]),
 ("Soft-tissue mass of the foot", [
  ("Move from ultrasound to MRI if the mass is >5 cm, deep to or crossing the fascia, recurrent or not fully explained.", "31161474"),
  ("Plantar fibroma: nodule on the plantar fascia with a “fascial tail”; T2 darkens as it matures.", "31161474"),
 ]),
 ("Osteochondral lesion of the talus (2025 consensus)", [
  ("Start with weight-bearing radiographs; MRI and CT are complementary. Measure in three planes and locate the lesion on a 9-zone grid.", "42711866"),
  ("After failed conservative treatment, bone marrow stimulation suits full-thickness lesions below 10 mm in diameter and 100 mm² in area.", "42953907"),
 ]),
 ("Achilles tendon rupture (ESSKA–AFAS 2026)", [
  ("Acute complete rupture is usually a clinical diagnosis. Image when the diagnosis, level or severity is uncertain.", "43230937"),
 ]),
 ("Collapsing foot deformity", [
  ("Non-weight-bearing imaging underestimates a flexible deformity. Middle facet subluxation on weight-bearing CT is a sensitive marker of peritalar subluxation.", "43169008"),
 ]),
 ("Ligament and midfoot injury", [
  ("Lisfranc injury: use weight-bearing radiographs. Look for diastasis between the medial cuneiform and second metatarsal, a fleck sign, and a second metatarsal that no longer lines up with the middle cuneiform.", "41522288"),
  ("Syndesmotic injury makes up to 12% of ankle sprains; it is less common than lateral ligament injury but more debilitating.", "33101556"),
 ]),
 ("Chronic ankle pain (ACR 2025)", [
  ("Consider osteoarthritis, impingement, osteochondral lesion, tarsal coalition, instability, and old ligament or tendon injury.", "41817475"),
 ]),
])

chap("mj-musc", "關節｜肌肉 Muscle", "", [
 ("Muscle edema: narrow the cause", [
  T(["Pattern", "Think of"], [
   ["Focal, enlarged muscle, then a rim-enhancing collection", "Pyomyositis; several muscle groups in up to 40%"],
   ["Deep and intermuscular fascia >3 mm, fluid and gas along it", "Necrotizing fasciitis"],
   ["Several thigh or calf muscles in a diabetic patient, often bilateral", "Diabetic myonecrosis"],
   ["Diffuse, uniform or with “stipple sign” enhancement", "Rhabdomyolysis; stippling marks necrosis"],
   ["Patchy or streaky", "Viral myositis"]],
   "33169179", ""),
  ("Absent enhancement within the thick fascia was seen in 86% of necrotizing and 26% of non-necrotizing fasciitis. Imaging must not delay surgery.", "31001705"),
 ]),
 ("Reporting a sports muscle injury", [
  ("Give the muscle, proximal–middle–distal site, relation to the myoconnective junction, and tendon or aponeurosis involvement with any retraction. Tendon involvement is the worst prognostic sign.", "33026534"),
  ("Scan with sections under 4 mm and a small field of view, with a skin marker at the pain site.", "33026534"),
  ("Morel-Lavallée lesion: fusiform fluid collection between the subcutaneous fat and the deep fascia.", "31001705"),
 ]),
 ("Grading muscle injury", [
  ("Muscle injury on MRI: grade 1 is edema without fiber disruption. In adults of intermediate age the myotendinous junction is the usual site; in grade 3 report the retraction.", "30771029"),
  ("Muscle-RADS 1.0 (2026 expert proposal): categories 0–6 follow the highest injured structure, in the order muscle, deep fascia, higher-order connective tissue, tendon; suffix a, b or c = <10%, 10–49% or ≥50% of its cross-section. Categories do not equal clinical severity; reader agreement and links to outcome are untested.", "43198429"),
 ]),
 ("Prognosis in professional soccer players", [
  ("Adductor injury: intratendinous location, a large muscle gap and a proximal site predicted a longer absence. MRI should be combined with clinical and functional criteria.", "41222245"),
 ]),
 ("Sarcopenia (ACR 2026)", [
  ("DXA is usually appropriate for body composition, and thigh ultrasound may help. CT is not indicated for this alone, but muscle can be measured on scans done for other reasons.", "41817474"),
 ]),
])

chap("mj-rheum", "關節炎 Arthritis", "", [
 ("Reading: hand MRI, rheumatoid or psoriatic", [
  T(["Feature", "Rheumatoid arthritis", "Psoriatic arthritis"], [
   ["Distribution", "Row: wrist, MCP and PIP joints at the same level", "Ray: all joints of one digit; DIP joints"],
   ["Inflammation", "Mainly inside the joint", "Also around the joint, at entheses and pulleys"],
   ["Marrow edema", "Localized, near the joint surface", "Extensive; may reach the shaft"],
   ["Special pattern", "Flexor tenosynovitis around the tendon", "Dactylitis (16–49%)"]],
   "40341887", "Rheumatoid or psoriatic"),
  ("DIP disease does not exclude rheumatoid arthritis: it is reported in 12%, more often in older patients with long disease.", "40341887"),
  ("If MRI is not possible, a dual-energy CT iodine map showed inflammation with sensitivity 0.78 and specificity 0.87.", "40341887"),
 ]),
 ("Reading: sacroiliac joint mimics", [
  T(["Condition", "Clue"], [
   ["Axial spondyloarthritis", "Edema mostly in the middle of the joint; erosions in 66.7%"],
   ["Osteitis condensans ilii", "Anterior edema and sclerosis, preserved margins, often after childbirth; erosions in 7.4%"],
   ["Pregnancy-related change", "Anterior edema; erosion-like lesions in 0–19%"],
   ["Septic arthritis", "Crosses anatomic borders; periarticular muscle edema is the best clue (odds ratio 32.9)"],
   ["Normal adolescent", "Symmetric signal with sacral predominance; compare with the iliac crest apophyses"],
   ["Accessory joint", "13–19% of people; bilateral in half"]],
   "36769687", "Sacroiliac edema: what else?"),
  ("Edema alone is weak evidence: 17.2% of healthy people aged ≥30 met the definition of a positive MRI. Deep or intense edema was rare.", "36769687"),
  ("Protocol: at least four sequences — semicoronal T1, an erosion-sensitive cartilage sequence, and STIR or T2 fat-suppressed in two planes.", "36769687"),
 ]),
 ("Rheumatoid arthritis and osteoarthritis", [
  ("Rheumatoid arthritis: symmetric polyarthritis; radiographic erosions appear late, so US or MRI is used to show early synovitis.", "28105245"),
  ("Knee osteoarthritis radiograph: joint space narrowing, osteophytes, subchondral sclerosis; graded by Kellgren–Lawrence.", "37969633"),
 ]),
 ("Gout, psoriatic arthritis and spondyloarthritis", [
  ("Gout radiograph: well-defined juxta-articular erosions with sclerotic margins and overhanging edges; early disease may show only soft-tissue swelling.", "40475075"),
  ("Gout US: double contour sign, aggregates, erosions, tophi. DECT separates and color-codes urate versus calcium.", "40475075"),
  ("Psoriatic arthritis: DIP involvement, pencil-in-cup, fluffy periosteal new bone, acro-osteolysis; osteolysis and ankylosis may coexist.", "34432145"),
  ("Psoriatic spondylitis: bulky, asymmetric, sometimes skipping syndesmophytes.", "34432145"),
  ("ASAS MRI group updated the definitions of sacroiliac joint lesions in spondyloarthritis in 2019.", "31422357"),
 ]),
 ("Sacroiliac joints", [
  ("ESSR: MRI is the first choice for inflammatory sacroiliitis. Include a joint-line-specific sequence to show erosions; low-dose CT or radiographs are alternatives.", "38459347"),
  ("Structural lesions on CT (ESSR 2026): erosion, pseudo-widening, subchondral sclerosis, backfill, narrowing, bone bud and ankylosis. Fat metaplasia is excluded because CT shows it poorly.", "42809116"),
  ("In routine MRI reports, only 24% stated whether the scan was overall indicative of spondyloarthritis. Erosions were mentioned in 48%.", "41407432"),
 ]),
 ("CPPD", [
  ("Chondrocalcinosis: punctate and linear densities, typically in the triangular fibrocartilage, pubic symphysis and knee menisci.", "25761927"),
  ("Radiographs detect only about 40% of clinically important CPPD.", "25761927"),
  ("Compared with osteoarthritis, it more often affects the glenohumeral joint, wrist and second and third MCP joints, with large subchondral cysts.", "25761927"),
 ]),
 ("CPPD names (G-CAN 2026)", [
  ("Use “CPPD on imaging” for all modalities and “chondrocalcinosis” only for radiographs. Clinical forms are acute and chronic CPP crystal arthritis, crowned dens syndrome, and osteoarthritis with CPPD.", "42264993"),
 ]),
 ("Giant cell arteritis", [
  ("French recommendations 2026: image early, with Doppler ultrasound first. FDG PET, MRI and CT are alternatives; imaging is not routine for follow-up.", "42107587"),
 ]),
])

chap("mb-bone", "腫瘤｜骨腫瘤 Bone tumors", "", [
 ("What MRI adds, and staging", [
  ("Always review radiographs first. Use T1 for marrow extent, and fat-suppressed T2 or STIR for soft tissue; contrast separates cystic from solid T2-bright lesions.", "25005774"),
  ("Image the whole bone: skip metastases occur in under 5% of osteosarcomas but raise the stage. Size is split at 8 cm.", "25005774"),
  ("Report the distance to a landmark, and joint, muscle, vessel and nerve involvement.", "25005774"),
  ("Osteochondroma cap is usually up to 1 cm in adults; it can reach 3 cm during growth.", "25005774"),
  ("Response: necrotic tumor gains high ADC. After surgery, low T2 signal generally argues against recurrence.", "25005774"),
  ("Fibrous dysplasia: ground glass, thick sclerotic “rind”, shepherd’s crook femur. MRI is variable and often enhances, so rely on CT or radiographs; growth or a soft-tissue mass suggests transformation.", "30484079"),
 ]),
 ("Bone tumors on radiographs", [
  ("Radiography is still the key first test. Assess age, location, margin and zone of transition, periosteal reaction, mineralization, size and number, soft-tissue component.", "31316240 | 18223119"),
  T(["Lodwick–Madewell", "Margin", "Meaning and examples"], [
   ["IA", "Geographic, well defined, sclerotic border", "Least aggressive"],
   ["IB", "Geographic, well defined, no sclerotic rim", "Usually benign: GCT, enchondroma, ABC; can be low-grade malignancy or myeloma"],
   ["IC", "Geographic, ill defined, wide zone of transition", "Mostly malignant; also aggressive GCT"],
   ["II", "Moth-eaten", "Mostly aggressive; also osteomyelitis"],
   ["III", "Permeative", "Most aggressive: Ewing sarcoma, osteosarcoma, lymphoma, metastases"]],
   "39718620", ""),
  ("Modified grading: grade I 94% benign; grade II about even; grade III 81% malignant.", "27070373"),
  ("Lodwick pitfalls: total cortical penetration is at least IC; moth-eaten margin >1 cm is II; any permeative part is III; expanded shell >1 cm is IB even with a sclerotic rim.", "34302499"),
  T(["Site in long bone", "Typical lesions"], [
   ["Epiphysis", "Chondroblastoma (before physeal closure), GCT (extends to subchondral bone after closure), Brodie abscess, geode; >40 years: clear cell chondrosarcoma"],
   ["Metaphysis", "Most bone tumors: osteosarcoma, osteochondroma, chondrosarcoma, simple bone cyst"],
   ["Diaphysis", "Ewing sarcoma, eosinophilic granuloma, fibrous dysplasia, adamantinoma (80–85% in tibia), osteoid osteoma"]],
   "39718620", ""),
  T(["Periosteal reaction", "Pattern", "Suggests"], [
   ["Nonaggressive", "Thin, solid, thick irregular, septated, shell", "Slow process, e.g. osteoid osteoma, chronic osteomyelitis"],
   ["Aggressive", "Onion-skin, hair-on-end, sunburst, Codman triangle, disorganized", "Ewing sarcoma, osteosarcoma; infection possible"]],
   "39718620", "With mixed patterns, judge by the most aggressive one"),
  ("Age: a benign tumor first diagnosed after 40 is rare. Ewing sarcoma favors long-bone diaphysis in the immature skeleton and flat bones after age 20.", "39718620"),
  ("Fibrous dysplasia: ground-glass density. Chondroid lesion: chondrosarcoma more likely in the pelvis, enchondroma in hands and feet.", "39718620"),
  ("ACR Bone-RADS (radiographs; separate from the SSR system): malignancy 0–1.2% in category 1, 4.0–9.0% in 2, 18.2–30.3% in 3, 77.7–83.3% in 4, in one single-center validation of osteolytic tumors.", "39894855"),
 ]),
 ("ACR Bone-RADS in practice", [
  ("In a 2026 multicenter study, malignancy rates for categories 1–4 were 9.4%, 25.4%, 46.7% and 79.7%. Early-career readers gained most; overall AUC did not change.", "42575399"),
  ("Four bone RADS now coexist (BTI-RADS, OT-RADS, SSR and ACR Bone-RADS). All are sensitive for malignancy, but there is no unified system.", "41888871"),
 ]),
 ("SSR Bone-RADS and incidental lesions", [
  T(["Bone-RADS (SSR)", "Recommendation"], [
   ["1", "Leave alone (e.g. enostosis, nonossifying fibroma)"],
   ["2", "Different imaging modality"],
   ["3", "Follow-up imaging"],
   ["4", "Biopsy and/or oncologic referral"]],
   "35344076", "Incidental solitary bone lesion on CT or MRI in adults"),
  ("Chemical shift MRI: >20% signal drop on opposed phase favors benign; ≤20% is indeterminate.", "35344076"),
  ("Intralesional fat: about −120 to −30 HU. With fluid–fluid levels use the T2-hyperintense algorithm, since hemorrhage can mask tumor.", "35344076"),
  ("Bone-RADS 3: follow up at 6-, 6- and 12-month intervals, 2 years in total.", "35344076"),
 ]),
 ("Next test and specific tumors", [
  ("ACR 2024: radiographs first. MRI or CT is the next step for an indeterminate or aggressive lesion.", "40409893"),
  ("Atypical cartilaginous tumor (Italian consensus 2026): biopsy only if imaging is aggressive or equivocal. Active surveillance suits selected patients; curettage is the preferred surgery.", "42103040"),
  ("Osteosarcoma and Ewing sarcoma (European guideline 2026): evidence does not settle the best test for bone metastases or the ideal follow-up interval.", "42372754"),
 ]),
])

chap("mb-soft", "腫瘤｜軟組織腫瘤 Soft-tissue tumors", "", [
 ("Signs that suggest malignancy", [
  ("More likely malignant: >5 cm, deep, heterogeneous, necrotic or hemorrhagic, irregular margin, surrounding edema, invasion, early uneven enhancement.", "31161474"),
  ("Fatty mass: septa >2 mm, enhancing nodules or less than 75% fat raises concern for liposarcoma.", "31161474"),
  T(["Sign", "Suggests"], [
   ["T2 target sign", "Nerve sheath tumor, mostly neurofibroma"],
   ["Target sign on high-b DWI and ADC", "Benign nerve sheath tumor"],
   ["Uniformly dark, attached to a tendon", "Tenosynovial giant cell tumor"],
   ["Fascial tail with dark T2 bands", "Fibromatosis"],
   ["Cyst-like mass in an unusual place", "Give contrast: synovial or myxoid sarcoma"]],
   "31161474", ""),
 ]),
 ("Soft-tissue calcification on radiographs", [
  T(["Pattern", "Think of"], [
   ["Cloudy, amorphous, no trabeculae", "Hydroxyapatite (calcific tendinopathy)"],
   ["Ring and arc", "Cartilage: synovial chondromatosis"],
   ["Round with a lucent center", "Phlebolith: venous malformation"],
   ["Peripheral, zonal, maturing", "Myositis ossificans"],
   ["Central in a mass", "Extraskeletal osteosarcoma or chondrosarcoma"],
   ["Sheet-like along muscle", "Dermatomyositis"],
   ["Cigar-shaped", "Cysticercosis"]],
   "29882050", ""),
  ("Get a radiograph with every MRI: calcific tendinitis in resorption can imitate infection or tumor, including erosion of bone.", "29882050"),
 ]),
 ("Soft Tissue-RADS", [
  ("The ACR lists it as a work in progress. It has seven MRI categories (0–6), with flowcharts for fatty, cyst-like and indeterminate solid masses.", "41296918 | 41296918 41862709"),
  ("In a validation by fellowship-trained readers, agreement was good (κ = 0.79) and accuracy was 82%, against 61% for free-text diagnosis.", "42834164"),
 ]),
 ("Fatty tumors", [
  ("Fatty tumor suspicious for atypical lipomatous tumor (ESSR 2024): >11 cm, deep, septa >2 mm, septal enhancement or nodules.", "39030374"),
 ]),
 ("Staging (ESSR 2024)", [
  ("Chest CT for all high-grade sarcomas. Whole-body MRI is preferred for bone metastases.", "39030374"),
  ("Screen for brain metastases in alveolar soft part sarcoma, clear cell sarcoma and angiosarcoma.", "39030374"),
 ]),
 ("Follow-up (ESSR 2024)", [
  T(["Grade", "Years 1–3", "Years 4–5", "Years 6–10"], [
   ["High", "Every 3–4 months", "Every 6 months", "Yearly"],
   ["Low", "Every 6 months", "Yearly", "Yearly"]],
   "39694887", "Baseline scan no earlier than 3 months after treatment; MRI locally, chest CT for metastases"),
 ]),
 ("Initial imaging (ACR 2022)", [
  ("Image any soft-tissue mass that cannot be confirmed clinically as benign.", "37236746"),
 ]),
])

chap("mb-marrow", "腫瘤｜骨轉移、骨髓瘤與骨髓 Metastasis, myeloma and marrow", "", [
 ("Reading: benign or malignant marrow", [
  ("Start with T1. Normal red marrow is brighter than disc or muscle; marrow darker than disc needs an explanation and blood tests.", "39544475|29350635"),
  T(["Sign", "Favors benign", "Favors malignant"], [
   ["Center of the lesion", "Fat (bull’s-eye sign): specificity 99.5%", "—"],
   ["T2 or STIR rim", "—", "Bright halo: specificity 99.5% for metastasis"],
   ["In/out-of-phase signal loss", ">20%", "<20%"],
   ["Out/in-phase signal ratio", "<0.8", ">0.8"]],
   "39544475", "Marrow signs"),
  ("Vertebral collapse: ADC is typically 1.2–2.0 × 10⁻³ mm²/s in osteoporotic fracture and 0.7–1.3 in malignant fracture. The ranges overlap.", "29350635"),
  ("ADC also overlaps between infection and tumor. Sclerotic metastases are dark on DWI and can be missed there.", "39544475"),
  T(["Diffuse low T1 marrow", "Clue"], [
   ["Red marrow reconversion", "Subcutaneous fat stays normal; fat suppression works as expected"],
   ["Serous atrophy", "Subcutaneous fat is also abnormal; starts in the distal limbs; no enhancement; cachexia"],
   ["Tumor", "Often focal, rounded and axial; subcutaneous fat is normal"]],
   "40537517", "Diffuse dark marrow"),
  ("Serous atrophy is easily mistaken for failed fat suppression: 23% had unnecessary repeat imaging. Bands of alternating signal suggest true fat-suppression failure; add STIR.", "40537517"),
  ("Look for stress fractures in serous atrophy: 47% had one.", "40537517"),
  ("Hemangioma: bright on T1 and T2 with thick trabeculae. Aggressive ones can be dark on T1 and involve the whole body, so CT helps.", "29350635"),
  T(["Modic type", "T1", "T2"], [
   ["1", "Dark", "Bright"],
   ["2", "Bright", "Isointense or slightly bright"],
   ["3", "Dark", "Dark"]],
   "29350635", "Endplate change"),
 ]),
 ("Bone metastasis", [
  ("Radiographs need more than 50–70% bone destruction to show a lesion reliably.", "26339464"),
  ("Kidney, thyroid and lung metastases are mainly lytic; prostate metastases are usually sclerotic.", "26339464"),
  ("Reported sensitivity and specificity: MRI 95% and 90%; bone scintigraphy 78% and 48%; CT 74% and 56%.", "26339464"),
 ]),
 ("Marrow MRI (ESSR 2026)", [
  ("Prefer MRI to radiographs, bone scan or CT for suspected bone metastasis or myeloma.", "41663831"),
  ("Core sequences: T1 or Dixon fat-only, T2 Dixon, and DWI with two b-values such as 50 and 800–1000 s/mm².", "41663831"),
  ("Marrow-replacing lesions are darker than disc and muscle on T1. ADC is typically 0.7–1.2 × 10⁻³ mm²/s, against 0.2–0.65 in normal marrow.", "41663831"),
  ("Rising ADC and fat fraction suggest response; falling values suggest progression.", "41663831"),
 ]),
 ("Myeloma", [
  ("Multiple myeloma: MRI is the most sensitive for initial staging; FDG PET/CT can monitor treatment. Whole-body low-dose CT is replacing radiographs at some centers.", "25035830"),
  ("Asian Myeloma Network: skeletal survey is no longer recommended. Whole-body low-dose CT is the minimum, with whole-body MRI or PET/CT if it is negative or inconclusive.", "40535453"),
  ("Residual disease on whole-body MRI (MY-RADS RAC ≥2) after transplant shortened progression-free survival to 24 months, from 42 months.", "40675973"),
  ("Solitary plasmacytoma: exclude myeloma with advanced imaging and sensitive marrow tests. About 50% progress within 5 years.", "42485589"),
 ]),
 ("Bone scintigraphy", [
  ("Delayed images are acquired 2–4 h after injection. More or hotter lesions within 6 months of a prior scan may be flare rather than progression.", "27262701"),
  ("Superscan: diffuse intense skeletal uptake with faint kidneys. Causes: diffuse osteoblastic metastases (prostate, breast) and metabolic bone disease such as renal osteodystrophy or hyperparathyroidism.", "39410633"),
 ]),
])

chap("mb-inf", "感染｜骨、關節與軟組織 Infection", "", [
 ("Charcot foot on MRI", [
  ("Early Charcot: normal radiograph with marrow and soft-tissue edema. Use a large field of view covering the whole foot; contrast only if infection is suspected.", "31385060"),
  ("Charcot affects joints, mostly the midfoot. Osteomyelitis usually spreads from a skin ulcer or sinus tract, often at the cuboid, with replaced T1 fat.", "31385060"),
  ("“Ghost sign”: bone outlines vanish on T1 and return after contrast, suggesting osteomyelitis in a Charcot foot; its accuracy has not been tested.", "31385060"),
  ("If MRI shows no sign of osteomyelitis, it is very unlikely (negative predictive value 98%).", "31385060"),
  ("On weight-bearing radiographs, follow the Meary angle, cuboid height and calcaneal pitch.", "31385060"),
 ]),
 ("Osteomyelitis", [
  ("Osteomyelitis: up to 80% of radiographs are normal in the first two weeks.", "W_om"),
  ("Earliest MRI change is marrow edema, visible 1–2 days after onset; a normal MRI practically excludes osteomyelitis.", "W_om"),
  ("Sequestrum: necrotic bone fragment. Involucrum: surrounding new bone. Cloaca: cortical opening draining pus.", "W_om"),
  ("Hematogenous osteomyelitis: metaphysis of long bones in children; can cross the physis to the epiphysis before 18 months; mostly spine in adults.", "W_om"),
  ("Charcot joint: several periarticular bones. Osteomyelitis: usually one weight-bearing bone with adjacent soft-tissue inflammation.", "W_om"),
 ]),
 ("Diabetic foot: Charcot or osteomyelitis", [
  T(["Finding", "Charcot", "Osteomyelitis"], [
   ["Marrow edema", "Periarticular, subchondral", "Extensive, throughout the medullary bone"],
   ["Cortex", "Preserved", "Eroded"],
   ["Sinus tract or abscess", "Absent", "Present"],
   ["Subcutaneous fat signal", "Normal", "Absent"],
   ["Ghost sign", "Absent", "Present"],
   ["Subchondral cysts, intra-articular bodies", "Present", "Disappear on follow-up"]],
   "24273635", "MRI differences"),
  ("Charcot typically involves the midfoot; tarsometatarsal collapse leads to a rocker-bottom deformity.", "24273635"),
  ("Radiographs have <50% sensitivity and specificity for early Charcot change. MRI is the method of choice.", "24273635 | 38532027"),
  ("Infection on top of Charcot foot: white blood cell scintigraphy may be more accurate than FDG PET/CT.", "38532027"),
 ]),
 ("Diabetic foot pathway (ACR 2025)", [
  ("Radiographs first. MRI is the usual next test if they are negative or indeterminate, or positive with treatment planning needed.", "41193054"),
 ]),
 ("Soft tissue and prosthetic infection", [
  ("Necrotizing fasciitis: thick (>3 mm) fluid-bright deep fascia on fat-suppressed T2WI or STIR; enhancement is variable.", "24288403"),
  ("Shoulder prosthesis infection (ICM 2025): humeral loosening, ESR and CRP support the diagnosis. Send five intraoperative tissue samples. Routine MRI, CT, bone scintigraphy, SPECT or PET was not supported.", "42988206"),
 ]),
])

chap("mb-met", "代謝｜骨密度與代謝性骨病 Bone density and metabolic bone disease", "", [
 ("Reading: do not miss the vertebral fracture", [
  T(["Grade", "Height loss"], [
   ["1 mild", "About 20–25%"],
   ["2 moderate", "25–40%"],
   ["3 severe", "40% or more"]],
   "35707752", "Semiquantitative grading"),
  ("Look at the spine on every study: lateral chest radiograph, CT scout and sagittal reformats, and MRI localizer. CT scout views had sensitivity 98.7% and specificity 99.7%.", "35707752"),
  ("Write “vertebral fracture” with its grade in the conclusion. Terms such as wedging or endplate concavity may not be understood as osteoporotic fracture.", "35707752"),
  ("On lateral chest radiographs, 41% of radiologists who saw a fracture left it out of the summary.", "35707752"),
  ("Benign fracture: linear low T1 signal. STIR helps separate it from a malignant fracture.", "35707752"),
  ("DXA can be falsely high with osteophytes, spinal deformity and aortic calcification. Quantitative CT fracture risk: 110–80 mg/cm³ mild, 80–50 moderate, <50 severe.", "29350648"),
 ]),
 ("Reading: radiographic clues to metabolic disease", [
  T(["Disease", "Clues"], [
   ["Primary hyperparathyroidism", "Subperiosteal resorption, salt-and-pepper skull, brown tumor, chondrocalcinosis"],
   ["Osteomalacia", "Fuzzy bone density; pseudofractures of the pelvis, scapula and ribs"],
   ["Rickets", "Wide physes, splayed irregular metaphyses, bowing"],
   ["Renal osteodystrophy", "Mix of hyperparathyroidism, osteomalacia and osteoporosis"]],
   "28685007", "Radiographic signs"),
  ("Subchondral resorption at the sacroiliac joint can mimic sacroiliitis. Hand radiographs are sensitive for subperiosteal resorption.", "28685007"),
 ]),
 ("Bone densitometry (ISCD 2023)", [
  ("Osteoporosis: T-score ≤ −2.5 at the lumbar spine, total hip or femoral neck, in postmenopausal women and men aged ≥50 years.", "W_iscd"),
  ("Premenopausal women and men <50 years: use the Z-score. A Z-score ≤ −2.0 is below the expected range for age.", "W_iscd"),
  ("Measure PA spine and hip in all patients. Use the 33% radius if spine or hip cannot be assessed, in hyperparathyroidism, or above the table weight limit.", "W_iscd"),
  ("Spine: use L1–L4 and exclude vertebrae with structural change or artifact, or a T-score more than 1.0 different from its neighbors. At least two vertebrae are needed.", "W_iscd"),
  ("Hip: use the lower of femoral neck and total hip. Do not use Ward’s area or the trochanter.", "W_iscd"),
  ("Follow-up: report a change only if it exceeds the facility’s own least significant change.", "W_iscd"),
 ]),
 ("Vertebral fracture assessment", [
  ("Ideally add it to every DXA. If access is limited, prioritize a T-score below −1.0 with steroid use, prior vertebral fracture, height loss or advanced age.", "41338753"),
 ]),
 ("Opportunistic CT and AI", [
  T(["Vertebral density on low-dose CT", "Two-year vertebral fracture"], [
   ["≥120 mg/cm³", "0.9%"],
   ["80 to <120 mg/cm³", "2.0%"],
   ["<80 mg/cm³", "5.9%"]],
   "42937536", "NLST participants aged 55–74 with heavy smoking"),
  ("Asia-Pacific consensus 2026: AI is an adjunct for opportunistic screening, not a diagnostic test.", "42142131"),
 ]),
 ("Atypical femoral fracture", [
  ("Asian consensus 2025: image the full femur in high-risk patients. Incomplete fractures are treated conservatively or with prophylactic fixation.", "41498101"),
 ]),
 ("Metabolic bone disease", [
  ("Hyperparathyroidism: hand radiographs are sensitive for subperiosteal resorption. Renal osteodystrophy: rugger-jersey spine.", "28685007"),
  ("Osteomalacia: pseudofractures of pelvis, scapula and ribs. Rickets: wide physis with irregular, splayed metaphysis.", "28685007"),
 ]),
 ("Paget disease of bone", [
  ("Common sites: pelvis, spine, femur, tibia and skull.", "30803025"),
  ("Radiographs: osteolytic areas, cortical and trabecular thickening, loss of corticomedullary distinction, sclerosis, bone expansion and deformity.", "30803025"),
  ("Use bone scintigraphy plus targeted radiographs to define extent. Use CT or MRI for complications such as basilar invagination, spinal stenosis and osteosarcoma (about 0.3%).", "30803025"),
 ]),
])

chap("mb-onec", "骨壞死與壓力性骨傷 Osteonecrosis and stress injury", "", [
 ("Stress fracture: test and look-alikes", [
  ("Early radiographs are under 50% sensitive. Go to MRI; use bone scintigraphy only if MRI is not possible.", "25448537"),
  T(["Site", "Key point"], [
   ["Medial femoral neck", "Typical site; perpendicular to the stress lines"],
   ["Anterior tibial cortex", "Tension side: slow to heal, may complete"],
   ["Posteromedial tibia", "Compression side: usually heals with rest"],
   ["Sacrum", "Vertical alar lines, sometimes an H shape"],
   ["Pubic rami", "Can be lytic and mimic tumor"],
   ["Subtrochanteric lateral femur", "Atypical fracture: image the other side; bilateral in 28%"]],
   "25448537", ""),
  ("Fracture or metastasis: insufficiency fracture is usually not restricted on DWI; metastasis often is.", "25448537"),
 ]),
 ("Osteonecrosis and stress injury", [
  T(["ARCO 2019", "Definition"], [
   ["I", "Normal radiograph; low-signal band on T1 MRI"],
   ["II", "Radiograph and MRI both abnormal"],
   ["IIIA", "Subchondral fracture; femoral head depression ≤2 mm"],
   ["IIIB", "Depression >2 mm"],
   ["IV", "Osteoarthritis on radiograph"]],
   "34155839", ""),
  ("“Spontaneous osteonecrosis of the knee” is mostly subchondral insufficiency fracture; systemic osteonecrosis has a well-defined geographic low-signal border.", "37782395"),
  ("Prognosis of subchondral insufficiency fracture relates to meniscal root tear, extrusion and extent of necrosis.", "37782395"),
  ("Tibial stress injury progresses from periosteal edema to marrow involvement to cortical fracture; MRI grades it better than bone scan.", "7573660"),
 ]),
 ("Bone marrow edema syndrome (2026 Delphi)", [
  ("All three are needed: spontaneous pain in the hip, knee, ankle or foot; marrow edema on MRI; and no other explanation.", "43228175"),
 ]),
 ("Stress fracture (ACR 2024)", [
  ("Start with radiographs; MRI finds occult fractures. Early diagnosis matters most at the femoral neck, where an incomplete fracture may become complete.", "39488356"),
 ]),
])

chap("mt-fx", "外傷｜骨折 Fractures", "", [
 ("Reading: pelvic ring fracture on CT", [
  ("First separate a ring fracture from an acetabular or avulsion fracture. Then name the force direction.", "35204475"),
  T(["Force (share)", "Look for", "Associated injury"], [
   ["Lateral compression (50–70%)", "Sacral compression on the impact side and transverse pubic ramus fractures", "Bladder rupture, sacral nerve injury"],
   ["Anteroposterior (20–30%)", "Open book: symphysis gap >1 cm", "Pelvic ligament injury, instability above 2.5 cm"],
   ["Vertical shear (14%)", "Hemipelvis shifted upward; L5 transverse process avulsion", "Iliolumbar ligament rupture"]],
   "35204475", "Young–Burgess"),
  T(["Anteroposterior grade", "Symphysis", "Sacroiliac joint"], [
   ["1", "<2.5 cm", "—"],
   ["2", ">2.5 cm", "Anterior widening"],
   ["3", ">2.5 cm", "Anterior and posterior widening"]],
   "35204475", "Open-book grades"),
  ("Sacral fracture reaching the central canal (Denis zone III): neurologic injury in 56%.", "35204475"),
  ("Bleeding is venous in 80–90% and arterial in 10–20%. Use multiphasic CT to tell them apart, because treatment differs.", "35204475"),
  ("Extraperitoneal bladder rupture is the common type (80–90%). CT cystography shows contrast in the perivesical space.", "35204475"),
  ("FAST ultrasound has low sensitivity for retroperitoneal hemorrhage.", "35204475"),
 ]),
 ("Pelvis and hip", [
  ("Pelvic ring fractures (Young–Burgess): lateral compression 50–70%, anteroposterior compression 20–30%, vertical shear about 14%.", "35204475"),
  ("Arterial pelvic bleeding: aorta-dense extravasation that enlarges on later phases. A CT blush has 80–90% sensitivity; early embolization has high success.", "35204475 | 30225676"),
  T(["Garden type", "Femoral neck fracture on AP view"], [
   ["I", "Incomplete or valgus-impacted"],
   ["II", "Complete, nondisplaced"],
   ["III", "Complete, partially displaced"],
   ["IV", "Complete, fully displaced"]],
   "32244621 35078436", "Garden classification"),
 ]),
 ("Ankle", [
  T(["Weber type", "Fibular fracture level", "Main Lauge-Hansen pattern"], [
   ["A", "Below the syndesmosis", "Supination-adduction"],
   ["B", "At the syndesmosis", "Supination-external rotation, some pronation-abduction"],
   ["C", "Above the syndesmosis", "Pronation-external rotation, some pronation-abduction"]],
   "32376947", "Danis-Weber classification"),
  ("Easily missed at the ankle: posterior malleolar, high fibular and Tillaux fractures.", "32376947"),
  ("Maisonneuve fracture: proximal fibular fracture, AO type C3.", "29367914"),
 ]),
 ("Calcaneal and tibial plateau fractures", [
  ("Calcaneus: 60% of tarsal fractures. Measure Böhler’s and Gissane’s angles on the lateral radiograph.", "29350643"),
  ("Sanders classification uses coronal CT: types I–IV by the number and position of fracture lines through the posterior facet.", "29350643"),
  ("Tibial plateau: Schatzker classification does not identify posterior column injury; a CT-based four-quadrant classification has been proposed for this.", "36039049"),
 ]),
 ("Proximal humerus", [
  ("Neer classification uses four segments: head, greater tuberosity, lesser tuberosity and shaft.", "39640099"),
  ("A segment counts as displaced when separated by >1 cm or angulated by >45°. The number of parts depends on displacement, not on the number of fracture lines.", "39640099"),
  ("Axillary nerve injury is common.", "39640099"),
  ("Features that guide management: dislocation, head split, fracture parts, translation, displacement, bone quality, impaction and angulation (2025 Delphi).", "41299555"),
 ]),
 ("Delayed healing (ACR 2026)", [
  ("Diagnosis combines time, clinical and imaging criteria. The FDA requires at least 9 months from injury before calling nonunion.", "43142325"),
 ]),
 ("Low-yield radiographs", [
  ("A 2026 Delphi study endorsed by six societies covers 12 sites, including rib, sacrum, coccyx, nasal bone, sinuses and skull.", "42153836"),
 ]),
])

chap("mt-arth", "術後｜人工關節 Arthroplasty", "", [
 ("Reading a hip prosthesis", [
  T(["Finding on radiograph", "Meaning"], [
   ["Lucency <2 mm with a thin sclerotic line", "Usually stable fibrous fixation"],
   ["Lucency >2 mm or widening over time", "Loosening, osteolysis or infection"],
   ["Head off-center in the cup", "Polyethylene wear"],
   ["Cup inclination or version off", "Dislocation risk"],
   ["Leg length difference", "Up to 1 cm is well tolerated"]],
   "26487647", "Describe the stem by Gruen zones; always compare with earlier films"),
  ("Periprosthetic femoral fracture (Vancouver): A trochanteric; B around the stem (B1 stable, B2 loose, B3 loose with bone loss); C well below it.", "26487647"),
  T(["MRI finding", "Suggests"], [
   ["T2-dark lobular mass with a dark rim", "Metallosis"],
   ["Bright effusion, dark thick synovium, bone resorption", "Particle disease"],
   ["Lamellated bright synovitis", "Infection: specificity 97.5%, sensitivity 26%"],
   ["Sinus tract, bone edema, enlarged nodes", "Infection"]],
   "38900339", ""),
 ]),
 ("Shoulder prosthesis", [
  ("Reverse prosthesis: check for anterosuperior dislocation, notching of the lower scapular border, and acromion or scapular spine fracture.", "31591664"),
  ("Anatomic total prosthesis: glenoid loosening is the commonest problem. Lucent lines under 1.5 mm or incomplete lines are common and often silent.", "31591664"),
  ("Less than 5 mm between humeral head and acromion suggests a supraspinatus tear.", "31591664"),
 ]),
 ("Joint replacement", [
  ("Loosening: lucency >2 mm around the implant or progressive lucency. Compare serial radiographs; stable lucency can be normal.", "34777990"),
  ("Infection: radiographs change late. Fluid collection, synovitis and sinus tract are more sensitive and specific CT signs than bone changes; lamellated hyperintense synovitis is specific on MRI.", "34777990"),
  ("Particle disease: wear debris causes synovitis and geographic osteolysis; MRI is most sensitive.", "34777990"),
  ("MRI near metal: use fast spin echo and STIR or Dixon, avoid gradient echo; SEMAC and MAVRIC reduce artifact but take longer.", "34777990"),
 ]),
 ("Hip and knee", [
  T(["Question after total hip", "Test after radiographs"], [
   ["Acute injury", "Non-contrast CT"],
   ["Infection", "Aspiration, MRI, or white cell with sulfur colloid scan"],
   ["Loosening, wear, osteolysis", "Non-contrast CT or MRI"],
   ["Metal debris reaction", "Non-contrast MRI"],
   ["Trochanteric pain", "Ultrasound or MRI"]],
   "38040462", "ACR 2023"),
  ("Aseptic loosening: exclude infection first. Look for progressive radiolucency, osteolysis, migration and broken screws; use serial radiographs or CT if unsure (2026 Delphi).", "42219167"),
 ]),
 ("Contrast in musculoskeletal MRI (SSR 2023)", [
  ("Recommended for bone and soft-tissue lesions and early inflammatory arthritis; in infection, reserve it for chronic or complex cases. Not recommended for sports injury, implants, routine neurography or spine, but helpful in complex and postoperative cases.", "37300709"),
 ]),
])

chap("mt-inj", "介入｜注射、栓塞與消融 Injection, embolization and ablation", "", [
 ("Reading: biopsy planning and post-injection imaging", [
  ("Biopsy the lytic part when a lesion is mixed. Accuracy is lower in sclerotic bone.", "35912278"),
  ("Choose the shortest path through normal bone, away from vessels and nerves, and along a track that later surgery can resect.", "35912278"),
  ("Accuracy: 77–94% for bone lesions and 76–97% for core biopsy of soft-tissue tumors. Seeding along the track is rare (<0.01%).", "35912278"),
  ("Safe values for biopsy: INR <1.5 and platelets >50,000.", "35912278"),
  T(["After a joint injection", "Think of"], [
   ["Pain in the first days", "Post-injection pain: the most common complication (up to 58% of recorded complications)"],
   ["Large effusion, synovitis, marrow and soft-tissue edema", "Septic arthritis; aspirate"],
   ["Similar picture, less destructive", "Sterile chemical synovitis or acute CPPD arthritis; imaging may not separate them from infection"],
   ["Rapid joint destruction", "Accelerated arthropathy after steroid"],
   ["New acute pain in a weight-bearing joint", "Subchondral insufficiency fracture; may be occult on radiographs"]],
   "35622087", "Post-injection MRI"),
 ]),
 ("Steroid injection (ASRA guideline)", [
  ("Ultrasound guidance improves accuracy and reduces procedural pain. Relief lasts from a few weeks to a few months.", "40015722"),
  T(["Site", "Triamcinolone dose"], [
   ["Shoulder joint or subacromial bursa", "20 mg is as effective as 40 mg"],
   ["Hip", "40 mg is commonly used"],
   ["Knee", "40 mg is as effective as 80 mg"]],
   "40015722", ""),
 ]),
 ("Genicular artery embolization", [
  ("In a sham-controlled trial of 58 patients with mild to moderate osteoarthritis, pain and synovitis did not differ at 12 months. Pain fell equally in both groups, which suggests a placebo effect.", "42009866"),
  ("Pooled uncontrolled and mixed data show pain falling by about 4 points on a 10-point scale through 12 months. Heterogeneity was high, and sham data make the true effect uncertain.", "42573777"),
  ("Expert consensus: consider it after ≥3 months of failed conservative treatment. Contrast-enhanced MRI is optional.", "42487072"),
 ]),
 ("Bone tumors and metastases", [
  ("Osteoid osteoma: radiofrequency ablation success rate is 91.7–96.9%. CT shows the nidus better than MRI.", "35348870"),
  ("Oligometastatic bone disease: ablate fewer than 3–5 lesions, each <3 cm.", "35348870"),
  ("Weight-bearing bone: combine ablation with consolidation because of the fracture risk. Spinal lesions near the epidural space: use hydrodissection and thermal monitoring.", "35348870"),
  ("Percutaneous bone consolidation can treat osteoporotic and pathological fractures of the pelvic ring and long bones (ESSR 2025).", "40050453"),
  ("MR-guided focused ultrasound is an effective alternative for painful bone metastases (Chinese consensus 2026).", "41945277"),
 ]),
])

chap("mt-ai", "技術｜骨骼肌肉 AI Musculoskeletal AI", "", [
 ("Reading with AI: where it helps", [
  ("Use AI as a second pair of eyes. The radiologist still makes the diagnosis.", "41357265"),
  T(["Use", "What it offers"], [
   ["MRI reconstruction", "Scan time reduced by up to 53% without loss of diagnostic quality"],
   ["Fracture and meniscal tear detection", "Support for sensitivity and less variation between readers"],
   ["Opportunistic screening", "Osteoporosis found on CT or radiographs done for other reasons"],
   ["Large language models", "Draft impressions and patient-friendly reports"]],
   "41357265", "Practical uses"),
  ("Triage tools can bring urgent cases forward. Liability and local rules still need to be clear before use.", "41357265"),
 ]),
 ("Fracture detection", [
  T(["Study", "Sensitivity"], [
   ["Femoral neck, radiograph-negative or indeterminate", "AI 94.7%; radiologists 86.2%; emergency physicians 68.8%"],
   ["Children, limb fractures (meta-analysis)", "92%, with specificity 90%"]],
   "42708850 41863613", ""),
  ("Across three European hospitals, AI raised reader sensitivity by 11 percentage points without loss of specificity.", "42610815"),
 ]),
 ("Bone tumors", [
  ("A radiograph model combining image, clinical and RADS features outperformed radiologists and Bone-RADS in external testing. AI help raised the mean reader AUC by 0.07.", "42517768"),
 ]),
 ("What radiologists want (SSR 2026)", [
  ("Workflow and reporting tools ranked above disease detection; automatic retrieval of comparison studies came first.", "43073385"),
 ]),
])

chap("mt-ped", "兒童骨骼肌肉 Pediatric musculoskeletal", "", [
 ("Reading: bone and joint infection in children", [
  T(["Finding", "Meaning"], [
   ["Metaphyseal or metaphyseal-equivalent edema", "Typical site of hematogenous osteomyelitis; include the triradiate cartilage, ischiopubic synchondrosis and sacroiliac joints"],
   ["Rim enhancement with restricted diffusion", "Abscess; phlegmon and cellulitis lack this pattern"],
   ["Deep fascia ≥3 mm, no enhancement, ≥3 compartments", "Suspect necrotizing fasciitis"],
   ["Patchy, streaky muscle signal", "Viral myositis rather than pyomyositis"]],
   "41838106", "Infection signs"),
  T(["Hip", "Transient synovitis", "Septic arthritis"], [
   ["Other hip", "Often a silent effusion", "Almost always one side only"],
   ["Bone marrow", "Normal", "Signal change or erosion"],
   ["Soft tissue", "Less often abnormal", "More often abnormal signal and enhancement"]],
   "41838106", "Irritable hip"),
  ("Both show synovial thickening and enhancement, and MRI cannot exclude a septic joint. CRP ≥20 mg/L is the strongest predictor of septic arthritis; aspirate when in doubt.", "41838106"),
  ("If contrast cannot be given, include DWI.", "41838106"),
  ("Infection mimics: chronic nonbacterial osteomyelitis (multifocal, symmetric), leukemia (diffuse, confluent, no soft-tissue change), metastasis (enhancing mass).", "41838106"),
 ]),
 ("Reading: when ultrasound can replace radiographs", [
  T(["Site", "Ultrasound"], [
   ["Distal forearm", "Sensitivity 94–96%, specificity 92–97%"],
   ["Unclear site", "Sensitivity 93.2%, specificity 99.5% in 653 children"],
   ["Elbow", "No joint effusion: further radiographs can be avoided in up to 48%"]],
   "36766642", "Fracture ultrasound"),
  ("Do not radiograph the other side for routine comparison. Never skip the second plane when there is pain and swelling without deformity.", "36766642"),
  ("After a growth plate injury with later deformity, use MRI to look for a bony bridge.", "36766642"),
 ]),
 ("Developmental hip dysplasia", [
  ("Graf hip US: α angle >60° normal; femoral head coverage >58% normal, <33% abnormal.", "30996739"),
  ("The femoral head ossifies at 2–8 months, making US less reliable; then use the acetabular index on radiographs.", "30996739"),
  ("Graf method pooled sensitivity 93%, specificity 97%.", "34239956"),
 ]),
 ("Perthes disease", [
  ("Typical age 3–7 years, boys about 4:1. Stages: initial, condensation, fragmentation, repair, healing.", "19730720"),
  ("Herring classification uses lateral pillar height on the AP view in early fragmentation, and is more reliable and prognostic than Catterall.", "19730720"),
  ("Head-at-risk signs: lateral subluxation, lateral epiphyseal calcification and metaphyseal cyst.", "19730720"),
  ("MRI finds early disease when radiographs are normal.", "19730720"),
 ]),
 ("Growing skeleton", [
  ("Slipped capital femoral epiphysis: radiographs first; severity by the Southwick angle on the frog-lateral view. Assess the other hip, as bilateral disease is common.", "28529656"),
  ("Physeal fractures use the 5-type Salter–Harris classification; type II has a metaphyseal (Thurston Holland) fragment. Chronic overuse shows physeal widening without a fracture line.", "25984260"),
 ]),
 ("Elbow fractures", [
  ("Anterior humeral line should cross the middle third of the capitellum. In an extension-type supracondylar fracture the capitellum lies behind it.", "28286625"),
  ("The line crosses the middle third in only 42% of children under 4 years, versus 62% at 4–9 years.", "28286625"),
  ("A posterior fat pad sign may indicate an occult fracture.", "28286625"),
  ("Ossification order (CRITOL): capitellum, radial head, medial (internal) epicondyle, trochlea, olecranon, lateral epicondyle.", "28286625"),
  ("With an ulnar fracture, check the radiocapitellar line for radial head dislocation.", "28286625"),
 ]),
 ("Adolescent ankle fractures", [
  ("Tillaux fracture: Salter-Harris III of the anterolateral distal tibial epiphysis. Triplane fracture: sagittal through the epiphysis, transverse through the physis, coronal through the posterior metaphysis.", "33569097"),
  ("Both occur because the distal tibial physis closes asymmetrically, with the anterolateral part last.", "33569097"),
  ("Use CT to measure the articular step; >2 mm needs anatomical reduction and fixation.", "33569097"),
 ]),
 ("Arthritis and osteitis", [
  ("Chronic nonbacterial osteomyelitis (CRMO): multifocal lesions at typical sites in children and adolescents; whole-body MRI also finds silent lesions and may avoid biopsy.", "36114435"),
  ("Juvenile idiopathic arthritis: MRI is the method of choice for early temporomandibular joint inflammation.", "27679727"),
  ("Achondroplasia: narrow foramen magnum and short clivus predispose to craniocervical stenosis.", "33914619"),
  ("Juvenile idiopathic arthritis (ESSR/ESPR 2025): ultrasound is the initial test, with MRI if it does not fit the clinical picture.", "40828237"),
  ("Chronic nonbacterial osteomyelitis (2026 consensus): include whole-body imaging, usually MRI, where available.", "42155695"),
 ]),
 ("Septic hip before walking age", [
  ("Pain on passive movement with pseudoparalysis is the key sign. MRI is selective, for uncertain diagnosis or suspected osteomyelitis; no consensus was reached on routine ultrasound.", "42750288"),
 ]),
 ("Sickle cell disease: bone", [
  ("H-shaped vertebrae result from central endplate ischemia; fish-mouth vertebrae result from softened bone.", "43174410"),
  ("Skull: hair-on-end appearance.", "43174410"),
  ("Dactylitis affects small tubular bones of the hands and feet, usually at 6 months to 2 years.", "43174410"),
 ]),
 ("Langerhans cell histiocytosis: bone", [
  ("More than 50% of bone lesions occur in flat bones (skull, ribs, pelvis). The femur is the most common long bone.", "23907805"),
  ("Skull: well-defined punched-out lytic lesion. Unequal involvement of the two tables gives a beveled edge; a retained fragment is a button sequestrum.", "23907805"),
  ("Spine: vertebra plana with preserved disc spaces. It is not pathognomonic; Ewing sarcoma and infection can look the same.", "23907805 | 26539317"),
  ("Long bone: endosteal scalloping (budding appearance).", "23907805"),
  ("After diagnosis: chest radiograph and complete skeletal survey.", "23907805"),
 ]),
])
