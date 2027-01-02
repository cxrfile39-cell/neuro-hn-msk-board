const SQ={t1:"T1WI",t2:"T2WI",pd:"Fat-suppressed PDWI",stir:"STIR",t1c:"Fat-suppressed post-contrast T1WI",ip:"In-phase",op:"Opposed-phase",dwi:"DWI",adc:"ADC map"};
const C4=(...a)=>`<div class="im">${a.map((t,i)=>`<figure><canvas class="v${i}"></canvas><figcaption>${t}</figcaption></figure>`).join("")}</div>`;
const DR=(el,f,l)=>el.querySelectorAll("canvas").forEach((c,i)=>SIM[f](c,l[i]));
const ZM=[158,92,2.6];
const PAGE={fn:"knee",ch:[
{g:"檢查前",id:"ask",t:"先有 X 光，再做 MRI",b:[
`<p>骨關節 MRI 一定要配 X 光讀。鈣化、小的撕脫骨折、骨膜反應，MRI 很容易漏。 [[38536461 29882050 x]]</p>`,
{th:["臨床情況","MRI 的位置"],tr:[
["急性膝外傷，懷疑內部損傷","適合做；一定要配 X 光，以免漏掉小的撕脫骨折 [[38536461]]"],
["慢性膝痛","X 光看不出原因時 [[38536461]]"],
["懷疑舟狀骨（scaphoid）骨折而 X 光正常","3–5 天內做 MRI 或 CT [[32175096]]"],
["骨腫瘤","X 光之後，看骨髓（marrow）與軟組織範圍 [[40409893 25005774]]"],
["糖尿病足","X 光之後的常用下一步 [[41193054]]"],
["薦腸關節炎","ESSR 列為首選 [[38459347]]"]]},
{f:`<p>鈣化性肌腱炎在吸收期會很像感染或腫瘤，甚至侵蝕骨頭。看到奇怪的水腫，先回頭找 X 光。 [[29882050]]</p>`},
{v:`<p>足部軟組織腫塊：＞5 cm、位在筋膜深層或穿過筋膜、復發，或超音波無法完全解釋，就做 MRI。 [[31161474]] 懷疑壞死性筋膜炎時，影像不能延後手術。 [[31001705]]</p>`}]},
{id:"prot",t:"協定：T1WI 加上對水敏感的序列",b:[
MP("mskmri_prot","tradeoff","fat","sequence","contrast"),
{th:["序列","看什麼","重點"],tr:[
["T1WI","骨髓、骨折線、脂肪、出血、肌肉脂肪浸潤 [[38536461 32999695]]","膝 MRI 的必要序列，PD 不能代替 [[38536461]]"],
["Fat-suppressed PDWI","半月板、軟骨、韌帶 [[38536461 x]]","TE 短，會有 magic angle [[26379323]]"],
["Fat-suppressed T2WI","水腫、肌腱撕裂、積液 [[38536461 32999695]]","TE 長，用來確認是不是真的 [[26379323]]"],
["STIR","大範圍、離中心遠、靠近金屬 [[34777990 W_grande]]","訊雜比較低；不能用在 post-contrast [[W_grande]]"],
["Dixon","一次給水、脂肪、in-phase、opposed-phase [[41663831]]","可以取代部分 T1WI 與 T2WI [[38536461]]"],
["Post-contrast T1WI","分囊腫與實質、滑膜、膿瘍、壞死 [[25005774 x]]","膝的 fat-suppressed T1WI 只在打顯影劑時用 [[38536461]]"]]},
`<h3>各關節的起點</h3>`,
{th:["關節","切面與大小"],tr:[
["肩","軸狀、冠狀斜、矢狀斜；3 mm，FOV 13–15 cm；手臂輕度外旋，不要內旋 [[32999695]]"],
["髖","FOV 15–20 cm，切厚 ≤3.5 mm，三個方向 [[33101554]]"],
["膝","三個方向，≤3 mm 較好，4 mm 可接受 [[38536461]]"],
["肌肉","切厚 <4 mm，小 FOV，痛點貼標記 [[33026534]]"],
["薦腸關節","至少四個序列：semicoronal T1WI、看侵蝕的軟骨序列、兩個方向的 STIR 或 fat-suppressed T2WI [[36769687]]"]]},
{f:`<p>MR arthrography：直接注入稀釋的 gadolinium，在 1.5–3 T 最佳濃度約 0.7–3.4 mmol/L。對關節面側的部分撕裂與盂唇較敏感。 [[32999695]] 遠端二頭肌腱用 FABS 姿勢（手肘彎曲、肩外展、前臂旋後）。 [[32999696]]</p>`},
{v:`<p>不要依申請單只看一個構造。ESSR 要求：不管適應症多窄，韌帶、半月板、軟骨、骨、滑囊、排列、軟組織都要評估。 [[38536461]]</p>`}]},
{id:"metal",t:"金屬旁邊怎麼掃",b:[
MP("mskmri_metal","artifact","fat","tradeoff","safety"),
{lab:"metal"},
`<ul><li>用 fast spin echo，不要用 gradient echo。 [[34777990]]</li><li>提高 receiver bandwidth、縮短 echo spacing、提高解析度。 [[16846766]]</li><li>脂肪抑制用 STIR 或 Dixon，不用 spectral fat suppression。 [[34777990 W_harg]]</li><li>SEMAC、MAVRIC 效果更好，但時間較長。 [[34777990]]</li></ul>`,
{c:"38900339",th:["人工髖關節旁看到","想到"],tr:[["T2WI 暗的分葉腫塊，有黑邊","Metallosis"],["亮的積液，加上暗而厚的滑膜與骨吸收","Particle disease"],["一層一層的亮滑膜（lamellated synovitis）","感染；特異度 97.5%，敏感度 26%"],["瘻管、骨水腫、淋巴結變大","感染"]]},
{v:`<p>能在 1.5 T 做就不用 3 T；鈦的假影比不鏽鋼與鈷鉻小。 [[W_krup]] 沒有看到 lamellated synovitis 不能排除感染，因為敏感度很低。 [[38900339 x]]</p>`}]},
{id:"magic",t:"Magic angle：假的肌腱病變",b:[
MP("mskmri_magic","relax","echo","artifact"),
`<p>膠原纖維排列整齊的構造，和主磁場夾約 54.7° 時，T2 會變長，在短 TE 影像變亮。 [[26379323 17260400]]</p>`,
{lab:"magic"},
`<p>分辨方法：看長 TE 的 T2WI。Magic angle 會消失或變淡；撕裂仍然很亮。 [[26379323]]</p>`,
{f:`<p>常見位置：棘上肌腱（supraspinatus）靠近止點處、二頭肌長頭腱關節內段。 [[26379323]] 半月板與盂唇是環狀的，也會有方向效應。 [[17260400]]</p>`}]},
{g:"判讀",id:"flow",t:"關節 MRI 判讀順序",b:[
`<p>順序因人而異，重點是每次都一樣。以下是編者的順序。[[x]]</p><ol><li><b>X 光與病史</b>：受傷機轉、手術史、痛點。</li><li><b>對水敏感的序列</b>：先看骨髓水腫與積液，猜機轉。</li><li><b>T1WI</b>：同一位置有沒有骨折線，或脂肪被取代。</li><li><b>韌帶</b>。</li><li><b>半月板、盂唇、軟骨</b>。</li><li><b>肌腱與肌肉</b>：水腫、脂肪、萎縮。</li><li><b>神經與血管</b>。</li><li><b>視野邊緣</b>：腫塊、淋巴結、另一側骨髓。</li></ol>
<p>骨髓水腫的分布就是受傷的腳印。沒有 T1WI 黑線，就沒有完整骨折。 [[32804284]]</p>`,
{ana:[["shoulder",{TE:30},"肩：oblique coronal fat-suppressed PDWI（示意圖）"],["knee",{},"膝：sagittal fat-suppressed PDWI（示意圖）"],["hip",{bw:1},"人工髖關節：coronal T1WI（示意圖）"]]},
{f:`<p>沒有外傷的骨髓水腫，想：壓力性傷害、骨壞死、接骨點炎、骨性聯合、夾擠、感染、腫瘤。 [[32804284]]</p>`}]},
{g:"主題",id:"shl",t:"肩：旋轉肌與盂唇",b:[
{c:"32999695",th:["比較項目","Fat-suppressed T2WI"],tr:[["肌腱病變（tendinopathy）","變亮，但沒有水那麼亮；沒有缺口"],["部分撕裂","局部像水一樣亮的缺口，只到一面"],["全層撕裂","缺口由關節面通到滑囊面"]]},
`<ul><li>關節面側的部分撕裂比滑囊側常見。 [[32999695]]</li><li>滑囊積液很多、關節卻幾乎沒有積液：要找滑囊側撕裂。 [[32999695]]</li></ul>`,
{f:`<h3>盂唇的正常變異 [[32999695]]</h3><ul><li>Sublabral recess（12 點鐘，最常見）：線條平滑，沿關節盂往內上彎，不超過二頭肌附著點後方。 [[32999695]]</li><li>Sublabral foramen：2 點鐘，最多 11%。Buford complex：前上盂唇缺如加粗的中盂肱韌帶，1.5–2%。 [[32999695]]</li><li>信號往盂唇實質裡走，才偏向 SLAP 撕裂。 [[26379323]]</li></ul>`},
{v:`<p>報告要能決定修不修得起來：撕裂的前後徑、回縮到哪裡、tangent sign、脂肪浸潤。矢狀斜面 Y 切面上，棘上肌沒有高過喙突尖到肩胛棘上緣的連線，就是 tangent sign 陽性。 [[32999695]]</p><p>凍肩（adhesive capsulitis）：喙肱韌帶下脂肪完全消失，特異度 100%，敏感度只有 32%。 [[27107871]]</p>`}]},
{id:"elw",t:"肘、腕",b:[
`<ul><li>腕外傷：fat-suppressed MRI  沒有骨髓水腫，就排除近期骨折。 [[35071978]]</li><li>舟狀骨隱匿性骨折：MRI 敏感度 94.2%、特異度 97.7%；CT 為 81.5%、96.0%。 [[42277387]]</li></ul>`,
{f:`<p>尺神經在肘部單純變亮，見於 60% 沒有症狀的人；要一起看粗細。 [[32999696]]</p>`},
{v:`<p>懷疑舟月韌帶不穩：先做正側位與壓力位 X 光或動態透視。韌帶與軟骨以 CT 或 MR arthrography 最準。 [[34100996]] 舟狀骨不癒合要看血流時，用顯影 MRI。 [[42277387]]</p>`}]},
{id:"hip",t:"髖：壞死、暫時性水腫、軟骨下骨折",b:[
MP("mskmri_hip","fat","contrast","relax"),
{c:"33101554",th:["疾病","關鍵徵象","備註"],tr:[["骨壞死（osteonecrosis）","T2 double-line sign，最多 80%","最多 40% 雙側，兩側都要掃"],["暫時性骨髓水腫","只有水腫，沒有局部缺損或軟骨下改變","6–12 個月會消失"],["軟骨下不全骨折","軟骨下 T1WI 黑線，周圍水腫","塌陷後可以和骨壞死一模一樣"]]},
{f:`<p>分不清時打藥：黑線以上靠關節面的那一塊，骨折會顯影，骨壞死不顯影。 [[26885391]]</p>`},
{v:`<p>老人跌倒、X 光正常仍不能走：單靠理學檢查不能排除髖部骨折，要加 CT 或 MRI。 [[40409883]] 只做 coronal T1WI 加 STIR 的短協定，準確度接近完整檢查。 [[32755182 29915937]]</p>`}]},
{id:"men",t:"膝：半月板",b:[
{lab:"men"},
`<ul><li>撕裂：訊號碰到關節面，連續兩張矢狀切面都有；只有一張，寫「可能撕裂」。 [[26883139]]</li><li>統合分析：內側敏感度 91.0%、特異度 87.7%；外側 78.5%、94.0%。 [[42048590]]</li><li>桶柄狀與放射狀撕裂要加看冠狀與軸狀；不要漏後根（posterior root）。 [[26883139]]</li></ul>`,
{f:`<ul><li>新的統合分析沒有發現「兩張以上」比較準；外側半月板用「碰到表面」加「形狀改變」敏感度最高。 [[42048590]]</li><li>外側盤狀半月板：中段冠狀面體部寬 ≥15 mm。薄切時不要再用「三個領結」。 [[42283751]]</li></ul>`},
{v:`<ul><li>歐洲共識：有足夠外傷史才寫「撕裂」，否則寫「病變（lesion）」。位置用前、中、後加內、中、外緣，不再用紅區白區。 [[38536461]]</li><li>外側後根撕裂多半是外傷性，常和 ACL 完全斷裂一起發生，也最常被漏掉。看到 ACL 斷，一定回頭看外側後根。 [[38536461]]</li></ul>`}]},
{id:"lig",t:"膝：韌帶、軟骨、髕下脂肪墊",b:[
{th:["構造","要點"],tr:[
["ACL","纖維本來就有條紋，不要當成部分撕裂；脛骨前移是間接徵象 [[38536461]]"],
["PCL","纖維看似連續也可能失去功能；短軸 ≥8 mm 代表完全撕裂 [[38536461]]"],
["Segond 骨折","脛骨外側小撕脫，95% 合併 ACL 斷裂 [[38536461]]"],
["Arcuate 撕脫","腓骨頭撕脫，合併 ACL 斷裂；T1WI 較清楚 [[38536461]]"],
["軟骨","以深度分：<50% 或 >50%；MRI 會低估 [[38536461]]"]]},
{f:`<ul><li>黏液樣退化：ACL 或 PCL 中間變亮，但纖維還在。 [[38536461 x]]</li><li>骨軟骨病灶（osteochondral lesion）：成人的骨片和母骨之間有一條高訊號線，鬆脫風險高。 [[38536461]]</li><li>Hoffa 脂肪墊外上角水腫，提示夾擠；但也可以沒有症狀。 [[27000624]]</li></ul>`},
{v:`<p>半月板旁囊腫、腓骨近端關節囊腫各有固定位置。位置奇怪的「囊腫」要打藥：滑膜肉瘤與黏液樣腫瘤也可以在 T2WI 全亮。 [[23479129]]</p>`}]},
{id:"ank",t:"踝與足",b:[
{c:"30662202",th:["韌帶","正常","重點"],tr:[["前距腓韌帶（ATFL）","2–3 mm","最弱，內翻最先斷"],["跟腓韌帶（CFL）","2 mm","接著斷；一起看腓骨肌腱"],["深層三角韌帶","6–11 mm，有條紋","外翻；條紋消失就是受傷"],["脛腓凹陷積液","高 5–7 mm","＞12 mm 提示韌帶聯合受傷"]]},
{f:`<p>急性撕裂：纖維模糊、彎曲或中斷，加水腫。慢性：變薄或變粗、不規則，沒有水腫。 [[30662202]]</p>`},
{v:`<p>正常的假病灶：兒童的紅骨髓、跟骨在跗骨竇處的血管痕跡、外踝的假影。 [[32804284]]</p>`}]},
{id:"mus",t:"肌肉",b:[
MP("mskmri_mus","fat","contrast"),
{c:"33169179",th:["樣子","想到"],tr:[["單一肌肉腫，之後有環狀顯影的積膿","Pyomyositis；最多 40% 侵犯多群肌肉"],["深層與肌間筋膜 >3 mm，有積液與氣體","壞死性筋膜炎（necrotizing fasciitis）"],["糖尿病人，大腿或小腿數條肌肉，常雙側","糖尿病肌肉壞死"],["瀰漫顯影，或 stipple sign","橫紋肌溶解；點狀代表壞死"]]},
`<p>運動傷害：羽毛狀（feathery）水腫是沿肌纖維間的積液。 [[33026534]] 第 1 級只有水腫、沒有纖維中斷；第 3 級要報告回縮多少。 [[30771029]]</p>`,
{v:`<p>厚筋膜裡不顯影，見於 86% 的壞死性、26% 的非壞死性筋膜炎。 [[31001705]] 皮下氣體只見於少數病人，沒有氣體不能排除。 [[33169179]]</p>`}]},
{id:"rhe",t:"發炎性關節與薦腸關節",b:[
MP("mskmri_rhe","contrast","fat"),
{c:"40341887",th:["手部 MRI","類風濕性關節炎","乾癬性關節炎"],tr:[["分布","橫排：同一排關節","縱排：一根手指全部；DIP"],["發炎位置","主要在關節內","關節外、接骨點、滑車也有"],["骨髓水腫","局部，靠近關節面","範圍大，可到骨幹"]]},
{c:"36769687",th:["薦腸關節","線索"],tr:[["中軸型脊椎關節炎","水腫多在關節中段；66.7% 有侵蝕"],["Osteitis condensans ilii","前側水腫加硬化，邊緣完整，常在產後；侵蝕 7.4%"],["感染","跨過解剖界線；關節旁肌肉水腫最有用"],["正常青少年","對稱，薦骨側較明顯"]]},
{f:`<p>30 歲以上健康人有 17.2% 符合「MRI 陽性」的水腫定義，但深或強的水腫很少。 [[36769687]]</p>`},
{v:`<p>報告要明說「整體支持或不支持 spondyloarthritis」，並寫有沒有侵蝕。一個調查中，只有 24% 的報告做到前者，48% 提到侵蝕。 [[41407432]]</p>`}]},
{id:"bone",t:"骨腫瘤",b:[
MP("mskmri_bone","contrast","diffusion","fat"),
`<ul><li>先看 X 光判斷侵襲性，MRI 看範圍。 [[25005774]]</li><li>T1WI 量骨髓範圍；fat-suppressed T2WI 或 STIR 看軟組織。T2WI 亮的病灶，顯影可分囊性與實質。 [[25005774]]</li><li>整根骨頭至少要有一張 T1WI，找跳躍病灶（skip lesion）。[[x]]</li></ul>`,
{f:`<ul><li>周圍水腫很大、病灶很小：想 osteoid osteoma、chondroblastoma、Brodie abscess。[[x]]</li><li>有液面時，用 T2WI 高訊號的流程判讀；出血會蓋住腫瘤。 [[35344076]]</li><li>Fibrous dysplasia 的 MRI 變化大又常顯影，靠 CT 或 X 光。 [[30484079]]</li></ul>`},
{v:`<p>SSR Bone-RADS：1 不用管、2 換一種影像、3 追蹤、4 切片或轉腫瘤科。 [[35344076]] 切片路徑常被腫瘤汙染，之後要一起切掉，所以切片前先和開刀的醫師決定路徑；顯影 MRI 可以指出還活著的部分。 [[25005774]]</p>`}]},
{id:"soft",t:"軟組織腫塊",b:[
MP("mskmri_soft","contrast","diffusion","fat"),
{c:"31161474",th:["徵象","想到"],tr:[["T2 target sign","神經鞘腫瘤，多半是 neurofibroma"],["一致很暗，貼著肌腱","Tenosynovial giant cell tumor"],["Fascial tail，T2WI 有暗帶","Fibromatosis"],["奇怪位置的囊腫狀腫塊","打藥：滑膜或黏液樣肉瘤"]]},
`<p>較可能惡性：＞5 cm、深部、不均勻、壞死或出血、邊界不規則、周圍水腫、早期不均勻顯影。 [[31161474]]</p>`,
{f:`<p>脂肪腫塊懷疑 atypical lipomatous tumor：＞11 cm、深部、隔膜 >2 mm、隔膜顯影或有結節。 [[39030374]]</p>`},
{v:`<p>顯影型態、DWI 與 time–intensity curve，良性與惡性都有重疊。 [[31161474]] 無法確定時就寫「未定」，並轉到肉瘤團隊。[[x]] 追蹤（ESSR 2024）：高惡性度一開始每 3–4 個月，低惡性度每 6 個月。 [[39694887]]</p>`}]},
{id:"mar",t:"骨髓：先看 T1WI，再看有沒有脂肪",b:[
MP("mskmri_mar","fat","diffusion","relax"),
`<p>正常紅骨髓在 T1WI 仍比椎間盤或肌肉亮，因為裡面有脂肪。比椎間盤暗，就要解釋。 [[39544475 29350635]]</p>`,
{lab:"marrow"},
{c:"39544475",th:["比較項目","偏良性","偏惡性"],tr:[["病灶中央有脂肪（bull’s-eye）","特異度 99.5%","—"],["T2WI／STIR 亮的外圈（halo）","—","對轉移特異度 99.5%"],["Opposed-phase 訊號下降","＞20%","<20%"]]},
{f:`<ul><li>ADC：取代骨髓的腫瘤多為 0.7–1.2，正常骨髓 0.2–0.65 ×10⁻³ mm²/s。 [[41663831]] </li><li>壓迫性骨折：骨質疏鬆 1.2–2.0，惡性 0.7–1.3 ×10⁻³ mm²/s，會重疊。 [[29350635]]</li><li>硬化性轉移在 DWI 是暗的，會漏。 [[39544475]]</li></ul>`},
{v:`<p>皮下脂肪也變得怪怪的，又像脂肪抑制失敗：想到惡病質的漿液性萎縮（serous atrophy）。23% 的病人因此被白白重做。 [[40537517]]</p><p>追蹤治療：ADC 與脂肪比例上升代表有效，下降代表惡化。 [[41663831]]</p>`}]},
{id:"inf",t:"骨髓炎與 Charcot 足",b:[
MP("mskmri_inf","contrast","fat"),
{c:"24273635",th:["比較項目","Charcot","骨髓炎（osteomyelitis）"],tr:[["水腫位置","關節旁、軟骨下","整段骨髓"],["骨皮質","完整","侵蝕"],["瘻管或膿瘍","沒有","有"],["皮下脂肪訊號","正常","消失"],["Ghost sign","沒有","有"]]},
`<p>從皮膚潰瘍往下追：潰瘍、瘻管、皮質、骨髓，連得起來才像骨髓炎。 [[31385060 x]]</p>`,
{f:`<p>Ghost sign：T1WI 上骨頭輪廓不見，顯影後又回來，提示 Charcot 足合併骨髓炎；準確度還沒有驗證。 [[31385060]]</p>`},
{v:`<p>MRI 沒有骨髓炎的徵象，陰性預測值 98%。 [[31385060]] T1WI 看骨髓脂肪有沒有被取代，這個序列不能省。 [[31385060]]</p>`}]},
{g:"報告",id:"rep",t:"報告怎麼寫",b:[
`<ol><li>先寫和申請單問題有關的發現，再寫其他。 [[22347937]]</li><li>撕裂：位置、大小、回縮、肌肉品質。 [[32999695]]</li><li>正常變異寫出名字。[[x]]</li><li>腫塊：大小、深度、和筋膜的關係。 [[31161474]]</li><li>不管適應症多窄，每個構造都要評估。 [[38536461]]</li><li>結論：回答原本的問題，少數鑑別診斷要排順序。 [[22347937]]</li></ol>`,
`<div class="rep" lang="en">Example (fictional) [[x]]

TECHNIQUE: Non-contrast MRI of the right knee with T1 and fluid-sensitive sequences in three planes.

FINDINGS:
Ligaments: Complete proximal ACL tear with anterior tibial translation. PCL, MCL and LCL are intact.
Menisci: Posterior root tear of the lateral meniscus, seen on coronal and sagittal images (ghost sign). The medial meniscus is intact.
Bone: Contusions of the lateral femoral condyle and posterolateral tibial plateau, without a T1 fracture line.
Cartilage: No focal defect. Moderate joint effusion.

IMPRESSION:
1. Complete ACL tear.
2. Lateral meniscus posterior root tear.
3. Pivot-shift pattern of bone contusion.
Recommend correlation with radiographs to exclude a Segond fracture.</div>`,
{v:`<p>ESSR 不建議膝 MRI 報告用「osteoarthritis」這個詞，因為它和臨床不相關；描述軟骨、骨贅與骨髓即可。 [[38536461]]</p>`}]},
{id:"quiz",t:"小測驗",b:[`<p>影像都是程式算出來的示意圖。點圖可放大看構造名稱。</p>`,{quiz:[
{h:"45 歲肩痛",s:"同一位置：TE 15 亮，TE 80 變暗。最可能是？",im:[{c:"PD，TE 15",fn:"shoulder",TE:15},{c:"T2WI，TE 80",fn:"shoulder",TE:80}],o:["全層撕裂","Magic angle","鈣化性肌腱炎"],a:1,x:"長 TE 就消失，是 magic angle。撕裂裡的水在長 TE 仍然很亮。 [[26379323]]"},
{h:"60 歲，舉手無力",s:"Fat-suppressed T2WI。最可能是？",im:[{c:"Fat-suppressed T2WI，TE 80",fn:"shoulder",TE:80,les:"full"}],o:["肌腱病變","部分撕裂，關節面側","全層撕裂"],a:2,x:"水的訊號由關節面通到滑囊面，滑囊也有積液。接著報告大小、回縮、肌肉品質。 [[32999695]]"},
{h:"扭傷後膝痛",s:"後角放大，兩張相鄰切面都一樣。怎麼報？",im:[{c:"Fat-suppressed PDWI，後角放大",les:"horiz",zoom:ZM},{c:"相鄰切面",les:"horiz",zoom:ZM,seed:9}],o:["正常","半月板內部退化，沒有碰到表面","半月板撕裂或病變，碰到關節面"],a:2,x:"訊號碰到關節面，而且連續兩張都有。外傷史不夠時，歐洲共識建議寫「病變」。 [[26883139 38536461]]"},
{h:"足球員，ACL 完全斷裂",s:"外側半月板後角切面。還有什麼？",im:[{c:"Fat-suppressed PDWI，後角放大",les:"ghost",zoom:ZM}],o:["Ghost sign：後根撕裂","Parameniscal cyst","正常"],a:0,x:"該有黑色三角形的位置是空的。外側後根撕裂常和 ACL 斷裂同時發生，也最常被漏。 [[38536461]]"},
{h:"70 歲背痛，乳癌病史",s:"T1WI 與 STIR。最該懷疑？",im:[{c:"T1WI",fn:"spine",seq:"t1",les:"met"},{c:"STIR",fn:"spine",seq:"stir",les:"met"}],o:["紅骨髓增生","轉移","Modic 第 1 型"],a:1,x:"多發圓形病灶，T1WI 比椎間盤還暗，不照終板分布。 [[39544475 x]]"},
{h:"同一個椎體病灶，想確認裡面有沒有脂肪",s:"In-phase 與 opposed-phase。怎麼解讀？",im:[{c:"In-phase",fn:"spine",seq:"ip",les:"focal",lf:.35},{c:"Opposed-phase",fn:"spine",seq:"op",les:"focal",lf:.35}],o:["訊號明顯下降，代表裡面有脂肪，偏良性","訊號下降代表惡性","這兩張不能看脂肪"],a:0,x:"水和脂肪在同一個像素裡才會互相抵銷。下降 >20% 偏良性。 [[35344076 39544475]]"},
{h:"人工髖關節，要看假體旁有沒有積液",s:"左圖是 spectral fat suppression。最好的改法？",im:[{c:"T2WI with spectral fat suppression",fn:"hip",fsm:"spec",bw:.4},{c:"？",fn:"hip",fsm:"stir",bw:1,les:"syn"}],o:["改用 gradient echo","改用 STIR 或 Dixon，並提高 bandwidth","改打顯影劑"],a:1,x:"金屬旁磁場不均，spectral fat suppression 會失敗，旁邊一圈假性變亮。 [[34777990 16846766 x]]"},
{h:"糖尿病足，中足腫熱，皮膚完整",s:"多個中足關節旁水腫，皮質完整，皮下脂肪正常。最可能？",im:[],o:["骨髓炎","Charcot 足","蜂窩性組織炎合併骨膿瘍"],a:1,x:"關節旁、軟骨下水腫加完整皮質，又沒有潰瘍或瘻管，偏向 Charcot。 [[24273635 31385060]]"}]},`<p id="score" aria-live="polite"></p>`]}],
labs:{
metal:{fn:"hip",t:"互動：金屬假影",d:"調整參數，讓假體旁邊的骨頭與積液看得見。",view:`<canvas></canvas>`,ct:u=>u.rng("bw","Receiver bandwidth（相對）",0,1,.1,.2)+u.sel("f","對比與脂肪抑制",[["none","T1WI，不抑制"],["spec","T2WI，spectral fat suppression"],["stir","STIR"]],"none")+u.chk("m","加 SEMAC／MAVRIC",false)+u.chk("l","假體旁有積液",true),
 pre:[["一般協定",{bw:.1,f:"spec",m:false}],["金屬協定",{bw:1,f:"stir",m:false}],["加 SEMAC",{bw:1,f:"stir",m:true}]],refs:["34777990","16846766"],
 run(el,s){SIM.hip(el.querySelector("canvas"),{bw:s.bw,fsm:s.f,ms:s.m,les:s.l?"syn":"none"});return{out:`<b class="big${s.f==="spec"?" bad":""}">${s.f==="spec"?"假體旁的亮圈是脂肪抑制失敗，會蓋掉積液":s.f==="stir"&&s.l?"積液看得見了":s.bw<.5&&!s.m?"黑洞大，旁邊有訊號堆積的亮邊":"黑洞變小，骨頭邊緣看得到"}</b>${s.m?"SEMAC／MAVRIC 修正跨切面的變形，但掃描時間較長。 [[34777990]] ":""}Bandwidth 加倍，訊雜比約降 30%，要用多次平均補回來。 [[W_huang W_harg]]`}}},
magic:{t:"互動：TE 與角度",d:"肩關節冠狀斜切面。主磁場是直的。拉 TE，再換成真的撕裂比一比。",view:`<canvas></canvas>`,fn:"shoulder",ct:u=>u.rng("te","TE（ms）",10,100,5,15)+u.rng("r","手臂角度改變（度）",-25,25,5,0)+u.sel("l","肌腱",[["none","正常"],["tend","肌腱病變"],["art","關節面側部分撕裂"],["full","全層撕裂"]],"none"),
 pre:[["正常，短 TE",{te:15,l:"none",r:0}],["正常，長 TE",{te:80,l:"none",r:0}],["全層撕裂，長 TE",{te:80,l:"full",r:0}]],refs:["26379323","17260400"],
 run(el,s){SIM.shoulder(el.querySelector("canvas"),{TE:s.te,rot:s.r,les:s.l});return{out:`<b class="big">${s.l==="none"?(s.te<40?"肌腱中段有一區變亮：magic angle":"變亮的區域消失了：不是病變"):s.l==="tend"?"變亮，但沒有水那麼亮，也沒有缺口":s.l==="art"?"缺口只到關節面":"缺口貫穿，滑囊也有積液"}</b>${s.l==="none"?"手臂轉動時，亮的位置跟著移，因為它只和纖維方向有關。 [[26379323 x]]":"拉長 TE，水仍然很亮。 [[32999695 26379323]]"}`}}},
men:{nolab:[1],t:"互動：半月板後角",d:"Fat-suppressed PDWI，矢狀切面。判斷訊號有沒有碰到關節面。",view:C4("整個膝","後角放大"),ct:u=>u.sel("l","後角",[["none","正常"],["horizin","內部訊號"],["horiz","水平撕裂"],["vert","垂直撕裂"],["bucket","桶柄狀撕裂"],["ghost","後根撕裂"]],"none")+u.sel("q","序列",[["pd","Fat-suppressed PDWI"],["t1","T1WI"]],"pd"),refs:["26883139","38536461"],
 run(el,s){const o={les:s.l,seq:s.q,fs:s.q==="pd"?1:0};DR(el,"knee",[o,{...o,zoom:ZM}]);return{out:{none:"一致的黑色三角形。 [[38536461]]",horizin:"<b class='big'>沒有碰到上緣或下緣</b>不算撕裂，可寫內部退化。 [[26883139 x]]",horiz:"<b class='big'>碰到關節面</b>再看下一張是不是也有。 [[26883139]]",vert:"<b class='big'>從上到下貫穿</b>縱向或放射狀要靠軸狀與冠狀面分。 [[26883139 x]]",bucket:"<b class='big'>後角變小，髁間多一條黑帶</b>找移位的碎片，可能造成關節卡住。 [[38536461 x]]",ghost:"<b class='big'>該有的三角形不見了：ghost sign</b>要在冠狀面確認後根。 [[38536461]]"}[s.l]}}},
marrow:{fn:"spine",t:"互動：脂肪比例決定骨髓的樣子",d:"改變病灶裡剩下的脂肪，看 T1WI 與 opposed-phase。",view:C4("T1WI","STIR","In-phase","Opposed-phase"),ct:u=>u.rng("f","病灶內脂肪比例（%）",0,60,5,0)+u.rng("m","正常骨髓脂肪比例（%）",20,80,5,55)+u.chk("h","亮的外圈（halo）",false)+u.chk("b","中央脂肪（bull’s-eye）",false),
 pre:[["轉移",{f:0,m:55,h:true,b:false}],["局部紅骨髓",{f:30,m:65,h:false,b:true}],["病人本來就貧血",{f:0,m:25,h:false,b:false}]],refs:["39544475","35344076"],
 run(el,s){const o={les:"focal",fat:s.m/100,lf:s.f/100,halo:s.h,bull:s.b};DR(el,"spine",["t1","stir","ip","op"].map(q=>({...o,seq:q})));const d=SIM.drop(s.f/100);
  return{out:`<b class="big">Opposed-phase 下降約 ${d}%：${d>20?"偏良性":"不能排除惡性"}</b>切點是 20%。 [[39544475 35344076]] ${s.f>=45?"脂肪超過一半時，再增加脂肪，下降反而變少；整團純脂肪不會下降。 [[W_grande x]]":s.m<35?"正常骨髓脂肪少時，病灶和背景都暗，T1WI 對比變差，要看 DWI。 [[41663831 x]]":"這是示意模型，實際數字受機器與 TE 影響。"}`}}}}};
