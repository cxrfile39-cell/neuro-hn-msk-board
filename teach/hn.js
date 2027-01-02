const SQ={t1:"T1WI（without fat suppression）",t2:"Fat-suppressed T2WI",stir:"STIR",t1c:"Fat-suppressed post-contrast T1WI",dwi:"DWI（b 800）",adc:"ADC map"};
const C4=(a,b,c,d)=>`<div class="im">${[a,b,c,d].filter(t=>t!=null).map((t,i)=>`<figure><canvas class="v${i}"></canvas><figcaption>${t}</figcaption></figure>`).join("")}</div>`;
const DR=(el,f,l)=>el.querySelectorAll("canvas").forEach((c,i)=>SIM[f](c,l[i]));
const PAGE={fn:"neck",ch:[
{g:"檢查前",id:"ask",t:"CT 還是 MRI",b:[
`<p>CT 看皮質骨與鈣化；MRI 看肌肉侵犯、骨髓（marrow）與神經周圍擴散。 [[23888350]] 鼻竇腫瘤兩個都要做。 [[40860819]]</p>`,
{th:["臨床情況","先做","MRI 的角色"],tr:[
["鼻咽癌（nasopharyngeal carcinoma）","MRI [[40214770]]","顱底、咽旁間隙、咽後淋巴結 [[40214770 x]]"],
["口舌癌","顯影 MRI 較適合舌與口底 [[41669739]]","侵犯深度（DOI） [[41669739]]"],
["喉癌、下咽癌","CT 特異度較高；MRI 容易受移動影響 [[41361334]]","對軟骨侵犯較敏感，但發炎會混淆 [[28627987]]"],
["急性深頸部感染","Venous-phase contrast CT，從顱底到胸廓入口 [[40702317]]","眼眶、顱底、顱內併發症 [[40702317]]"],
["咀嚼肌間隙腫塊","CT 看下頜骨皮質與鈣化 [[23888350]]","肌肉、骨髓、神經周圍擴散 [[23888350]]"],
["膽脂瘤（cholesteatoma）","術前 CT [[39186104]]","non-EPI DWI 找殘留 [[39186104]]"],
["單側、非搏動性耳鳴","MRI [[38040471]]","聽神經瘤等耳蝸後病灶 [[38040471]]"]]},
{f:`<p>沒有併發症的牙源性、扁桃腺、鼻竇與中耳感染，不需要斷層影像。 [[40702317]] 急性鼻竇炎是臨床診斷；劇烈頭痛、眼球突出、視力改變或臉腫才要趕快做影像。 [[40702317]]</p>`},
{v:`<p>軟骨侵犯：一個 204 人的單中心研究中，CT 特異度較高（86.7% 對 70.0%），MRI 敏感度略高（80.0% 對 77.1%），而 20% 的 MRI 受移動影響。 [[41361334]]</p>`}]},
{id:"prot",t:"協定：先守住 T1WI without fat suppression",b:[
MP("hnmri_prot","fat","contrast","tradeoff","diffusion"),
`<p>頭頸的脂肪是天然的對比劑。在 T1WI without fat suppression，神經孔旁的白色脂肪消失，就是神經周圍擴散的第一個線索。 [[34255618]]</p>`,
{th:["序列","看什麼","重點"],tr:[
["T1WI without fat suppression","脂肪面、顱底骨髓、神經孔的脂肪 [[34255618 x]]","鼻咽癌建議協定的第一項 [[40214770]]"],
["Fat-suppressed T2WI","腫瘤、腺樣體的囊、復發或纖維化 [[40214770]]","鼻竇腫瘤偏暗，黏膜與分泌物很亮 [[40860819]]"],
["Post-contrast T1WI","腫瘤範圍、神經、硬腦膜 [[34255618 40860819]]","加 fat suppression；曲面與空氣旁容易失敗 [[W_grande]]"],
["DWI 加 ADC","細胞密度、復發、淋巴結 [[40214770 x]]","鼻咽用 b ≥800 s/mm² [[40214770]]"]]},
`<h3>依問題調整範圍</h3>`,
{th:["檢查","範圍與切厚"],tr:[
["鼻咽癌","顱底上方到 C3；T1WI without fat suppression、fat-suppressed T2WI、post-contrast T1WI、DWI [[40214770]]"],
["神經周圍擴散（perineural spread）","切厚 ≤3 mm、FOV ≤18 cm，再加 3D；術前 1 個月內 [[34255618]]"],
["聽神經瘤追蹤","High-resolution T1WI、T2WI 與 FIESTA／CISS；沒治療過的不需要顯影劑 [[41140421]]"],
["視網膜母細胞瘤（retinoblastoma）","3D heavily T2WI ≤0.5 mm；視神經 T1WI ≤2 mm；診斷後兩週內做 [[40770140]]"],
["顳顎關節（TMJ）","矢狀斜面與冠狀面，閉口加張口 [[35454054]]"]]},
{f:`<p>三種 fat suppression 要會換：spectral fat suppression 快、訊雜比高，但怕磁場不均；STIR 最均勻，但不能用在 post-contrast；Dixon 均勻、可用在 post-contrast，時間較長。頸部建議用 Dixon 或 STIR。 [[W_grande]]</p>`},
{v:`<p>請技術師把「T1WI without fat suppression」設成不能刪的序列。病人撐不住時，先保 T1WI、fat-suppressed T2WI、DWI，再做顯影。[[x]]</p>`}]},
{id:"art",t:"假影：吞嚥、假牙與空氣",b:[
MP("hnmri_art","artifact","fat","gradient","parallel"),
{lab:"fs"},
{th:["問題","怎麼發現","怎麼辦"],tr:[
["吞嚥、呼吸","沿相位方向的鬼影 [[W_huang]]","縮短時間、加 saturation band、放射狀取樣 [[W_huang]]"],
["假牙、牙套","黑洞、變形與旁邊的亮邊 [[W_harg]]","Spin echo、提高 bandwidth、薄切、STIR [[W_harg]]"],
["空氣與骨交界的 DWI 變形","顱底、鼻竇旁的假性高訊號，兩側對稱 [[W_lebi W_bali]]","non-EPI DWI [[39186104]]"],
["血管搏動","和血管同高、等距重複的影子，沿相位方向 [[W_huang]]","血流來的那一側加 saturation band，或換相位方向 [[W_huang W_pedi]]"]]},
{v:`<p>喉部 MRI 約 20% 受移動影響，而 CT 對軟骨侵犯特異度較高。 [[41361334]] 影像糊了就不要硬判 T4，建議補 CT。[[x]]</p>`}]},
{g:"判讀",id:"flow",t:"頸部 MRI 判讀順序",b:[
`<p>順序因人而異，重點是每次都一樣。以下是編者的順序。[[x]]</p><ol><li><b>病史</b>：內視鏡看到什麼、切片結果、p16／EBV、放療與手術日期。</li><li><b>T1WI without fat suppression</b>：比較兩側咽旁脂肪、翼腭窩、下頜骨髓、斜坡。</li><li><b>原發腫瘤</b>：Fat-suppressed T2WI 與 post-contrast T1WI，量最大徑。</li><li><b>往外走</b>：間隙、骨、軟骨、血管。</li><li><b>往上走</b>：神經孔、海綿竇、Meckel cave。</li><li><b>淋巴結</b>：咽後、level I–VI、腮腺。</li><li><b>意外</b>：甲狀腺、頸椎、肺尖、腦。</li><li><b>結論</b>：T 與 N，加上會改變手術或放療範圍的事。</li></ol>`,{ana:[["neck",{seq:"t1"},"頸部：axial T1WI，下頜枝高度（示意圖）"],["tbone",{seq:"t2"},"顳骨：coronal T2WI（示意圖）"]]},
{f:`<p>肌肉單側變亮先想「去神經」：急性期（<1 個月）T2WI 亮、腫、會顯影；慢性變成脂肪。然後回頭找那條神經。 [[34255618 x]]</p>`}]},
{id:"space",t:"頸部間隙：看咽旁脂肪被推到哪裡",b:[
`<p>咽旁間隙（parapharyngeal space）裡是脂肪、小唾液腺，偶爾有淋巴結。四周的腫塊會把脂肪推開，推的方向告訴你腫塊從哪裡來。 [[W_neck 18261527]] 正常時兩側要對稱。 [[10589174]]</p>`,
{lab:"space"},
{th:["腫塊來源","咽旁脂肪被推向","常見的病"],tr:[
["腮腺深葉（parotid deep lobe）","前內側 [[W_neck]]","Pleomorphic adenoma [[W_neck 29770262]]"],
["咀嚼肌間隙（masticator space）","後內側 [[W_neck]]","牙源性感染、肉瘤、神經周圍擴散 [[23888350]]"],
["頸動脈間隙（carotid space）","前方 [[W_neck]]","Paraganglioma、schwannoma、內頸靜脈血栓、頸動脈剝離 [[W_neck]]"],
["咽黏膜間隙（pharyngeal mucosal space）","外側 [[W_neck]]","鱗狀細胞癌、淋巴瘤、扁桃腺膿瘍 [[W_neck]]"]]},
{f:`<ul><li>咀嚼肌間隙包含四條咀嚼肌、下頜枝與 V3；上界連到卵圓孔（foramen ovale）。 [[23888350]]</li><li>這個間隙的惡性腫瘤可以邊緣清楚、被筋膜包住，看起來不兇，不能因此判良性。 [[23888350]]</li></ul>`},
{v:`<p>切片前先排除高血流病灶，特別是 paraganglioma 與血管瘤；咽旁間隙多數病灶可以用 CT 導引切片。 [[39631740]] 異位組織的訊號會和原來的器官一樣，追血管來源常能解答。 [[40111491]]</p>`}]},
{id:"node",t:"淋巴結",b:[
`<ul><li>短軸標準：外側咽後 ≥5 mm、jugulodigastric ≥11 mm、其他頸部 ≥10 mm。 [[21161030]]</li><li>有壞死或包膜外擴散，不管大小都算。 [[21161030]]</li><li>DWI 上正常淋巴結也會亮，ADC 本來就偏低，要一起看大小與形態。 [[W_chav]]</li></ul>`,
{f:`<p>咽後的假病灶：肥大的上頸神經節（superior cervical ganglion）。冠狀面是長條形，超過九成中間有一個點，ADC 比轉移淋巴結高（1.80 對 0.73 ×10⁻³ mm²/s）。 [[40214770]]</p>`},
{v:`<p>第九版把「影像明確的結外侵犯（ENE）」放進分期，但讀片者差異大，只有很確定才寫。 [[42599168]] PATHOS 試驗中，第二次複閱後一致性從 0.34 升到 0.88；懷疑時請同事再看一次。 [[41310164 x]]</p>`}]},
{g:"主題",id:"npc",t:"鼻咽癌",b:[
MP("hnmri_npc","diffusion","contrast","fat"),
{c:"40214770",th:["比較項目","鼻咽癌","腺樣體增生（adenoid hyperplasia）"],tr:[["對稱","不對稱；最準的一項（89.5%）","對稱"],["深部黏膜白線","局部中斷","完整"],["顯影型態","間隔消失或扭曲","一條一條直的間隔"],["T2WI","中等","常有小囊（41%）"]]},
{f:`<h3>T 分期（第九版）重點 [[41669725]]</h3><ul><li>T2WI：咽旁間隙，或翼肌、椎前肌等軟組織。 [[41669725]]</li><li>T3：明確侵犯顱底（含翼突）、鼻竇或頸椎。只有骨硬化不算。 [[41669725]]</li><li>T4：顱內、顱神經、下咽、眼眶、腮腺，或超過外翼肌的軟組織。 [[41669725]]</li></ul>`},
{v:`<h3>放療後：復發還是纖維化 [[40214770]]</h3><ul><li>復發：T2WI 中等、會顯影、擴散受限。纖維化：T2WI 暗、不顯影、不受限。 [[40214770]]</li><li>ADC 切點 887 ×10⁻⁶ mm²/s：敏感度 87.2%、特異度 94.1%。 [[40214770]]</li><li>斜坡或顱底新的骨髓訊號可能是放射傷害，可以持續多年。 [[40214770]]</li></ul>`}]},
{id:"oral",t:"口咽癌與口腔癌",b:[
`<ul><li>舌與口底：post-contrast T1WI 量的深度，和病理 DOI 最接近。水腫與發炎會讓它變深。 [[41669739]]</li><li>整體而言，MRI 量的舌癌深度平均比病理多 1.90 mm；接近分期切點時要寫出來。 [[38273911]]</li></ul>`,
{f:`<h3>HPV 有沒有關係：只能提示 [[38893224]]</h3><p>HPV 陽性較常見外突型原發、囊性淋巴結與較低的 ADC，但兩群重疊，不能代替 p16。 [[38893224]]</p>`},
{v:`<h3>口腔癌 T 分期（UICC 第九版）要量兩個數字 [[41669739]]</h3><ul><li>最大徑與 DOI。T1：≤2 cm 且 DOI ≤5 mm；DOI >10 mm 至少 T3。 [[41669739]]</li><li>T4b：咀嚼肌間隙、翼板、顱底，或包住內頸動脈。 [[41669739]]</li><li>DOI 從鄰近正常黏膜的基準線往下量，不是量腫瘤厚度。 [[41669739 x]]</li></ul>`}]},
{id:"lar",t:"喉與下咽",b:[
{th:["看哪裡","為什麼重要"],tr:[["聲門旁與會厭前脂肪（paraglottic、pre-epiglottic space）","侵犯就是 T3；在 T1WI 看脂肪有沒有變灰 [[W_t9lar x]]"],["甲狀軟骨","內側皮質是 T3，穿出去是 T4a [[W_t9lar]]"],["聲帶固定","固定就是 T3 [[W_t9lar]]"],["頸動脈、椎前筋膜","包住或侵犯是 T4b [[W_t9lar]]"]]},
{f:`<p>軟骨裡是腫瘤還是發炎：發炎的軟骨在 T2WI 比腫瘤亮，顯影也比腫瘤強；訊號和腫瘤一樣，才偏向侵犯。 [[28627987]]</p>`},
{v:`<p>聲帶麻痺（vocal cord paralysis）不要只掃脖子。CT 由中腦掃到主動脈弓與主肺動脈窗；有其他顱神經症狀時，用 MRI 看延腦、腦池與頸靜脈孔。 [[25315036]]</p>`}]},
{id:"sal",t:"腮腺腫塊",b:[
MP("hnmri_sal","diffusion","perfusion","contrast"),
{lab:"par"},
{c:"36160835",th:["腫瘤","T2WI","ADC（×10⁻³ mm²/s）","DCE"],tr:[["Pleomorphic adenoma","很亮、分葉、黑色包膜","高，平均 1.35–2.15","慢慢上升，幾乎不流失"],["Warthin tumor","低到中等；囊在 T1WI 亮","低，多半 <1.0","很早到頂，明顯流失"],["惡性腫瘤","細胞多時偏低、邊界不清","0.8–1.53","≤120 秒到頂，流失 <30%"]]},
{f:`<ul><li>亮、邊緣清楚、分葉、黑邊四項都有，對 pleomorphic adenoma 的特異度 95%，但敏感度只有 43.9%。 [[36160835]]</li><li>低惡性度黏液表皮樣癌（mucoepidermoid carcinoma）可以邊緣平滑、有 T1WI 與 T2WI 都亮的黏液囊，看起來像良性。 [[36160835]]</li></ul>`},
{v:`<p>Warthin 的 ADC 可以比惡性腫瘤還低，所以低 ADC 不能單獨判惡性。 [[17485257]] 手術前要寫：數目、淺葉或深葉、往外侵犯、淋巴結。 [[36160835]] 懷疑惡性時，再看莖乳孔（stylomastoid foramen）脂肪與面神經顯影。 [[34255618]]</p>`}]},
{id:"pns",t:"神經周圍擴散",b:[
MP("hnmri_pns","fat","contrast","tradeoff"),
{lab:"pns"},
{c:"34255618",th:["依序看","異常"],tr:[["1. 脂肪墊","翼腭窩、上頜竇後方、卵圓孔下方、莖乳孔的脂肪消失"],["2. 神經孔","變寬，或顯影過多"],["3. 神經","整條顯影，正常靜脈叢的「target」或「tram-track」消失"],["4. 神經節與海綿竇","Meckel cave、海綿竇顯影或變滿"],["5. 肌肉","急性去神經：T2WI 亮、腫、顯影"]]},
{f:`<ul><li>面神經在腦池段、內聽道段與近端顱外段顯影，一律可疑；膝狀神經節（geniculate ganglion）與鼓室段正常就可能顯影。 [[34255618]]</li><li>Adenoid cystic carcinoma 的發生比例最高。 [[34255618]]</li></ul>`},
{v:`<p>超過膝狀神經節或 Gasserian ganglion，文獻視為無法手術切除。所以報告要寫「最近端到哪裡」，不是只寫「有 PNS」。 [[34255618 x]] FDG PET 對它不敏感，懷疑時選 MRI。 [[41519917]]</p>`}]},
{id:"tb",t:"膽脂瘤與中耳",b:[
MP("hnmri_tb","diffusion","artifact","parallel"),
{lab:"chol"},
`<ul><li>膽脂瘤在 non-EPI DWI 很亮，ADC 低；2 mm 就有機會看到，不需要顯影劑。 [[27558789]]</li><li>假陽性：耳垢、高蛋白液體、非特異性發炎。 [[27558789]] 術後還有軟骨或骨移植、Silastic 片。 [[39186104]]</li></ul>`,
{f:`<p>慢性中耳炎懷疑顱內併發症（膿瘍、腦膜炎、乙狀竇血栓）時，CT 之外加做 MRI 與 DWI。 [[40901344]] 內耳發炎：3D CISS 上前庭或半規管的液體訊號局部消失。 [[40901344]]</p>`},
{v:`<p>術後追蹤（ESHNR）：後天性在術後 12 個月以後做第一次，先天性 18 個月以後，至少追 5 年。太早做，殘留太小看不到。 [[39186104 x]]</p>`}]},
{id:"cpa",t:"內聽道與小腦橋腦角",b:[
MP("hnmri_cpa","sequence","contrast","flow"),
{th:["病灶","線索"],tr:[["聽神經瘤（vestibular schwannoma）","占小腦橋腦角腦外腫塊 70–80%；強烈顯影；中大型會撐大內聽道 [[28546250]]"],["腦膜瘤","50–70% 有 dural tail；可以伸進內聽道，但較少撐大它 [[19119337]]"],["表皮樣囊腫（epidermoid）","T1WI 低、T2WI 高，不顯影；擴散受限 [[19119337 W_bali]]"],["蛛網膜囊腫","T1WI、T2WI 都像 CSF；用 FLAIR 與 DWI 和表皮樣囊腫區分 [[19119337]]"]]},
{f:`<p>人工耳蝸評估：一定要報告耳蝸神經有沒有。擴大的前庭導水管：中點 >1.5 mm。 [[34196909]] 看法：垂直內聽道的 oblique sagittal heavily T2WI。[[x]]</p>`},
{v:`<p>立體定位放射手術後不久變大，通常是水腫，很少代表失敗。 [[28546250]] 追蹤量最大線性徑就夠。 [[41140421]]</p>`}]},
{id:"sino",t:"鼻竇腫塊",b:[
`<p>CT 看骨頭，MRI 把 T2WI 偏暗的腫瘤和很亮的黏膜、積液分開。 [[40860819]]</p>`,
{c:"40860819",th:["病灶","MRI 線索"],tr:[["Inverted papilloma","T2WI 與 post-contrast T1WI 呈腦回狀"],["Juvenile angiofibroma","流空加亮的基質：「鹽與胡椒」"],["Mucosal melanoma","有黑色素時 T1WI 亮、T2WI 暗"],["Schwannoma","T2 target sign"],["Rhabdomyosarcoma","ADC 約 0.99 ×10⁻³ mm²/s，比鼻竇癌低"]]},
{f:`<p>硬腦膜厚度 ≥2 mm 或結節狀顯影，提示硬腦膜侵犯。 [[40860819]] </p>`},
{v:`<p>免疫低下病人的鼻甲在顯影後不亮（black turbinate），加上上頜竇後方脂肪混濁，要想到急性侵襲性黴菌。骨破壞可以很晚才出現。 [[23961027]] 要直接打電話通知。 [[22695992]]</p>`}]},
{id:"orb",t:"眼眶",b:[
MP("hnmri_orb","fat","diffusion","contrast"),
{c:"26518678 36292065",th:["病灶","線索"],tr:[["淋巴瘤","順著眼球塑形；ADC 多在 0.44–0.92"],["眼眶發炎","T2WI 等到暗；ADC 1.02–2.28"],["IgG4 相關疾病","T1WI、T2WI 都暗，強烈顯影"],["視神經鞘腦膜瘤","Tram-track 或甜甜圈狀，包在神經外"],["視神經膠質瘤","神經本身變粗，ADC 高"],["海綿狀血管畸形","從一個點開始顯影"],["Schwannoma","一開始就大片顯影"]]},
{f:`<p>ADC 1.0–1.15 ×10⁻³ mm²/s 當切點，一個研究的敏感度 95%、特異度 91%。 [[26518678]]</p>`},
{v:`<p>視網膜母細胞瘤：報告要寫視神經篩板後侵犯、大範圍脈絡膜或鞏膜侵犯、前房侵犯，這些是轉移與復發的危險因子。 [[21850471]] 松果體與鞍上也要掃到。 [[40770140]]</p>`}]},
{id:"jaw",t:"下頜骨與顳顎關節",b:[
{th:["病灶","線索"],tr:[["Ameloblastoma","膨脹，T2WI 高，有會顯影的隔膜或壁結節 [[31312967]]"],["Odontogenic keratocyst","扇形邊緣，常在下頜後方臼齒冠周圍，內部不顯影 [[31312967]]"],["淋巴瘤","ADC 非常低，0.4–0.7 [[28289810]]"],["Ewing sarcoma","明顯擴散受限，ADC 低於 0.9–1.0 [[28289810]]"]]},
`<p>顳顎關節（temporomandibular joint，TMJ）：閉口與張口都要掃。 [[35454054]] 閉口時，關節盤（disc）後帶應在髁突的 12 點鐘；往前超過 30 度就是前移。 [[35454054]]</p>`,
{v:`<p>放療後的下頜骨：放射性骨壞死在 CT 有骨侵蝕與碎裂；FDG 高不能拿來分辨復發。 [[25210280]]</p>`}]},
{id:"vas",t:"血管異常與感染",b:[
MP("hnmri_vas","flow","diffusion","contrast"),
{c:"32034537",th:["病灶","MRI"],tr:[["增生期嬰兒血管瘤（infantile hemangioma）","T2WI 亮、強烈顯影、有流空"],["靜脈畸形","T2WI 亮的管狀構造，延遲顯影；靜脈石幾乎可以確診"],["淋巴管畸形","跨間隙的囊；最多邊緣顯影；出血後有液面"],["動靜脈畸形","流空加早期靜脈顯影，沒有實質腫塊"]]},
`<p>膿瘍：T2WI 亮或等訊號、中央不顯影、ADC 低。 [[40702317]]</p>`,
{v:`<p>咽後水腫與膿瘍直徑較大，獨立預測需要加護病房；縱膈水腫預測住院較久。 [[34331114]] 先看氣道與縱膈，再量膿瘍。[[x]]</p>`}]},
{id:"post",t:"治療後的脖子",b:[
MP("hnmri_post","diffusion","contrast"),
{c:"41519917",th:["NI-RADS（原發部位）","意思","下一步"],tr:[["1","沒有復發證據","常規追蹤"],["2a","黏膜低度懷疑","直接看"],["2b","深部低度懷疑","短期追蹤"],["3","高度懷疑","切片"],["4","已知復發","臨床處置"]]},
`<p>MRI 上復發偏向 T2WI 中等、ADC 低於約 1.3 ×10⁻³ mm²/s；疤痕在 T1WI、T2WI 都暗。 [[41519917]]</p>`,
{f:`<p>皮瓣裡有脂肪是正常的。皮瓣內或邊緣出現會顯影、FDG 也高的結節，才可疑。 [[25210280]] 去神經的肌肉急性期也會亮、會顯影，不要當成復發。 [[34255618]]</p>`},
{v:`<p>第一次治療後 MRI 最難讀。口咽癌的研究中，MRI NI-RADS 一致性只有中等（κ = 0.53）。 [[41910910]] 鼻咽癌的研究中，第一次追蹤的 DWI 一致性比顯影好（κ = 0.79）。 [[40167934]] 所以先看 DWI，再看顯影。</p>`}]},
{g:"報告",id:"rep",t:"報告怎麼寫",b:[
`<ol><li>原發部位與大小；口腔癌加 DOI。 [[41669739]]</li><li>逐一寫會改變 T 的構造「有」或「沒有」侵犯。重要的「沒有」要明說。 [[22347937]]</li><li>神經周圍擴散：有沒有，往上到哪裡。 [[34255618]]</li><li>淋巴結：側別、大小、壞死、結外侵犯有多確定。 [[21161030 42599168]]</li><li>寫明用哪一版分期。[[x]]</li><li>結論：先寫主要診斷與分期，再給建議。 [[22347937]]</li></ol>`,
`<div class="rep" lang="en">Example (fictional) [[x]]

TECHNIQUE: MRI of the neck and skull base, including pre-contrast T1 without fat suppression, fat-suppressed T2WI, DWI/ADC and fat-suppressed post-contrast T1.

FINDINGS: 28 × 24 × 26 mm ill-defined mass in the deep lobe of the left parotid gland, with intermediate-to-low T2 signal and an ADC of 1.0 × 10⁻³ mm²/s. The left parapharyngeal fat is displaced medially. Fat in the left stylomastoid foramen is effaced, with abnormal enhancement along the mastoid segment of the left facial nerve. The left level IIA lymph node measures 13 mm in short axis, with central necrosis. The cavernous sinuses and Meckel caves are normal.

IMPRESSION:
1. Left deep-lobe parotid mass, highly suspicious for malignancy.
2. Perineural spread along the left facial nerve, extending proximally at least to the mastoid segment.
3. Metastatic left level IIA lymph node.
Recommend ultrasound-guided biopsy and multidisciplinary discussion.</div>`,
{v:`<p>需要立刻處理的發現，直接打電話，並在報告寫下時間與通知對象。 [[22347937 22695992]] 例如：氣道受壓、膿瘍、壞死性筋膜炎、侵襲性黴菌、海綿竇血栓。[[x]]</p>`}]},
{id:"quiz",t:"小測驗",b:[`<p>影像都是程式算出來的示意圖，影像右邊是病人左側。點圖可放大看構造名稱。</p>`,{quiz:[
{h:"左側無痛腫塊",s:"T1WI without fat suppression。咽旁脂肪被推向前內側，腫塊最可能來自？",im:[{c:"T1WI",seq:"t1",les:"parotid",r:20}],o:["頸動脈間隙","腮腺","咽黏膜間隙"],a:1,x:"腮腺深葉的腫塊把咽旁脂肪推向前內側。 [[W_neck]]"},
{h:"張口困難",s:"T1WI without fat suppression。這顆在哪個間隙？",im:[{c:"T1WI",seq:"t1",les:"mast",r:18}],o:["咀嚼肌間隙","頸動脈間隙","椎前間隙"],a:0,x:"位在翼肌與下頜枝旁，把咽旁脂肪推向後內側。這裡最常見的是牙源性感染。 [[23888350 x]]"},
{h:"60 歲吸菸男性，雙側腮腺結節",s:"Fat-suppressed T2WI 與 ADC。較像哪一種？",im:[{c:"Fat-suppressed T2WI",seq:"t2",fs:1,les:"parotid",kindL:"warthin",cysts:1},{c:"ADC map",seq:"adc",les:"parotid",kindL:"warthin",cysts:1}],o:["Pleomorphic adenoma","Warthin tumor","淋巴管畸形"],a:1,x:"T2WI 不亮、ADC 低，加上小囊。再看 DCE：很早到頂、明顯流失。 [[36160835]]"},
{h:"左臉麻半年，皮膚癌病史",s:"Fat-suppressed post-contrast T1WI。除了神經顯影，還有什麼異常？",im:[{c:"Fat-suppressed post-contrast T1WI",seq:"t1c",fs:1,pns:1,den:"new"}],o:["左側咀嚼肌急性去神經變化","左側腮腺炎","正常"],a:0,x:"V3 變粗顯影，它支配的咀嚼肌腫脹、顯影。要往上追卵圓孔、Meckel cave 與海綿竇。 [[34255618 23888350]]"},
{h:"Fat-suppressed post-contrast T1WI",s:"左臉有一片很亮。下一步？",im:[{c:"Fat-suppressed post-contrast T1WI",seq:"t1c",fs:1,fsbad:1}],o:["報告蜂窩性組織炎","和 T1WI without fat suppression 比對，再看 STIR 或 Dixon","建議切片"],a:1,x:"亮的範圍不照解剖界線，底下就是正常脂肪：脂肪抑制失敗。 [[W_grande]]"},
{h:"中耳術後 14 個月",s:"Non-EPI DWI。最可能是？",im:[{c:"Non-EPI DWI",fn:"tbone",seq:"dwi",les:"chol",r:7},{c:"ADC map",fn:"tbone",seq:"adc",les:"chol",r:7}],o:["肉芽組織","殘留或復發膽脂瘤","CSF 漏"],a:1,x:"DWI 亮而 ADC 低。肉芽組織 DWI 不亮，但會顯影。 [[27558789 x]]"},
{h:"鼻咽癌放療後 3 年",s:"右側鼻咽厚起來，T2WI 很暗、不顯影、DWI 不亮。最可能？",im:[],o:["復發","纖維化","淋巴瘤"],a:1,x:"T2WI 暗、不顯影、擴散不受限，三項都支持纖維化。 [[40214770]]"},
{h:"舌癌術前",s:"MRI 量 DOI 11 mm。報告該怎麼寫？",im:[],o:["直接寫 T3，不加註記","寫出數值，並說明 MRI 平均會高估約 2 mm，接近 10 mm 切點","MRI 不能量 DOI，不寫"],a:1,x:"統合分析中 MRI 平均高估 1.90 mm；這會跨過 10 mm 的分期切點。 [[38273911 41669739]]"}]},`<p id="score" aria-live="polite"></p>`]}],
labs:{
fs:{t:"互動：脂肪抑制與顯影，少一樣會怎樣",d:"左側咀嚼肌間隙有一顆會顯影的腫塊。試著把它藏起來，再想怎麼救。",view:`<canvas></canvas>`,
 ct:u=>u.chk("g","打顯影劑",true)+u.sel("m","脂肪抑制",[["none","不加"],["spec","Spectral fat suppression，成功"],["bad","Spectral fat suppression，左臉失敗"],["stir","STIR"]],"none"),
 pre:[["Pre-contrast T1WI",{g:false,m:"none"}],["Post-contrast，沒抑制",{g:true,m:"none"}],["Post-contrast，加抑制",{g:true,m:"spec"}],["抑制失敗",{g:true,m:"bad"}]],
 run(el,s){const st=s.m==="stir";SIM.neck(el.querySelector("canvas"),{seq:st?"stir":s.g?"t1c":"t1",fs:s.m==="none"||st?0:1,fsbad:s.m==="bad"?1:0,les:"mast",r:17,kindL:"malig"});
  return{out:st?(s.g?"<b class='big bad'>不要這樣用</b>STIR 會把顯影後變短的 T1 一起抑制掉，顯影可能反而變暗。 [[W_grande]] 這張示意圖是pre-contrast STIR。":"<b class='big'>STIR：最均勻的脂肪抑制</b>大視野、偏離中心、金屬旁都均勻。 [[W_grande]]"):!s.g&&s.m==="none"?"<b class='big'>腫塊灰、脂肪白：最清楚的邊界</b>這就是不能刪掉它的原因。 [[34255618]]":s.g&&s.m==="none"?"<b class='big bad'>顯影的腫塊變得和脂肪一樣白</b>邊界反而看不見。":s.m==="bad"?"<b class='big bad'>亮的是脂肪，不是病</b>範圍不照解剖界線。回去對 T1WI。 [[W_grande]]":s.g?"<b class='big'>脂肪變黑，顯影的腫塊跳出來</b>神經、硬腦膜與海綿竇也這樣看。 [[34255618]]":"沒打藥又抑制脂肪：對比很少，只用來當pre-contrast 對照。"}}},
space:{t:"互動：腫塊從哪裡來",d:"換來源與大小，注意白色的咽旁脂肪往哪裡移。影像右邊是病人左側。",view:`<canvas></canvas>`,ct:u=>u.sel("l","來源",[["none","正常"],["parotid","腮腺"],["mast","咀嚼肌間隙"],["carotid","頸動脈間隙"],["pms","咽黏膜間隙"]],"none")+u.rng("r","半徑（像素）",8,24,1,17)+u.sel("q","序列",[["t1","T1WI without fat suppression"],["t2","T2WI without fat suppression"]],"t1"),
 run(el,s){SIM.neck(el.querySelector("canvas"),{seq:s.q,les:s.l,r:s.r});return{out:{none:"先認出正常：兩側咽旁脂肪是對稱的三角形，外側是咀嚼肌間隙與腮腺，後方是頸動脈間隙。 [[W_neck 10589174]]",parotid:"脂肪推向前內側。莖突下頜通道與下頜後靜脈可以用來估計深葉和淺葉的界線。 [[W_neck]]",mast:"脂肪推向後內側。 [[W_neck]] 接著看下頜骨髓與卵圓孔。 [[23888350]]",carotid:"脂肪推向前方，內頸動脈常被往前推、內頸靜脈往後外側。Carotid body tumor 在分叉處，把內、外頸動脈撐開。 [[W_neck]]",pms:"脂肪推向外側。最常見的惡性腫瘤是鱗狀細胞癌。 [[W_neck]]"}[s.l]}}},
par:{t:"互動：腮腺腫塊三件事",d:"T2WI、ADC、time–intensity curve 一起看。",view:C4("Fat-suppressed T2WI","ADC map","T1WI without fat suppression","Fat-suppressed post-contrast T1WI")+`<div class="sv"></div>`,ct:u=>u.sel("l","腫瘤",[["pa","Pleomorphic adenoma"],["warthin","Warthin tumor"],["malig","惡性腫瘤"]],"pa"),refs:["36160835"],
 run(el,s){const o={les:"parotid",kindL:s.l,r:17,cap:s.l==="pa",cysts:s.l==="warthin",irr:s.l==="malig"};DR(el,"neck",[{...o,seq:"t2",fs:1},{...o,seq:"adc"},{...o,seq:"t1"},{...o,seq:"t1c",fs:1}]);el.querySelector(".sv").innerHTML=SIM.tic(s.l);
  return{out:{pa:"<b class='big'>亮、ADC 高、慢慢上升</b>黑色包膜與分葉更支持它。 [[36160835]]",warthin:"<b class='big'>不亮、ADC 低、很早到頂又明顯流失</b>ADC 低，但流失 ≥30%，和多數惡性腫瘤不同。 [[36160835]]",malig:"<b class='big'>邊界不清、ADC 中低、很快到頂但流失少</b>和前兩者都有重疊，要切片。 [[36160835 x]]"}[s.l]}}},
pns:{t:"互動：神經周圍擴散，看神經也看肌肉",d:"左側 V3。換序列與時間。",view:C4("T1WI without fat suppression","Fat-suppressed T2WI","Fat-suppressed post-contrast T1WI"),ct:u=>u.chk("p","V3 神經周圍擴散",true)+u.sel("d","咀嚼肌去神經",[["","沒有"],["new","急性（<1 個月）"],["old","慢性"]],"new"),refs:["34255618"],
 run(el,s){const o={pns:s.p,den:s.d};DR(el,"neck",[{...o,seq:"t1"},{...o,seq:"t2",fs:1},{...o,seq:"t1c",fs:1}]);return{out:(s.p?"神經變粗、顯影，旁邊的脂肪消失。 [[34255618]] ":"")+({"":"肌肉對稱。",new:"左側咀嚼肌 T2WI 變亮、腫、顯影。不要當成肌炎或腫瘤侵犯。 [[34255618 x]]",old:"左側咀嚼肌變小、被脂肪取代，T1WI 變亮，抑制後變暗。這是慢性去神經。 [[34255618 23888350]]"}[s.d])}}},
chol:{t:"互動：EPI 與 non-EPI DWI",d:"左側中耳。把病灶縮小，看哪一種技術先看不到。",view:`<canvas></canvas>`,fn:"tbone",ct:u=>u.sel("l","病灶",[["chol","膽脂瘤"],["gran","肉芽組織"],["wax","耳垢或高蛋白液體"],["none","沒有"]],"chol")+u.rng("r","直徑（mm，示意）",2,12,1,8)+u.sel("q","影像",[["epi","EPI DWI"],["non","Non-EPI DWI"],["adc","ADC map"],["t2","T2WI"]],"epi"),refs:["27558789","39186104"],
 run(el,s){SIM.tbone(el.querySelector("canvas"),{seq:s.q==="adc"||s.q==="t2"?s.q:"dwi",epi:s.q==="epi",les:s.l,r:s.r*.9});
  return{out:s.q==="epi"?"<b class='big'>顱底有亮帶與變形</b>空氣和骨頭旁的磁場不均造成，小病灶會被蓋掉。 [[W_lebi W_bali]]":s.l==="chol"?"<b class='big'>亮，ADC 低</b>Non-EPI 的變形少，切得薄，2 mm 的膽脂瘤也可能看到。 [[27558789]]":s.l==="gran"?"肉芽組織 DWI 不太亮，ADC 較高；顯影後會亮。[[x]]":s.l==="wax"?"<b class='big bad'>假陽性</b>耳垢與高蛋白液體也可以亮。請臨床先清耳道，並對照 T1WI。 [[27558789 x]]":"正常：中耳與乳突有空氣，是黑的。"}}}}};
