const SQ={t1:"T1WI",t2:"T2WI",flair:"FLAIR",dwi:"DWI（b 1000）",adc:"ADC map",swi:"SWI",t1c:"Post-contrast T1WI",cbv:"rCBV map",stir:"STIR"};
const C4=(a,b,c,d)=>`<div class="im">${[a,b,c,d].map((t,i)=>`<figure><canvas class="v${i}"></canvas><figcaption>${t}</figcaption></figure>`).join("")}</div>`;
const DR=(el,f,l)=>el.querySelectorAll("canvas").forEach((c,i)=>SIM[f](c,l[i]));
const PAGE={fn:"brain",ch:[
{g:"檢查前",id:"ask",t:"先決定要回答什麼問題",b:[
`<p>同一台機器，掃不同的序列（pulse sequence），回答不同的問題。先看臨床問題，再決定協定。 [[22347937 x]]</p>`,
{th:["臨床情況","MRI 要回答的問題","不要漏的序列"],tr:[
["疑似急性中風","先排除血腫，再確認梗塞，再排除類似疾病 [[29934921]]","DWI／ADC、T2*-GRE 或 SWI、FLAIR、TOF-MRA [[29934921 x]]"],
["腦內腫塊","細胞密度、灌流、代謝 [[32681296]]","DWI、perfusion、post-contrast 3D T1WI [[32681296 38152383]]"],
["疑似多發性硬化症","病灶位置與數目；中央靜脈徵象 [[40975102]]","3D FLAIR、susceptibility sequence、脊髓 [[40975102 34139157]]"],
["失智","先排除局部病灶與水腦，再看萎縮型態 [[27833399]]","Coronal T1WI、FLAIR、T2* 或 SWI、DWI [[27833399 x]]"],
["癲癇","找致癇病灶 [[30862078]]","垂直海馬迴長軸的冠狀切面、SWI [[26375569 30862078]]"],
["站立才痛的頭痛","低腦壓的腦部徵象與脊椎積液 [[37147116]]","含顯影的腦 MRI 加全脊椎 MRI [[37147116]]"]]},
{f:`<ul><li>成人與兒童：近期發生、原因不明的癲癇，或第一次發作而 CT 沒有異常，ESNR 建議做 MRI。 [[39699677]]</li><li>沒有併發症的急性下背痛或神經根痛不需要影像。保守治療 6 週沒有改善，或有危險徵象時再考慮。 [[34794594]]</li></ul>`},
{v:`<p>大血管阻塞的病人，不要為了多做 MRI 序列而延後取栓。AHA／ASA 2026 的工作流程：腦部影像約在 25 分鐘內完成，懷疑大血管阻塞時不要等 creatinine 才做 CTA。 [[41582814]]</p><p>懷疑惡性脊髓壓迫：24 小時內完成 MRI。 [[42228280]]</p>`}]},
{id:"prot",t:"協定：序列各自負責什麼",b:[
MP("neuromri_prot","contrast","sequence","diffusion","swi","perfusion"),
{th:["序列","看什麼","容易忘記的事"],tr:[
["Pre-contrast T1WI","解剖、出血、脂肪、黑色素 [[38152383 x]]","顯影前就亮的地方，不能算成顯影 [[38152383]]"],
["T2WI","水腫、囊腫、血管流空（flow void） [[38152383 x]]","和 FLAIR 一起看才有 T2-FLAIR mismatch [[29590424]]"],
["FLAIR","腦室旁與皮質下病灶、腦溝異常 [[34139157 40189284]]","顯影劑、氧氣、移動與金屬都會讓腦溝假性變亮 [[40189284]]"],
["DWI 加 ADC","細胞毒性水腫、膿、高細胞密度 [[32681296 38893591]]","DWI 亮一定要對 ADC [[W_bali]]"],
["SWI","出血、鈣化、靜脈、鐵 [[42965692 30862078 x]]","和 magnitude、filtered phase、minIP 一起讀 [[42965692]]"],
["Post-contrast T1WI","腫瘤、軟腦膜病灶、頭皮與顱骨轉移 [[38152383]]","注射後約 4–8 分鐘取像 [[38152383]]"],
["DSC perfusion","rCBV [[32681296]]","GRE-EPI，要先定好顯影劑給法 [[38152383]]"]]},
`<h3>腦瘤標準協定（BTIP，3 T 理想版） [[38152383]]</h3>`,
{c:"38152383",th:["序列","模式與切厚","重點"],tr:[
["Pre- and post-contrast T1WI","3D，1 mm","兩次參數相同；顯影劑 0.1 mmol/kg"],
["FLAIR、T2WI、DWI","2D，3 mm，無間隔","DWI 用 b = 0、500、1000 s/mm²，至少 3 個方向"],
["順序","DWI 在顯影前；T2WI 放在注射後、T1WI 之前","用 T2WI 的掃描時間等顯影"]]},
{f:`<ul><li>腦轉移用 post-contrast 3D TSE T1WI，比 3D gradient echo 更容易看到小病灶。≥5 mm 的病灶兩者相近（98.2% 對 94.4%），TSE 的血管假陽性略多。 [[41819794]]</li><li>多發性硬化症的國際共識把 3D FLAIR 當成腦部核心序列。 [[34139157]] 法國 OFSEP 的核心協定是等向 1 mm³ 的 fat-suppressed 3D FLAIR、DWI／ADC 與 3D susceptibility sequence。 [[42250869]]</li></ul>`},
{v:`<p>追蹤的病人，最重要的是「每次都一樣」：同一台、同樣的 TE、TI、解析度、顯影劑種類與劑量。抗類澱粉治療與腦瘤追蹤的文件都這樣要求。 [[40189284 38152383]]</p>`}]},
{id:"art",t:"先檢查影像品質",b:[
MP("neuromri_art","artifact","flow","fat","gradient"),
{th:["問題","怎麼發現","怎麼辦"],tr:[
["腦溝在 FLAIR 假性變亮","位置靠近金屬，或病人剛打過顯影劑、正在給氧 [[40189284 W_stuck]]","問近期有沒有打過 gadolinium、有沒有給氧；再對照 SWI 與其他序列 [[40189284]]"],
["腦脊髓液流動","CSF 裡不固定的亮點，換序列就變 [[W_stuck W_ferr]]","換方向或換序列確認。頸椎 axial T2* 較不受流動影響，腰椎則 axial T2WI 較好 [[33575851]]"],
["EPI 變形","額底與顳骨旁假性變亮，兩側對稱 [[W_lebi W_bali]]","改用 spin echo 型或多次激發的 DWI；和 T2WI 對位置 [[39186104 W_ferr]]"],
["T2 shine-through","DWI 亮，ADC 也亮 [[W_bali]]","不要寫成 restricted diffusion [[W_bali]]"],
["脂肪抑制失敗","視野邊緣、曲面或空氣旁變亮；T1WI 上是正常脂肪 [[W_grande]]","用 STIR 或 Dixon 再確認 [[33575851 W_grande]]"]]},
{lab:"dwi"},
{v:`<p>影像品質會影響判讀時，要寫在報告的技術欄。 [[22347937]] 直接寫明哪一個問題因此無法回答。</p>`}]},
{g:"判讀",id:"flow",t:"腦部 MRI 判讀順序",b:[
`<p>順序因人而異，重點是每次都一樣。以下是編者的順序。[[x]]</p><ol><li><b>病史與舊片</b>：症狀時間、癌症、免疫狀態、手術與放療日期。</li><li><b>DWI／ADC</b>：先找今天要處理的事。</li><li><b>SWI 或 T2*</b>：血、微出血（microbleed）、血管內血栓、鈣化。</li><li><b>FLAIR 與 T2WI</b>：由外往內，腦溝、皮質、皮質下、腦室旁、深部核、腦幹、小腦。</li><li><b>T1WI</b>：中線矢狀面看腦下垂體、胼胝體、小腦扁桃體、斜坡骨髓（marrow）。</li><li><b>Post-contrast T1WI</b>：腦膜、顱神經、海綿竇、小病灶。</li><li><b>血管</b>：流空、MRA、靜脈竇。</li><li><b>角落</b>：眼眶、鼻竇、乳突、顱骨、上頸椎。</li><li><b>結論</b>：最可能的診斷、第二可能、下一步。</li></ol>`,{ana:[["brain",{seq:"t1"},"腦：axial T1WI，基底核高度（示意圖）"],["spine",{seq:"t2"},"胸腰椎：sagittal T2WI（示意圖）"]]},
{lab:"seq"},
{f:`<p>先問「腦內還是腦外」。腦外的線索：病灶與腦之間有一圈 CSF、皮質被往內推、硬腦膜有 dural tail。 [[32082462]] 腦膜瘤出現形狀不規則、非顱底位置、不均勻顯影、與腦交界不清、壞死、體積大、ADC 較低時，較可能是高級別。 [[38844366]]</p>`}]},
{g:"主題",id:"stroke",t:"急性中風與類似疾病",b:[
MP("neuromri_stroke","diffusion","perfusion","swi","flow"),
`<ul><li>典型梗塞：DWI 亮、ADC 低，範圍符合血管分布。上游的血栓在 T2*-GRE 是黑的，TOF-MRA 看到血管不通。 [[29934921]]</li><li>順序：先找血腫，再確認梗塞，最後排除類似疾病。 [[29934921]]</li><li>發作後最初幾小時，腦實質就有顯影，要想到不是梗塞。 [[29934921]]</li></ul>`,
{c:"29934921",th:["類似疾病","MRI 線索"],tr:[
["超急性出血","DWI 也會亮，但 T2*-GRE 或 SWI 有一圈黑邊"],
["靜脈血栓","T2*-GRE 看到又黑又粗的靜脈；病灶不照動脈分布；ADC 高低不一"],
["低血糖","兩側對稱的白質與灰質病灶，沒有動脈阻塞；視丘通常不受影響"],
["PRES","後側皮質與皮質下對稱的 FLAIR 高訊號（hyperintense）"],
["單純疱疹腦炎","擴散受限，但基底核通常不受影響；MCA 梗塞則常包括基底核"],
["偏頭痛前兆","DWI 正常；最多 70% 有灌流下降"]]},
{f:`<ul><li><b>DWI-FLAIR mismatch</b>：DWI 已經亮，FLAIR 還看不到。用在醒來才發現、或時間不明的中風，選適合血栓溶解的人（class 2a）。 [[41582814]]</li><li>DWI 高訊號不等於全部救不回來，取栓後可能部分回復。 [[43146265]]</li></ul>`},
{v:`<p>報告要直接回答治療端的問題：有沒有出血、哪一條血管、梗塞核心多大、有沒有明顯占位效應（mass effect）。AHA／ASA 2026 把 ASPECTS 3–10、6 小時內的 ICA／M1 阻塞列為取栓 class 1。 [[41582814 x]]</p>`}]},
{id:"blood",t:"出血與靜脈血栓",b:[
MP("neuromri_blood","swi","relax","flow"),
`<p>血腫在 MRI 的樣子，看血紅素變成什麼、在細胞內還是細胞外。 [[35766940]]</p>`,
{lab:"blood"},
{c:"35766940 38784090",th:["時期","主要成分","T1WI","T2WI"],tr:[["超急性 <24 小時","Oxyhemoglobin","等訊號","高"],["急性 1–3 天","Deoxyhemoglobin","等訊號","低"],["亞急性早期 3–7 天","Intracellular methemoglobin","高","低"],["亞急性晚期 7–28 天","Extracellular methemoglobin","高","高"],["慢性 >1 個月","Ferritin、hemosiderin","低","低"]]},
`<p>時間只是大約值。[[x]]</p>`,
{f:`<h3>腦類澱粉血管病變（CAA）要找的五件事 [[24519790]]</h3><ul><li>皮質與皮質下的微出血。一般 GRE 在 25% 的病人會少算。 [[24519790]]</li><li>沿腦溝的黑線：表淺鐵沉積（superficial siderosis）。 [[24519790]]</li><li>凸面蛛網膜下腔出血：FLAIR 腦溝變亮，常靠近中央前迴。 [[24519790]]</li><li>相關的發炎：白質血管性水腫（vasogenic edema），DWI 低、ADC 高，加上微出血，治療後可以恢復。 [[24519790]]</li><li>DWI 上小而圓的亮點：沒有症狀的小梗塞。 [[24519790]]</li></ul>`},
{v:`<p>年輕人、不照動脈分布的出血性病灶，先看靜脈竇。診斷靠 MRI 加 MR venography，或 CT 加 CT venography。 [[38284265 x]]</p>`}]},
{id:"ring",t:"環狀顯影的腫塊",b:[
MP("neuromri_ring","diffusion","perfusion","contrast","mrs"),
`<p>三個問題依序回答：中間擴散有沒有受限、環的灌流高不高、T2WI 的環是什麼顏色。 [[32681296 38893591]]</p>`,
{lab:"ring"},
{th:["疾病","中央","環","灌流"],tr:[
["細菌性膿瘍（pyogenic abscess）","膿：DWI 亮，ADC <700 [[32681296]]","約 75% 有 dual rim sign：外圈黑、內圈亮 [[38893591]]","低 [[32681296]]"],
["膠質母細胞瘤（glioblastoma）","壞死，DWI 通常不亮 [[12223380]]","不規則、厚薄不一 [[29696946]]","高，rCBV 比值 >2 [[32681296]]"],
["結核瘤（tuberculoma）","T2WI 偏暗 [[32681296]]","環狀顯影；MRS 有高脂質 [[32681296]]","可能偏高 [[32681296]]"],
["淋巴瘤（lymphoma）","免疫正常者多半沒有壞死 [[32681296 x]]","整顆均勻強烈顯影，ADC 很低 [[32681296]]","低 [[32681296]]"]]},
`<p class="sm">ADC 單位：×10⁻⁶ mm²/s。</p>`,
{f:`<ul><li>一個系列中，細菌性膿瘍的腔全部在 DWI 變亮，囊性或壞死腫瘤全部是暗的。 [[12223380]] 統合分析沒有這麼完美：敏感度 0.95、特異度 0.94。 [[W_xu]]</li><li>Dual rim 加上低灌流，最能把膿瘍和高級別膠質瘤分開。 [[38893591]]</li><li>膿瘍破入腦室：腦室內有擴散受限的碎屑，室管膜線狀顯影。 [[38893591]]</li></ul>`},
{v:`<p>腦膿瘍（ESCMID 2023）：如果能在約 24 小時內抽吸或切除，而且病人不嚴重，抗生素可以等取樣後再給。所以這份報告要當天打電話。 [[37648062 x]]</p>`}]},
{id:"tumor",t:"腦瘤：分級、追蹤與治療後變化",b:[
MP("neuromri_tumor","perfusion","mrs","diffusion","contrast"),
{c:"32681296",th:["項目","高級別膠質瘤","低級別膠質瘤"],tr:[["ADC（×10⁻⁶ mm²/s）","<1000","＞1000"],["rCBV 比值","＞2","<2"],["Cho/Cr","＞1.8","<1.8，沒有 lipid 或 lactate"]]},
`<p>這些是參考值，不是切點。低級別膠質瘤裡出現一小塊低 ADC、高 rCBV 或高 choline，要想到惡性轉化；沒有顯影時，那裡也是最好的切片位置。 [[32681296 x]]</p>`,
{f:`<ul><li><b>T2-FLAIR mismatch</b>：T2WI 均勻很亮，FLAIR 中間變暗、只剩一圈亮邊。在不顯影的較低級別膠質瘤，指向 IDH 突變、1p/19q 沒有共同缺失的星狀細胞瘤。 [[29590424]]</li><li>TI 較短（3 T 時 <2400 ms）會讓 mismatch 更明顯，所以不同機器的樣子會不同。 [[38152383 x]]</li></ul><h3>假性惡化還是真的惡化 [[32681296]]</h3>`},
{c:"32681296",th:["比較項目","假性惡化或放射變化","真正惡化"],tr:[["ADC（×10⁻⁶ mm²/s）","高，>1000","低，<1000"],["rCBV 比值","低，約 <2","高，約 >2"],["Cho/Cr","<1.8","＞1.8"]]},
{v:`<ul><li>假性惡化（pseudoprogression）近六成在治療結束後 3 個月內出現。 [[30627060]]</li><li>RANO 2.0：基準是放療後約 4 週（21–35 天）的 MRI，不是術後那一次。可測量病灶短軸 ≥10 mm。 [[40586994]]</li><li>高級別顯影腫瘤不再用 T2WI／FLAIR 判斷惡化。 [[40586994]]</li><li>放射壞死（radiation necrosis）與復發：perfusion MRI 與胺基酸 PET 最適合，但組織病理仍是標準。 [[42423280]]</li></ul>`}]},
{id:"ms",t:"多發性硬化症與相似疾病",b:[
MP("neuromri_ms","swi","sequence","contrast"),
{lab:"ms"},
{th:["比較項目","MS","AQP4-IgG NMOSD","MOGAD"],tr:[
["腦","Dawson’s fingers、皮質下與 U-fiber [[40773034]]","Area postrema、下視丘 [[40773034]]","界線模糊的「fluffy」病灶，可能消失 [[40773034]]"],
["視神經","單側、較短 [[40773034 x]]","視交叉與視徑 [[40773034]]","雙側，神經周圍也顯影 [[40773034]]"],
["脊髓","短、周邊或後側 [[40773034]]","≥3 個脊椎節段，T2WI 有很亮的點 [[40773034]]","脊髓圓錐、H-sign [[40773034]]"]]},
{f:`<ul><li><b>Central vein sign</b>：T2* 上病灶中間有一條黑色靜脈，FLAIR* 在 3 T 最容易看。代表繞著靜脈的脫髓鞘。 [[36170753]]</li><li><b>Paramagnetic rim lesion</b>：phase 影像上有黑邊，代表慢性活動的病灶，邊緣有含鐵的發炎細胞。 [[36170753]]</li></ul>`},
{v:`<ul><li>McDonald 2024 的影像要包括腦與脊髓，並加 susceptibility 序列；有視神經症狀時用 fat-suppressed 眼眶序列。 [[40975102]]</li><li>Gadolinium 只在有明確目的時使用。 [[34139157]] NMOSD 穩定期不需要常規顯影。 [[42956555]]</li></ul>`}]},
{id:"dem",t:"失智與抗類澱粉治療",b:[
{c:"28004274",th:["看哪裡","量表","什麼算異常"],tr:[["內側顳葉","MTA 0–4","70 歲以下，MTA 2 就異常；80 歲以下，MTA 3 異常"],["白質","Fazekas 0–3","腦室邊的薄帽與細帶是正常的"],["頂葉與楔前葉","Koedam","早期阿茲海默症可能只有這裡萎縮"],["第三腦室","寬度","＞10 mm，任何年齡都異常"]]},
`<ul><li>順序：局部病灶與水腦 → 內側顳葉 → 白質與微出血 → 萎縮型態。 [[27833399]]</li><li>Lacune 3–15 mm，中間像 CSF，FLAIR 有亮邊；擴大的血管周圍腔通常 <3 mm，位在基底核下方。 [[27833399]]</li></ul>`,
{f:`<ul><li>中腦萎縮：進行性核上麻痺（PSP）。不對稱的額頂葉萎縮：皮質基底核退化（CBD）。腦室大得和萎縮不成比例：常壓性水腦（NPH）。皮質與基底核 DWI 變亮：Creutzfeldt-Jakob disease。 [[27833399]]</li><li>路易氏體失智：SWI 上黑質的 swallow tail 消失。 [[36645560]]</li></ul>`},
{v:`<h3>ARIA 監測 [[39179297]]</h3><ul><li>三個必要序列：FLAIR 看 ARIA-E，T2* GRE 看 ARIA-H，DWI 用來排除急性梗塞。 [[39179297]]</li><li>腦溝型 ARIA-E 要和蛛網膜下腔出血、腦膜炎、ivy sign 區分。 [[40189284]]</li><li>讀片前先核對這次的機器與 TE、TI 是否和基準相同。 [[40189284]]</li></ul>`}]},
{id:"epi",t:"癲癇",b:[
MP("neuromri_epi","tradeoff","swi","sequence"),
{c:"30862078",th:["病灶","怎麼認"],tr:[["海馬迴硬化（hippocampal sclerosis）","海馬迴變小，T2WI／FLAIR 變亮"],["Focal cortical dysplasia type II","皮質變厚、灰白質交界模糊、皮質下高訊號，有時有 transmantle sign"],["Focal cortical dysplasia type I","很細微，常看不出來"],["海綿狀血管瘤（cavernous malformation）","爆米花或胡椒鹽狀中心，外圈 hemosiderin，SWI 更明顯"],["Schizencephaly","裂縫兩側是灰質；porencephaly 則不是"]]},
`<p>冠狀切面要垂直海馬迴長軸，兩側對稱才比得準。 [[26375569 x]]</p>`,
{f:`<ul><li>陷阱：海馬迴硬化可以合併前顳葉模糊、T2WI 變亮，見於 32–66% 的成人，不要多報一個 dysplasia。 [[30862078]]</li><li>看起來正常時，比較兩側杏仁核；變大的杏仁核可能是線索。 [[33809843]]</li><li>6 個月以前的嬰兒，dysplasia 在 T2WI 可以是暗的。 [[30862078]]</li></ul>`},
{v:`<p>MRI 看到異常，不等於它就是致癇病灶；要和腦波、發作型態或其他影像一致。1.5 T 沒看到而癲癇難控制，改做 3 T。 [[39699677 26375569]]</p>`}]},
{id:"inf",t:"感染與腦炎",b:[
{th:["位置或型態","先想到"],tr:[["內側顳葉、島葉、下額葉，不對稱，皮質擴散受限","Herpes simplex [[38893591]]"],["兩側視丘","日本腦炎與其他 flavivirus [[30271050 38893591]]"],["骨髓移植後，海馬迴與杏仁核","HHV-6 [[38893591]]"],["基底池厚顯影，加水腦與梗塞","結核性腦膜炎 [[38893591]]"],["基底核的「泡泡」","Cryptococcus [[38893591]]"],["腦室旁線狀或點狀擴散受限","CMV [[38893591]]"]]},
`<p>腦膜炎只有約一半看得到軟腦膜顯影；有顯影也要想到癌性腦膜炎。 [[38893591]]</p>`,
{f:`<p>抗 NMDA 受體腦炎約一半 MRI 正常。影像的角色是排除其他病，並找背後的腫瘤。 [[38312349]]</p>`},
{v:`<p>糖尿病或免疫低下者，鼻竇病灶加視力或顱神經症狀：看鼻甲不顯影（black turbinate）、上頜竇後方脂肪、翼腭窩、眶尖、海綿竇與頸動脈流空。骨頭完整不能排除侵襲性黴菌。 [[34767092]]</p>`}]},
{id:"csf",t:"高腦壓與低腦壓",b:[
{th:["看哪裡","高腦壓（IIH）","低腦壓（SIH）"],tr:[
["腦下垂體","變扁；高度比 <0.5，敏感度 82%、特異度 67% [[39801664]]","變大、充血 [[38106851]]"],
["硬腦膜","平滑的瀰漫顯影不是它的特徵 [[38106851 x]]","平滑、不成結節的瀰漫顯影 [[38106851]]"],
["靜脈竇","雙側橫竇狹窄，最多 94% [[39801664]]","擴張 [[38106851]]"],
["視神經鞘","擴張，特異度最高 100% [[39801664]]","—"],
["腦幹","沒有下降 [[38106851 x]]","中腦下降、橋腦變扁、橋前池變窄 [[38106851]]"]]},
{f:`<p>SIH 的腦部分數（Bern score）：靜脈竇充血、硬腦膜顯影、鞍上池 ≤4 mm 各 2 分；硬膜下積液、橋前池 ≤5 mm、mamillopontine distance ≤6.5 mm 各 1 分。 [[34297176]]</p><p>和 Chiari I 分開：Chiari 的扁桃體像木釘，腦幹不下降、硬腦膜不顯影。 [[38106851]]</p>`},
{v:`<p>MRI 正常不能排除 SIH。 [[37147116]] 硬膜下積液加上腦下垂、硬腦膜顯影，要想到脊椎 CSF 漏，做全脊椎 MRI。 [[38106851 37147116]]</p>`}]},
{id:"degen",t:"脊椎退化與術後",b:[
MP("neuromri_degen","tradeoff","flow","artifact"),
{c:"33575851",th:["節段","基本序列","切厚與重點"],tr:[["頸椎","Sagittal T1WI、T2WI、STIR 或 Dixon，axial T2*／GRE","≤3 mm；斜切面看神經孔較清楚"],["胸椎","Sagittal T1WI、T2WI、STIR 或 Dixon，axial T2*／GRE","≤4 mm"],["腰椎","Sagittal T1WI、T2WI、STIR 或 Dixon，axial T2WI","≤4 mm；coronal T2WI 看椎間孔外的突出"]]},
`<h3>腰椎中央管狹窄分級 [[33575851]]</h3><ul><li>第 1 級：硬膜囊變小，神經根還分得開。 [[33575851]]</li><li>第 2 級：神經根聚在一起，還剩一些 CSF。 [[33575851]]</li><li>第 3 級：神經根成一束，看不到 CSF。 [[33575851]]</li></ul>`,
{f:`<h3>Modic [[29569215]]</h3><ul><li>第 1 型：T1WI 低、T2WI 高（水腫）。第 2 型：T1WI 高、T2WI 等到高（脂肪）。第 3 型：T1WI、T2WI 都低（硬化）。 [[29569215]]</li><li>仰臥 MRI 的不穩定線索：小面關節積液、滑膜囊腫、棘突間積液。 [[29569215]]</li></ul>`},
{v:`<h3>術後腰椎 [[26432098]]</h3><ul><li>復發的椎間盤：早期只有邊緣顯影，中間不亮。疤痕整片都亮。打完藥不要拖，顯影劑會慢慢滲進椎間盤。 [[26432098]]</li><li>神經根顯影在術後 6 個月內常見，之後才算異常。 [[26432098]]</li></ul>`}]},
{id:"spinf",t:"椎間盤炎、結核與壓迫性骨折",b:[
MP("neuromri_spinf","fat","diffusion","contrast"),
{lab:"spine"},
{c:"34862958",th:["比較項目","椎間盤炎","Modic 第 1 型"],tr:[["椎間盤 T2WI","整個變亮，中間的 nuclear cleft 消失","不亮"],["終板","模糊或破壞","不規則但完整"],["DWI","整片、沒有形狀","兩條平行線：claw sign"],["軟組織","硬膜外或椎旁膿瘍","沒有"]]},
{f:`<h3>結核還是化膿性 [[38792723]]</h3><ul><li>結核：≥3 節、沿韌帶下擴散、膿瘍壁薄而平滑，可侵犯後側骨。 [[38792723]]</li><li>化膿性：通常 ≤2 節，膿瘍壁厚而不規則。 [[38792723]]</li></ul>`},
{v:`<ul><li>MRI 敏感度最高 92%（加顯影劑 95%），特異度最高 96%。 [[34862958]] 但無法可靠分出菌種，仍要取組織做藥敏。 [[42678288]]</li><li>臨床穩定時，影像看起來惡化不等於要開刀。 [[42678285]]</li></ul>`}]},
{id:"cord",t:"脊髓病灶：長度、位置、顯影",b:[
{c:"29949034",th:["樣子","先想到"],tr:[["短、多個、在周邊、脊髓不腫","Multiple sclerosis"],["長、不均勻，矢狀面凸透鏡形顯影","NMOSD"],["長，占橫切面三分之二以上","橫貫性脊髓炎（transverse myelitis）"],["長，後柱，倒 V","Subacute combined degeneration"],["長，前角「貓頭鷹眼」，擴散受限","前脊髓動脈梗塞；要看主動脈"],["長到圓錐，表面有流空","硬脊膜動靜脈瘻管"],["局部，在狹窄的椎間盤高度","壓迫性脊髓病變"]]},
{f:`<p>腫瘤：ependymoma 均勻顯影、兩端囊腫，約三分之一有 cap sign；astrocytoma 顯影不均；hemangioblastoma 是很亮的結節加供血血管流空。 [[29949034]]</p>`},
{v:`<p>長段水腫加表面流空，要想到硬脊膜動靜脈瘻管；這是可以治療、又常被當成脊髓炎的病。 [[29949034 x]]</p>`}]},
{g:"報告",id:"rep",t:"報告怎麼寫",b:[
`<ol><li><b>技術</b>：序列、顯影劑種類與劑量、會影響判讀的品質問題。 [[22347937]]</li><li><b>發現</b>：先寫和臨床問題有關的，再寫其他；重要的「沒有」也要寫。 [[22347937]]</li><li><b>腫塊</b>：位置、大小、訊號、和周圍構造的關係。 [[22347937]]</li><li><b>比較</b>：寫出舊片日期。 [[22347937]] 治療中的腦瘤要和放療後約 4 週的基準 MRI 比。 [[40586994]]</li><li><b>結論</b>：一個診斷，或排好順序的少數鑑別診斷，寫出支持與不支持的理由，再給建議。 [[22347937]]</li></ol>
<p>很多臨床醫師只看結論，所以結論要能單獨看懂。 [[22347937]]</p>`,
`<div class="rep" lang="en">Example (fictional) [[x]]

TECHNIQUE: MRI of the brain without and with IV gadolinium, including DWI/ADC, SWI and DSC perfusion. No significant motion artifact.

FINDINGS: 32 × 28 × 30 mm ring-enhancing mass in the left frontal lobe. The center shows high DWI signal with low ADC. The wall is thin and smooth, without elevated rCBV. Surrounding vasogenic edema with 4 mm rightward midline shift. No intraventricular debris or ependymal enhancement. No hydrocephalus.

IMPRESSION:
1. Left frontal ring-enhancing mass with central restricted diffusion, most consistent with a pyogenic abscess.
2. Mass effect with 4 mm rightward midline shift.
Recommend same-day neurosurgical consultation for aspiration. Findings were discussed with Dr. ___ by telephone at ___.</div>`,
{v:`<p>需要立刻處理的發現，直接打電話，並在報告寫下時間與通知對象。 [[22347937 22695992]] 例如：大血管阻塞、出血、膿瘍、腦疝（herniation）、急性水腦、脊髓或馬尾壓迫。[[x]]</p>`}]},
{id:"quiz",t:"小測驗",b:[`<p>影像都是程式算出來的示意圖。點圖可放大看構造名稱。</p>`,{quiz:[
{h:"突發右側無力 3 小時",s:"DWI 與 ADC 如下。下一個最該先看的序列？",im:[{c:"DWI",seq:"dwi",les:"infarct"},{c:"ADC map",seq:"adc",les:"infarct"}],o:["T2*-GRE 或 SWI，先排除出血","Post-contrast T1WI","MRS"],a:0,x:"超急性出血的 DWI 也會亮，要先看 T2* 有沒有黑邊。 [[29934921]]"},
{h:"發燒、頭痛 5 天",s:"Post-contrast T1WI 與 DWI。最可能是？",im:[{c:"Post-contrast T1WI",seq:"t1c",les:"abscess"},{c:"DWI",seq:"dwi",les:"abscess"}],o:["膠質母細胞瘤","細菌性膿瘍","腦轉移"],a:1,x:"環薄而平滑，中央在 DWI 很亮，代表膿。 [[32681296 12223380]]"},
{h:"58 歲，第一次癲癇",s:"Post-contrast T1WI 與 rCBV。最可能是？",im:[{c:"Post-contrast T1WI",seq:"t1c",les:"gbm"},{c:"rCBV map",seq:"cbv",les:"gbm"}],o:["細菌性膿瘍","高級別膠質瘤","淋巴瘤"],a:1,x:"環厚而不規則，環的 rCBV 明顯升高。膿瘍與淋巴瘤的 rCBV 都低。 [[32681296]]"},
{h:"32 歲，左額葉不顯影病灶",s:"T2WI 與 FLAIR 的差別叫什麼？指向什麼？",im:[{c:"T2WI",seq:"t2",les:"idh",r:24},{c:"FLAIR",seq:"flair",les:"idh",r:24}],o:["T2 shine-through；梗塞","T2-FLAIR mismatch；IDH 突變、1p/19q 沒有共同缺失","Dual rim sign；膿瘍"],a:1,x:"T2WI 均勻高訊號，FLAIR 中間變暗而留下亮邊。 [[29590424]]"},
{h:"血腫的時期",s:"T1WI 高、T2WI 也高，最接近？",im:[{c:"T1WI",seq:"t1",les:"bleed",stage:"late"},{c:"T2WI",seq:"t2",les:"bleed",stage:"late"}],o:["急性（1–3 天）","亞急性早期（3–7 天）","亞急性晚期（7–28 天）"],a:2,x:"Extracellular methemoglobin：T1WI、T2WI 都高。 [[35766940]]"},
{h:"72 歲，反覆腦葉出血",s:"SWI 看到這些黑點。最可能的背景疾病？",im:[{c:"SWI",seq:"swi",les:"caa"}],o:["腦類澱粉血管病變","多發性硬化症","海綿狀血管瘤"],a:0,x:"微出血集中在皮質與皮質下。高血壓性微出血則偏向深部與腦幹。 [[24519790 x]]"},
{h:"背痛加發燒",s:"T1WI 與 STIR。最可能是？",im:[{c:"T1WI",fn:"spine",seq:"t1",les:"disc"},{c:"STIR",fn:"spine",seq:"stir",les:"disc"}],o:["Modic 第 1 型","化膿性椎間盤炎","骨質疏鬆骨折"],a:1,x:"椎間盤整個變亮、終板消失、硬膜外有積膿。Modic 第 1 型的椎間盤不亮，終板完整。 [[34862958]]"},
{h:"膠質母細胞瘤，放化療後 6 週",s:"顯影範圍變大，rCBV 不高，ADC 1300。怎麼寫？",im:[],o:["確定惡化，建議換藥","傾向假性惡化，短期追蹤並用同樣的 perfusion 協定","不需要追蹤"],a:1,x:"治療後 3 個月內常見假性惡化；低 rCBV、ADC >1000 支持它。 [[30627060 32681296]]"}]},`<p id="score" aria-live="polite"></p>`]}],
labs:{
dwi:{t:"互動：DWI 亮，是真的受限嗎",d:"改變 b-value 和病灶的 ADC、T2，看 DWI 與 ADC map 怎麼變。",view:C4("DWI","ADC map","T2WI","FLAIR"),
 ct:u=>u.rng("b","b-value（s/mm²）",0,2000,100,1000)+u.rng("a","病灶 ADC（×10⁻³ mm²/s）",.3,2.4,.1,.4)+u.rng("t","病灶 T2（ms）",60,300,10,135),
 pre:[["急性梗塞",{b:1000,a:.4,t:135}],["T2 shine-through",{b:1000,a:1.3,t:300}],["血管性水腫",{b:1000,a:1.7,t:180}],["b = 0",{b:0,a:.4,t:135}]],refs:[],
 run(el,s){const o={les:"infarct",ladc:s.a,lt2:s.t};DR(el,"brain",[{...o,seq:"dwi",b:s.b},{...o,seq:"adc"},{...o,seq:"t2"},{...o,seq:"flair"}]);
  const L=.86*Math.exp(-75/s.t)*Math.exp(-s.b/1000*s.a),W=.7*Math.exp(-75/70)*Math.exp(-s.b/1000*.75),br=L/W>1.5;
  return{out:`<b class="big">${s.b<300?"b-value 太低：這張主要是 T2WI 對比":br&&s.a<.65?"擴散受限":br?"T2 shine-through：DWI 亮，但 ADC 不低":"DWI 不亮"}</b>病灶與正常白質的 DWI 訊號比約 ${(L/W).toFixed(1)}。正常腦 ADC 設為 0.75–0.85。 [[W_bali]]`}}},
seq:{t:"互動：同一個病灶，四種序列",d:"選病灶，再選要看哪四張。先猜診斷，再看下面的說明。",view:C4("","","",""),
 ct:u=>u.sel("l","病灶",[["infarct","急性左側 MCA 梗塞"],["gbm","膠質母細胞瘤"],["abscess","細菌性膿瘍"],["idh","IDH 突變星狀細胞瘤"],["mening","腦膜瘤"],["cjd","Creutzfeldt-Jakob disease"],["sub","蛛網膜下腔出血（左側）"]],"infarct")+u.sel("p","組合",[["a","T1WI／T2WI／FLAIR／DWI"],["b","DWI／ADC／Post-contrast T1WI／rCBV"]],"a"),
 run(el,s){const q=s.p==="a"?["t1","t2","flair","dwi"]:["dwi","adc","t1c","cbv"],e={mening:{cx:229,cy:84,r:25},idh:{r:24}}[s.l]||{};DR(el,"brain",q.map(k=>({seq:k,les:s.l,...e})));el.querySelectorAll("figcaption").forEach((c,i)=>c.textContent=SQ[q[i]]);
  return{out:{infarct:"DWI 亮、ADC 低，範圍符合 MCA 分布，rCBV 下降。 [[29934921 x]]",gbm:"環厚而不規則，中央壞死不受限，環的 rCBV 高，周圍水腫。 [[32681296]]",abscess:"中央 DWI 很亮、ADC 低，環薄，rCBV 不高。 [[32681296]]",idh:"T2WI 很亮，FLAIR 中間變暗，只剩亮邊；不顯影。 [[29590424]]",mening:"腦外腫塊，貼著硬腦膜，和腦之間有一圈 CSF，均勻強烈顯影。 [[32082462]]",cjd:"皮質與基底核在 DWI 變亮，FLAIR 較不明顯。 [[27833399 x]]",sub:"FLAIR 腦溝變亮，T2WI 幾乎看不出來。要排除顯影劑、氧氣與移動造成的假性變亮。 [[30577545 40189284]]"}[s.l]}}},
blood:{t:"互動：血腫的時間",d:"拉時間，看 T1WI、T2WI、SWI 怎麼變。",view:C4("T1WI","T2WI","SWI","FLAIR"),ct:u=>u.rng("d","發作後",0,4,1,0),fmt:{d:v=>["<24 小時","1–3 天","3–7 天","7–28 天",">1 個月"][v]},refs:["35766940"],
 run(el,s){const k=["hyper","acute","early","late","chronic"][s.d];DR(el,"brain",["t1","t2","swi","flair"].map(q=>({seq:q,les:"bleed",stage:k,r:k==="chronic"?13:20})));
  return{out:`<b class="big">${["超急性：oxyhemoglobin","急性：deoxyhemoglobin","亞急性早期：intracellular methemoglobin","亞急性晚期：extracellular methemoglobin","慢性：ferritin、hemosiderin"][s.d]}</b>${["T1WI 等訊號、T2WI 高，很像腫瘤或梗塞；SWI 的黑邊是線索。 [[35766940 29934921]]","T2WI 變得很黑，周圍開始水腫。 [[35766940 x]]","T1WI 變亮，T2WI 仍黑。 [[35766940]]","T1WI、T2WI 都亮，外圈開始有黑邊。 [[35766940 x]]","縮小，T1WI、T2WI 都低，SWI 最明顯。 [[35766940 x]]"][s.d]}`}}},
ring:{t:"互動：環狀顯影腫塊",d:"換不同的病，比較中央的擴散與環的灌流。",view:C4("Post-contrast T1WI","DWI","ADC map","rCBV map"),ct:u=>u.sel("l","疾病",[["abscess","細菌性膿瘍"],["gbm","膠質母細胞瘤"],["met","壞死性轉移"],["tbc","結核瘤"],["lym","淋巴瘤（均勻顯影，作對照）"]],"abscess")+u.sel("q","第一張改看",[["t1c","Post-contrast T1WI"],["t2","T2WI"],["flair","FLAIR"]],"t1c"),refs:["32681296"],
 run(el,s){DR(el,"brain",[s.q,"dwi","adc","cbv"].map(q=>({seq:q,les:s.l})));el.querySelector("figcaption").textContent=SQ[s.q];
  return{out:{abscess:"<b class='big'>中央受限，灌流低</b>膿的 ADC 通常 <700 ×10⁻⁶ mm²/s。T2WI 的環偏黑。 [[32681296 38893591]]",gbm:"<b class='big'>中央不受限，環的灌流高</b>環厚薄不一。 [[32681296 29696946]]",met:"<b class='big'>單看這四張，很難和膠質母細胞瘤分開</b>兩者的 ADC 也接近。 [[32681296]]",tbc:"<b class='big'>T2WI 中央偏暗</b>這是和膿瘍、壞死腫瘤最不一樣的地方。 [[32681296]]",lym:"<b class='big'>整顆顯影，ADC 很低，灌流低</b>打過類固醇後可能暫時消失。 [[32681296 x]]"}[s.l]}}},
ms:{t:"互動：同一批病灶，不同序列",d:"五到六個病灶裡，有一個正在發炎、一個是慢性活動。換序列找出來。",view:`<canvas></canvas>`,ct:u=>u.sel("q","序列",[["flair","3D FLAIR"],["t2","T2WI"],["t1","T1WI"],["t1c","Post-contrast T1WI"],["swi","SWI／phase（示意）"]],"flair"),refs:["36170753"],
 run(el,s){SIM.brain(el.querySelector("canvas"),{seq:s.q,les:"ms"});return{out:{flair:"數病灶、看位置：腦室旁、皮質旁、幕下、脊髓、視神經。 [[40975102]]",t2:"腦室旁病灶和 CSF 都亮，容易漏；所以核心序列是 3D FLAIR。 [[34139157 x]]",t1:"偏黑的病灶稱為 black hole，是 MS 較常見的表現之一。 [[40773034]]",t1c:"左側腦室旁那一個有弧形顯影，是活動病灶。 [[36170753 x]]",swi:"病灶中間的黑線是靜脈；右側有一個病灶帶黑邊，是 paramagnetic rim。 [[36170753]]"}[s.q]}}},
spine:{fn:"spine",t:"互動：終板旁的異常訊號",d:"同一個位置，六種原因。看椎間盤、終板、軟組織。",view:C4("T1WI","T2WI","STIR","Fat-suppressed post-contrast T1WI"),ct:u=>u.sel("l","疾病",[["disc","化膿性椎間盤炎"],["tb","結核性脊椎炎"],["m1","Modic 第 1 型"],["m2","Modic 第 2 型"],["ofx","骨質疏鬆骨折"],["met","多發轉移"],["none","正常"]],"disc"),refs:["34862958"],
 run(el,s){DR(el,"spine",["t1","t2","stir","t1c"].map(q=>({seq:q,les:s.l})));return{out:{disc:"椎間盤整個變亮，終板看不到，硬膜外有環狀顯影的積膿。 [[34862958]]",tb:"前方韌帶下的長條膿瘍，壁薄而平滑，跨好幾節；椎間盤相對保留。 [[38792723 x]]",m1:"終板旁 T1WI 低、T2WI 高，但椎間盤不亮、終板完整。 [[34862958 29569215]]",m2:"終板旁 T1WI 高，STIR 被抑制：脂肪。 [[29569215 x]]",ofx:"楔形變形，終板下有一條低訊號骨折線與水腫帶，後方骨髓仍有脂肪。 [[35707752 x]]",met:"T1WI 低的圓形或整節病灶，不照終板分布，椎間盤正常。 [[32601958 x]]",none:"正常骨髓 T1WI 比椎間盤亮。 [[39544475]]"}[s.l]}}}}};
