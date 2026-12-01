# 提示词库总表

> 2026-11-30 删除 `renwu-15`（油画棒蜡笔风格，原文截断无法使用），人物类 51 条 → 50 条，后续条目重编号。
> 大类按**产出物**划分；模型（Midjourney / NovelAI / SD / GPT / 通用）只是标签。

## 总目录

- [一、人物](#renwu)
- [二、场景](#changjing)
- [三、构图](#goutu)
- [四、周边](#zhoubian)
- [五、特效](#texiao)
- [六、插画](#chahua)
- [七、转译](#zhuanyi)
- [八、工具](#gongju)

<a id="renwu"></a>
## 一、人物

- [脸模 ×4（原 ai_face_prompts.md）](#renwu-1)
- [美妆博主日常（原 beauty_blogger_prompt.md）](#renwu-2)
- [精修五大词（原 portrait_refine_prompts.md）](#renwu-3)
- [红发少女角色渲染（温泉）（原 character_onsen_prompts.md）](#renwu-4)
- [夜黛系 · 艺术私房（暧昧氛围）真实女性](#renwu-5)
- [超幼态瓷娃娃系 · 随手拍（幼态脸成人）](#renwu-6)
- [潮流少女穿搭 · 手机写实写真](#renwu-7)
- [超宽幅真人 COS 写实摄影（3:1）](#renwu-8)
- [二次元角色转真人超写实摄影](#renwu-9)
- [现代客厅电影感室内写真](#renwu-10)
- [东方古典夜景写真（横屏 16:9 · 古风倚卧）](#renwu-11)
- [古风金饰数字绘画（英文提示词 · 9:16）](#renwu-12)
- [水汽镜面窄窗艺术人像（9:10）](#renwu-13)
- [日系Cosplay影棚写真｜哥特修女·暗黑圣女（9:16半身胸像·真人实拍）](#renwu-14)
- [2.5D 实景融合（现实照片 + 二维动漫角色）](#renwu-15)
- [暖橙红舞狮·迎光特写（negative prompt 版）](#renwu-16)
- [青蓝水折射·草帽窗边仰视（negative prompt 版）](#renwu-17)
- [半脸枝叶遮挡·单眼特写（NovelAI · 局部人脸）](#renwu-18)
- [Arcane 修女装·庭院石阶侧坐抽烟（NovelAI · 多画师加权）](#renwu-19)
- [超真实AIGC-A 室内窗边捧杯·午后树影（Midjourney）](#renwu-20)
- [超真实AIGC-B 蓝紫绣球花丛·俯视捧花（Midjourney）](#renwu-21)
- [超真实AIGC-C 秋日白桦林·转身回眸（Midjourney）](#renwu-22)
- [超真实AIGC-D 花圃天使·白羽翼光环（Midjourney）](#renwu-23)
- [超真实AIGC-F 樱花树下·仰望花瓣（Midjourney）](#renwu-24)
- [超真实AIGC-H 海边栏杆·逆风回眸（Midjourney）](#renwu-25)
- [超真实AIGC-M 夏日向日葵花田·仰头遮阳（Midjourney）](#renwu-26)
- [超真实AIGC-P 竹林小径·撑伞侧行（Midjourney）](#renwu-27)
- [2.5D厚涂角色三视图设定·橙红卫衣熊耳（Midjourney）](#renwu-28)
- [游戏风CG人物资产图｜三视图角色参考（Midjourney · 中文提示词 16:9）](#renwu-29)
- [林中男孩与浅蓝巨熊｜童话写实（Midjourney · 俄语原文）](#renwu-30)
- [宋代宫装女帝｜湖心亭听政·极致留白（Midjourney · 中文长提示词）](#renwu-31)
- [电影级 3D CGI 半身像｜象牙白丝衬衫·侧逆光（Midjourney · 9:16）](#renwu-32)
- [超真实AIGC 21:9-A 晨露少女·湿园珠镜（Midjourney）](#renwu-33)
- [超真实AIGC 21:9-B 紫藤少女·花棚垂帘（Midjourney）](#renwu-34)
- [超真实AIGC 21:9-C 萤火少女·夏夜溪园（Midjourney）](#renwu-35)
- [超真实AIGC 21:9-D 贝壳少女·浅滩珠光（Midjourney）](#renwu-36)
- [超真实AIGC 21:9-E 蝶翼少女·樱林落英（Midjourney）](#renwu-37)
- [超真实AIGC 21:9-F 水母少女·深水光柱（Midjourney）](#renwu-38)
- [超真实AIGC 21:9-G 琥珀少女·秋林金径（Midjourney）](#renwu-39)
- [MJ349-01 CRT故障美学 / 代码幽灵（@u7336349152）](#renwu-40)
- [MJ349-02 超写实人像 / 旅拍打卡（@xbxbkk）](#renwu-41)
- [MJ349-04 雕塑感时装 / 极简哥特潮玩（@u5993167493）](#renwu-42)
- [MJ349-08 昭和特摄 / 跨界混搭（@magamyrbulakh_1991）](#renwu-43)
- [MJ349-09 笔触人像 / 燃情现场（@AHK）](#renwu-44)
- [MJ349-11 赛璐璐动漫 / 机娘美学（@u7483534782）](#renwu-45)
- [MJ349-13 复古超现实 / 绅士与蒸汽朋克（@modmuzik）](#renwu-46)
- [佳能 EOS R6 · 真实人像摄影（非 AI 插画）](#renwu-47)
- [Q 版蜡笔涂鸦角色插画（角色名驱动）](#renwu-48)
- [《明日方舟》Q 版涂鸦插画（铅笔水彩）](#renwu-49)
- [雨后玻璃窗·水珠折射侧脸（NovelAI · Undesired content）](#renwu-50)

<a id="renwu-1"></a>
### 脸模 ×4（原 ai_face_prompts.md）

# AI 脸模提示词库

> 用途：AI 图像生成（人像 / 角色设定）的脸型风格提示词，方便后续直接调用。
> 说明：以下为「整理版（推荐用于生成）」，已修正原文录入错别字；如需对照原始文本见各条目末尾注释。

---

## 1. 天鹅脸（Swan Face）
**风格关键词**：大气、贵气、名媛、奢侈品牌模特感

**提示词**：
年轻女性，25 岁。非常大气的五官，绝佳容颜，绝世佳人。天鹅脸，修长脸型，优雅流畅的面部轮廓。高鼻梁，细长眼睛，清晰下颌线。五官比例精致，气质高贵冷静，带有名媛和奢侈品牌模特感。极简妆容，高级时尚杂志摄影，真实皮肤质感，柔和光影，电影感肖像。核心特征：长脸型、优雅轮廓、高鼻梁细长眼、清晰下颌线、贵气感。时尚潮流穿搭，人物正面看向镜头，纯浅灰色背景。

---

## 2. 鹿系脸（Deer Face）
**风格关键词**：清纯、邻家、温柔无害、灵动

**提示词**：
年轻女性，20 岁出头。绝佳容颜，绝世佳人。鹿系脸，圆润柔和的脸型。大而清澈的眼睛，湿润明亮的眼神。柔和眉眼，小而自然的鼻子，饱满苹果肌，自然唇形。温柔纯真气质，带有灵气和无害感。清透淡妆，真实皮肤纹理，柔和自然光，清新电影感肖像。核心特征：人物正面看向镜头，清澈大眼，清纯邻家妹妹，湿润眼神，柔和脸型，小巧鼻子，温柔无害感。休闲穿搭，纯色背景。

---

## 3. 狐系脸（Fox Face）
**风格关键词**：媚、狡黠、精明、危险魅力

**提示词**：
年轻女性，25 岁。绝佳容颜，绝世佳人。狐狸脸，精致小脸，尖下巴。眼尾明显上挑，狡黠灵动的眼神，眉眼距离偏近。鼻梁精致，唇形清晰，嘴角微微上扬，带有若有若无的微笑。妩媚又危险，聪明精明的气质。轻微妩气，精致眼妆，高级电影感人像，真实皮肤质感。核心特征：人物正面看着镜头，上挑眼尾、尖下巴，狡黠眼神，微笑唇，精致五官，魅惑感。时尚高定服饰，纯灰色背景。

---

## 4. 猫系脸（Cat Face）
**风格关键词**：清冷、疏离、灵动、轻微攻击性

**提示词**：
年轻女性，25 岁。非常大气的五官，绝佳容颜，绝世佳人。猫系脸，细长杏眼，眼尾微微上扬，清冷而警觉的眼神。小巧精致的脸型，干净下颌线，自然立体鼻梁，偏薄嘴唇。猫眼眼线，低饱和妆容。灵动又疏离的气质，轻微攻击性，高级时尚人像，真实皮肤纹理，电影感光影。核心特征：人物正面看着镜头，细长眼、眼尾上扬，清冷眼神，小巧脸型，轻微攻击性，灵动疏离感。时尚高定服饰，纯浅灰色背景。

---

## 调用建议
- 直接复制对应条目的「提示词」整段使用即可。
- 如需更强风格，可叠加通用后缀：`8k 分辨率，超写实摄影，85mm 镜头，浅景深，工作室灯光`。
- 背景色可按需求替换（浅灰 / 纯色 / 渐变）。

<a id="renwu-2"></a>
### 美妆博主日常（原 beauty_blogger_prompt.md）

# 美妆博主自然妆造日常出行照片提示词

> 用途：AI 图像生成，生成美妆博主风格的自然淡妆日常半身照。
> 风格：居家休闲、清纯淡妆、带美颜磨皮与美瞳、靠窗自然光、人像为主。

---

## 主体与构图
- 美妆博主的自然妆造日常出行照片
- **上半身照片**，**不露手**
- 人像占画面主要位置，背景露出少

## 服饰
- 偏居家休闲日常
- **露肩**
- 淡雅碎花连衣裙，淡色系

## 发型
- 发长到肩，自然下垂
- 头发自然柔顺，带抛光模糊感（柔焦）

## 妆容与五官
- 整体上偏清纯的淡妆
- 眼睛带了美瞳
- 鼻子锐度不高，开了美颜磨皮特效
- 轻微微腮红
- 嘴唇口红色号为 **Dior 999 哑光**
- 嘴唇偏薄，嘴角不明显，稍显冷淡
- 脸型有点肉，下巴不尖
- 眼神俏皮，自然不做作

## 场景与光线
- 室内窗帘前，白纱窗帘
- 靠窗，光线自然
- 背景露出少，人像为主

---

## 调用建议
- 直接整段复制使用即可。
- 可与脸模提示词组合（如「鹿系脸 + 美妆博主日常」）统一脸型气质。
- 若需强化「美颜磨皮」可追加：`beauty filter, soft skin, subtle retouching, polished hair, natural light selfie`。
- 注意：本提示词为肖像风格描述，需结合具体生成工具的人像模型使用。

<a id="renwu-3"></a>
### 精修五大词（原 portrait_refine_prompts.md）

# 转绘精修提示词（人物 / 去除 / 角色卡）

> 用途：AI 图像生成与图像精修的通用提示词集合。
> 说明：用户称作「五大词转绘精修提示词」，本轮已收 4 条（还差 1 条），可后续继续补充。

---

## 一、人物真实感提示词
保留人物原有五官特征与面部比例，仅做肤色均匀优化，保留真实皮肤肌理，超写实质感，可见毛孔细纹，轻微淡化痘印瑕疵，呈现自然真实肤质，杜绝假脸感。

## 二、主体无痕去除提示词
移除图中主体的元素及其阴影、反光和所有相关投影。主体原位置需根据周边环境自然填补（如延伸背景图案、延续材质纹理或还原原始表面），不留任何删除痕迹。画面中所有其他元素在位置、形状、色彩、细节等方面需 100% 保持不变。背景不变。

## 三、角色设定卡提示词
竖版韩系偶像角色设定卡，character profile，极简杂志风排版，纯白无影背景，高级轻奢版式，细分割线，信息模块化分区。

- **顶部**：超大衬线字体英文姓名标题，搭配中英文文艺标语，右上角标注编号 No.07
- **上半部分（三栏布局）**：
  - 左栏：基础信息区，标注姓名、职业、年龄、身高、生日、星座、外貌特征、气质关键词与星级评分
  - 中栏：人物三视图，同一人物外貌描述的年轻男生，身穿【具体服装描述】，标准站姿，分别展示正面、正侧面、背面全身立绘，韩系爱豆颜值，精致五官，皮肤通透，身材纤长比例优越
  - 右栏：6 格表情头像，同一人物的大头肖像，分别呈现平静、微笑、眨眼、认真、惊讶、思考六种表情，妆容统一
- **下半部分（四栏布局）**：
  - 第一栏：服装拆解平铺展示整套穿搭的所有单品，白底整齐排列
  - 第二栏：配饰展示，陈列耳饰、项链、发饰等搭配小件
  - 第三栏：细节特写，4 张小图分别展示眼睛、嘴唇、发丝、服装面料细节
  - 第四栏：**（待补充）** —— 原文「下半部分四栏布局」仅给到第三栏，第 4 栏内容缺失，请补充后使用

## 四、3D 国漫转真人提示词
将动漫人物转化为真实存在的人类形象，必须精准保留原动漫图片中的人物身份特征、脸部轮廓、五官比例、样貌气质、发型的写实摄影质感。

### 人物要求
- 转化为真实人类形象，脸部必须具有真实人类骨骼结构、自然面部轮廓、真实但好看的五官比例、真实皮肤质感、自然肤色、细腻皮肤纹理、真实眼睛反光、真实睫毛和眉毛细节
- 保留原图人物的脸型特征、五官气质和整体样貌印象
- **不要**保留任何二次元夸张比例、不要动漫大眼、不要塑料感、不要 AI 假脸

### 皮肤要求
- 真实摄影级别质感，但整体偏细腻、嫩、干净、自然、有轻微通透感
- 不要粗糙、不要颗粒过重、不要毛孔夸张、不要老化感、不要蜡像感、也不要过度磨皮
- 皮肤纹理清晰但克制，属高质量年轻肌肤真实质感：细腻、平滑、柔和、富有弹性，保留轻微真实纹理与自然明暗起伏
- 除非原角色本身设定明显年龄较大，否则不要生成成熟粗糙、松弛、厚重或沧桑的皮肤状态

### 发型要求
- 完全参考原动漫图的长度、刘海、发丝走向、层次、卷度、蓬松感和颜色，转化为现实中真实头发质感
- 有真实发丝细节、自然光泽、柔软蓬松感和真实物理垂坠感
- 不要像假发、不要僵硬、不要动漫块状头发

### 服装要求
- 严格参考原动漫图的款式、剪裁、颜色、图案、材质、装饰细节和穿着方式风格

### 画面风格
- 极致写实摄影风格，真实世界照片质感，电影级真实光影，高动态范围，真实镜头景深，真实空气感，真实环境反射，细节清晰，高分辨率，8K 超清，专业摄影构图
- 整体效果必须像现实世界中真实拍摄的人像照片，而不是动漫、插画、游戏 CG 或 3D 角色渲染图

### 构图要求
- 保持原图的画面构图、人物大小、镜头角度、景别、透视关系和主体位置
- 高清真实摄影效果

### 禁止内容
禁止动漫风、插画风、二次元风、3D 卡通风、游戏 CG 风、塑料皮肤、假人感、过度磨皮、皮肤粗糙过度、毛孔夸张、老化感过强、眼睛颜色错误、虹膜颜色偏差、五官变形、眼睛过大、脸部模糊、手指畸形、肢体扭曲、服装细节丢失、场景随意更换、背景虚假、光线不统一、明显 AI 感、低清晰度、过度美颜、过度锐化。

---

## 调用建议
- 一、二条为图像精修 / 编辑类，可直接用于支持 inpainting / 重绘的工具。
- 三条为角色设定卡生成，需先填入【具体服装描述】和人物姓名等信息再使用。
- 若补充完「五大词」剩余条目，可直接追加到本文件，我会同步更新索引。

<a id="renwu-4"></a>
### 红发少女角色渲染（温泉）（原 character_onsen_prompts.md）

# 红发少女角色渲染提示词（温泉场景）

> 用途：AI 图像 / 三视图生成，围绕同一红发少女角色。
> 说明：以下 3 条为一组，均围绕「图片卡」中的红发少女角色。

---

## 图片1 提示词
低角度镜头，背影视角。一位红发少女背对镜头，头戴巨大的红色蝴蝶结和带有发光圆环及金色角状装饰的华丽头饰。她坐在岩石边缘，背景是昏暗的金属大门，墙上挂着发出暖光的复古壁灯。前景是粗糙的岩石、苔藓和发光的蓝色小花，地面弥漫着白色雾气。电影级光影，体积光，边缘光，3D 渲染，游戏 CG 风格，虚幻引擎 5，高细节，8k，梦幻氛围。

## 图片换人物提示词
把第二张图片卡中的人物换成第一张的人物，其他不要改变。

## 三视图提示词
严格参考这张图片，生成人物的三视图。

---

## 调用建议
- 图片1 为角色设定基础图，建议先生成并定稿，再用于「换人物」「三视图」两条。
- 「换人物」需提供第二张图片卡；「三视图」需提供一张角色参考图。
- 可追加：`UE5, volumetric light, stylized 3D, cinematic, 8k` 强化渲染质感。

<a id="renwu-5"></a>
### 夜黛系 · 艺术私房（暧昧氛围）真实女性

> 用途：艺术私房 / 暧昧氛围写真，靠光影与材质营造性感张力，属可商用写真/时尚摄影范畴。
> 风格：真实摄影、伦勃朗单灯、真丝面料、低照度高氛围。
> 脸型基底：狐系脸（上挑眼尾、若有似无微笑、媚感）自创「夜黛系」。

```
真实感女性摄影，艺术私房风格，电影级人像。主体：一位 20 岁出头的年轻东亚女性，身材匀称、肩颈与锁骨线条优美，姿态松弛而自带慵懒的妩媚。面部为自创"夜黛系"：脸型小巧偏鹅蛋，下颌线清晰收束至微尖；鼻梁精致挺拔、鼻头圆润；眼睛继承狐系——眼型细长、眼尾明显上挑、内双略深，瞳仁清亮带湿润反光，眉眼距离偏近、眉峰微挑；唇形清晰饱满、嘴角噙一抹若有似无的浅笑，下唇略丰；整体气质介于狡黠与慵懒之间，暧昧而不轻浮。皮肤：真实摄影级质感，冷白皮透出自然血色，锁骨与肩头有细腻光泽，可见极淡毛孔与肌肤纹理，无蜡像感、无过度磨皮。发型：深棕微卷中长发，蓬松有空气感，半边掖于耳后、半边垂落遮住一侧颧骨，几缕碎发贴颈。表情：眼神半阖、目光似看非看地落向镜头外，唇角微扬，神色慵懒私密，像独处时被偶然撞见的瞬间。

服饰与姿态：身穿一件本白色真丝吊带睡裙，细肩带滑落至大臂上缘、露出整片肩颈与锁骨，裙身垂坠贴出身体自然曲线但不透不露；外搭同色真丝睡袍松垮披挂、未系带，布料随姿态滑落堆叠在腰侧，呈现真实丝绸光泽与褶皱。人物半倚于床头，后背靠枕、单膝立起、手臂自然横搭膝头，身体微微侧转面向光源，姿态放松而亲密，无刻意摆拍的性感。

场景：暖光卧室，床头一盏低亮度暖黄壁灯为唯一主光源，墙面与床品为雾灰与米白，背景虚化的木质床头与垂落的真丝衣角入景；空气中有轻微暖雾感，环境安静私密。

光线：单一暖黄点光源从人物右上方斜打，形成戏剧化的伦勃朗式三角光，受光面（半边脸、锁骨、肩）呈现柔和高光，背光面沉入柔和阴影，明暗交界顺滑无硬边；真丝面料反射出温润光泽，阴影区保留细节不过死。整体色温偏暖、低照度、高氛围。

摄影参数：等效 50mm 标准人像焦段、自然透视，f/1.6 大光圈极浅景深，焦点锁在眼睛、肩颈与面料渐次虚化；横构图、中近景（胸像至腰），相机略低于眼平、微仰拍拉长颈部线条；低 ISO 保留细腻质感，轻微暗角集中视线。

色彩与质感：低饱和暖调，雾灰、米白、暖黄、肌肤色为主，真丝高光作点睛；轻微胶片颗粒与柔光晕，保留真实摄影细节，不过度锐化、不商业精修。强调"私密、暧昧、高级"的氛围而非直白的性感。

negative prompt: 棚拍冷光, 过度磨皮, 塑料皮肤, 蜡像, HDR, 高对比, 动漫大眼, 二次元, 夸张滤镜, 浓妆艳抹, 商业时尚大片, 杂乱背景, 畸变, 多人, 文字, 水印, 低分辨率, 肢体畸形, 手指变形。
```

<a id="renwu-6"></a>
### 超幼态瓷娃娃系 · 随手拍（幼态脸成人）

> 用途：成年幼态脸女性真实感写真，强化幼态特征但锁定成年。
> 风格：手机随手拍 / 日常记录，强化幼态脸（短圆脸、大眼占比、短鼻短人中、高圆眉），明确成年、着衣、非性化。

```
真实感女性摄影，手机随手拍风格，日常记录式人像。主体：一位 24 岁的成年东亚女性，明确成年——身高约 160cm，成人女性匀称偏娇小身材、肩颈与腰线有自然女性曲线，无任何儿童化体态；此刻穿着奶白色宽松连帽卫衣与浅卡其居家短裤，赤脚盘腿，居家松弛状态。面部为强化版自创"超幼态瓷娃娃系"：脸型极短圆、长宽比偏小、双颊饱满婴儿肥明显、下颌线极圆润无下颌角折角、下巴短圆无尖；额头高而圆润、发际线低且自然；鼻梁极短小精致、鼻根低、鼻头圆润带明显肉感、鼻翼窄；眼睛占比极大、睑裂高而圆、明显平行双眼皮、黑瞳大而清亮带湿润反光、眼白少显幼态、眉眼距离很宽、眉毛高挑呈圆弧形、毛流细软；嘴唇极小巧、唇峰浅平、上唇薄下唇微丰、唇色淡粉，人中极短；整体五官集中、中庭偏短，气质纯净甜软、灵动无害，是"成年幼态脸"而非幼童。皮肤：真实摄影级、冷白皮透亮带自然血色，鼻头与脸颊轻微泛红、眼下极淡青影、可见细毛孔与肤质起伏，无蜡像感、无过度磨皮。发型：深棕齐肩内扣微卷、厚空气刘海几乎齐眉、两鬓碎发蓬松遮颧，发丝空气感强。表情：眼神明亮略带好奇直视镜头、像被突然叫到名字回头，唇角自然浅笑、神态毫无修饰。

姿态与动作：盘腿坐在木地板靠窗处，后背松垮倚着懒人沙发，双手捧一杯热饮靠近脸颊取暖，身体微微歪斜、毫无摆拍感，像室友随手抓拍的瞬间。

场景：普通现代住宅客厅角落，午后自然光从右侧纱帘透入，背景虚化的地毯纹理、散落靠垫与远处绿植，环境真实生活感、无布景痕迹。

光线：单一柔和漫射窗光，低对比、无硬阴影，受光面均匀柔亮，发丝与卫衣有细腻高光但不溢出；色温暖中性，阴影轻而冷。

摄影参数：手机等效 26mm 广角、自然透视不变形，f/2.2 浅景深、前景地板与背景轻微虚化而人物清晰；竖构图、中近景半身（头至腰），相机略低于眼平随手高度；自动曝光略偏高光、保留真实手机动态范围，边缘轻微计算摄影畸变与柔化颗粒，呈现真实快照质感。

色彩与质感：低饱和日常调，奶白、浅卡其、暖木、淡粉肤色为主；轻微胶片颗粒与柔光晕，保留真实摄影细节，不过度锐化、不商业精修。强调"普通家里一个未被修饰的真实瞬间"，自然、松弛、生活化。

negative prompt: 儿童, 未成年人, 幼童, 棚拍布光, 硬阴影, 过度磨皮, 蜡像感, 塑料皮肤, HDR, 高对比, 动漫大眼, 二次元, 夸张滤镜, 浓妆艳抹, 商业时尚大片, 杂乱背景, 畸变肢体, 多人, 文字, 水印, 低分辨率, 肢体畸形, 手指变形。
```

<a id="renwu-7"></a>
### 潮流少女穿搭 · 手机写实写真

> 用途：AI 图像生成，20 岁东亚少女的潮流穿搭（露脐短 T + 高腰毛边牛仔热裤 + 单腿过膝袜）手机写实写真。
> 风格：手机后置主摄 / 低机位仰拍 / 黄昏室内自然窗光 / 随手镜面自拍感，非商业棚拍。
> 备注：此段在原始素材中重复出现两次，内容一致，已去重仅归档一次。

主体：一名20岁的年轻东亚少女，身材纤细匀称，自然真实的人体比例，白皙自然的真实皮肤纹理，极长黑色直发，发丝顺滑柔软，长度延伸至胸部以下甚至腰部，少量自然碎发。

服装：上身穿白色贴身露脐短款T恤，短袖，短衣长，修身但不过度紧绷，袖口带简洁黑色条纹，胸前存在非常隐约、低对比度的英文字母印花，T恤下摆明显高于裤腰，接近胸部下方位置，完整露出腰腹和肚脐，衣服存在少量自然褶皱。 下身穿深蓝黑色高腰短款牛仔热裤，经典修身牛仔裤结构，具有真实五袋牛仔裤细节、清晰腰袢、前门襟银色金属纽扣与拉链、经典前口袋轮廓。面料为深色原牛仔布，低饱和深蓝黑色调，仅有轻微自然褪色与穿着痕迹，保持整体深色质感。短裤长度较短，覆盖大腿中上部，裤腿边缘采用未经锁边处理的真实原始毛边。毛边必须清晰可见，包含大量细密白色纱线、自然磨损、轻微毛须、不规则断裂线头以及纤维脱落结构，表现真实手工剪裁与长期穿着后的细节，而非整齐的机器包边。 右腿单独穿一只纯黑色大腿过膝袜，形成明显的不对称穿搭。袜口平整、具有自然弹性收紧效果，贴合大腿和腿部轮廓，哑光织物材质，细腻织物纤维可见。 另一条腿裸露，形成不对称穿搭。

动作与表情：人物自然站立，姿态慵懒放松。右手自然落在身体侧面；左手抬起靠近脸部，用手指和手掌自然遮挡嘴巴与部分脸颊，形成真实遮挡关系。脸颊轻微泛红，眼神直视镜头，但又微微低头，暧昧又局促。神情带有轻微害羞感，嘴角与眼神自然柔和，整体状态像日常生活中被随手拍到的一瞬间，而非刻意摆拍。身体轻微向一侧倾斜形成自然S形站姿，腰腹自然舒展。

场景： 极简室内环境，浅灰褐色哑光墙面，干净克制，深色家具与木色镜框位于背景，真实生活化卧室环境仅通过墙面、空间比例与柔和背景虚化暗示安静的居家私密环境，不抢夺人物主体注意力。

构图与镜头：24mm等效焦距，竖幅9:16构图，低机位轻微仰拍，中景偏近距离构图。取景从头部至大腿下方，普通手机后置主摄1倍视角。人物位于画面中央偏右位置，保留适量环境负空间。右手手臂、腰线与躯干形成自然的视觉引导关系，使视觉重点集中在腰腹曲线以及服装搭配。广角镜头产生轻微、自然的近距离透视感，但避免夸张人体变形。浅景深，人物清晰，背景柔和虚化。

光线：黄昏时分的室内自然窗光，主光来自人物左前方约45度，并带轻微侧逆光效果。面部、胸腹与腰线形成柔和而自然的明暗渐变，阴影柔软、没有生硬边缘。墙面获得均匀的灰褐色漫反射光，环境整体亮度偏低但保留丰富暗部细节。光线呈微弱灰调暖色倾向，避免过度橙黄；皮肤高光自然柔和，保留真实皮肤纹理与细微阴影，使腹部线条通过真实光影自然呈现，而不是依靠夸张锐化。

摄影风格：室内低照度环境，自然自动曝光，轻微数字噪声，细微JPEG压缩感，轻微运动模糊，低饱和暖灰色调，柔和室内暖白光，人物亮度略高于背景，深色家具与木色镜框位于背景，真实生活化卧室环境，随手镜面自拍感，非商业棚拍，真实手机摄影质感，高度自然，高真实度。

<a id="renwu-8"></a>
### 超宽幅真人 COS 写实摄影（3:1）

> 用途：AI 图像生成，超宽幅 3:1 横向真人 COS 写实摄影（《电锯人》玛奇玛，纯白无缝影棚棚拍质感）。

超宽幅横向真人 COS 写实摄影，纯白无缝影棚背景。画面主体为《电锯人》中的玛奇玛（Makima），明确为成年女性，保留她标志性的橙红偏赤褐色长发、整齐平刘海、粗长辫子、冷静克制且略带压迫感的成熟气质。五官精致自然，肤色白皙，眼神平静，微微侧脸看向前方。
人物穿玛奇玛经典职场造型的现实化版本：白色长袖衬衫，黑色窄领带，黑色高腰修身短裤，半透明黑色连裤袜，黑色尖头漆皮高跟鞋。整体效果是高质量真人 COS 摄影，不要廉价 cosplay 感，服装材质真实自然，略带高级时尚棚拍质感。
玛奇玛侧卧在白色地面上，身体横向铺满画面，头部位于画面右侧，双腿自然向左侧伸展并微微交叠，形成修长流畅的横向线条。一只手肘撑地支起上半身，另一只手轻轻托着一条极其夸张、超长的焦糖烤制长条酥皮点心。点心从画面最左端横向贯穿整个画面，一直延伸到她嘴边，形成强烈视觉冲击与轻微荒诞感。她正轻轻咬住长条点心的一端。
这条超长点心应具有真实食物摄影质感：金黄色酥皮，表面覆盖焦糖化奶油馅，带有不规则深褐色烘烤斑点，边缘酥脆分层清晰，长度夸张但外观自然，视觉上像超现实版本的法式长条酥皮派。
整体采用极简高级影棚摄影风格，高调白色布光，柔和均匀漫射光，阴影很浅，背景干净无杂物。摄影效果偏时尚 editorial，高级、克制、干净，人物完整全身入镜，低机位接近平视，强调长腿线条、白底留白、超宽横构图与"超长点心"横贯全画面的幽默感与记忆点。真实摄影质感，高清细节，皮肤自然，丝袜与漆皮高跟鞋质感清晰。
画幅建议：超宽横幅，3:1。

<a id="renwu-9"></a>
### 二次元角色转真人超写实摄影

> 用途：AI 图像生成，把参考图中的二次元角色转换为真人超写实摄影（保留姿势、构图、服装、发型发色与瞳色）。

真人摄影照，将参考图中的二次元角色转换为真人，保留原图姿势、构图、服装设计、发型、发色、肤色和瞳色，真实人类皮肤，皮肤光滑无毛孔，自然妆容，真实发丝，布料纹理，85mm镜头，f/1.8，浅景深，RAW照片，超写实，8K，高细节。

<a id="renwu-10"></a>
### 现代客厅电影感室内写真

> 用途：AI 图像生成，现代高档住宅客厅中的电影感室内生活写真（真实纪实人像 / 低饱和冷灰电影调色）。

主体： 一名20岁东亚少女，身材纤细匀称，皮肤白皙细腻，黑色中长发自然扎成低位发髻，额前垂落自然黑色刘海与少量碎发。穿着黑色短袖衬衫、黑白或深浅灰相间的斜纹领带，灰色高腰缎面紧身短裙，脚穿黑色高跟鞋，红色鞋底清晰可见。整体造型简洁、现代、成熟。

构图： 竖幅构图，摄影机位于人物后方偏左侧，略低于人物肩部高度，采用三分之二背面视角，人物坐在画面中央偏右的白色布艺沙发上，占据主要画面面积，但保留完整室内环境，人物背部、腰部、臀部和腿部形成主要视觉线条，头部回转面对镜头。

动作： 人物侧坐在沙发上，身体朝右侧。双臂抬过头顶，一只手轻轻扶住头发，另一只手弯曲于手侧，两条手臂形成自然弧线，人物头部微微转回摄影机方向，透过刘海和手臂形成的间隙看向镜头，表情自然、略带若有所思的感觉。

地点： 现代高档住宅客厅，低饱和灰色粗织布艺沙发，灰色靠垫，深灰墙面，落地窗，厚重深灰窗帘，现代极简墙面装饰，黑色现代壁灯，左侧低矮家具，深色木质地板。真实住宅空间，环境整洁但不刻意布置成摄影棚。

风格： 电影感室内生活写真，低调高级，真实纪实人像，现代时尚摄影，自然抓拍感，低饱和冷灰色电影调色，高度写实，照片级真实材质，细腻真实皮肤纹理，自然发丝，真实织物纹理，克制的高级感。

相机： 全画幅，50mm标准镜头，f/2.8，1/125s，ISO 800。摄影机距离人物3.5米。人物眼睛和脸部为主要焦点，主体清晰锐利，背景轻微虚化但仍然能够辨认室内环境，避免明显广角畸变。

布光： 室内自然窗光，从侧前方进入，经过窗帘柔化形成大面积漫射光，人物皮肤和手臂具有柔和高光，背部、裙摆和沙发自然进入阴影，低反差柔光，轻微轮廓分离，不使用明显棚拍闪光灯，不产生生硬阴影。

色彩： 整体冷灰、深灰、黑色、低饱和色调，肤色保持自然柔和偏暖，黑色服装保留丰富暗部细节，灰色沙发呈现真实纤维纹理，红色高跟鞋底成为画面中少量醒目的视觉色彩，轻微电影颗粒，柔和高光，丰富暗部层次，真实数码摄影质感。

<a id="renwu-11"></a>
### 东方古典夜景写真（横屏 16:9 · 古风倚卧）

真人商业时尚摄影质感，超清晰画质，东方古典幻想夜景写真，清冷、妩媚、静谧、梦幻，整体呈现高级古风电影感与轻奢人像摄影质感。

## 构图
横屏 16:9 构图，人物以横向姿态完整展示全身，头部位于画面左侧，双腿向画面右侧延伸，身体长轴沿画面水平方向展开，从头顶至鞋尖完整入镜，人物占据画面下半部主要视觉区域。

## 人物姿势
人物侧身倚卧在古建筑室外石阶上，上半身微微抬起并向镜头方向倾斜，左侧手肘支撑身体，躯干形成自然 S 形曲线；腰胯轻微侧转，一条腿位于上方并自然交叠，双腿向右侧充分伸展，腿部线条修长舒展。

## 手部动作
靠近镜头一侧手臂弯曲，手指轻触唇边附近并自然拈起一小段轻纱，动作轻柔克制；另一只手自然支撑身体或隐藏于身体后侧，手指放松，不做僵硬摆拍动作。

## 神态
头部轻微下压并稍向镜头偏转，目光直视镜头，眼神柔和而带轻微挑逗感，嘴角形成若有若无的浅笑，整体表情慵懒、妩媚、自信而克制。

## 身体状态
肩颈放松，腰部自然收紧，胯部微抬，腿部保持伸直但不过度绷紧，脚尖自然延伸，使整个身体形成从左上向右下缓慢展开的流畅曲线。

## 背景场景
中式古典楼阁夜景，人物位于临水建筑或观景廊亭的石阶前沿，周围可见深色木质立柱、雕花栏杆、格栅窗与垂落轻纱，建筑结构精致但不过度繁复。

## 远景
背景为层叠古建筑群与远山夜色，屋檐轮廓逐渐向远处递减，局部窗户与廊桥散布温暖灯火，远景轻微虚化，形成明显空间纵深。

## 自然元素
画面右上与人物后方分布大片盛开的白色或浅粉色花枝，花枝自然向画面中央探入；地面与石阶零散落有少量花瓣，增强柔美与浪漫氛围。

## 天空
深蓝灰色夜空中悬挂一轮清晰圆月，位置靠近画面上方中央偏右，月亮作为远景视觉锚点，与人物形成斜向构图呼应。

## 道具
人物身旁摆放一只小型浅色陶瓷酒壶或茶壶，附近散落少量花枝与花瓣；画面左右边缘可加入传统暖色宫灯或木质灯笼作为辅助环境道具。

## 光影
整体为冷调月夜环境光与极弱暖色灯笼光混合，人物主体获得柔和均匀的低对比度补光，面部与身体无强烈硬阴影，远景灯光保持柔和虚化，营造安静朦胧的夜色层次。

## 肤质
哑光吸光原生肌肤，保留细微自然毛孔肌理，全脸与身体皮肤无明显油光、镜面高光或塑料反光，整体细腻柔和，保持真实相机肌肤质感。

## 镜头
真人实拍风格，索尼 A7M4，85mm 定焦镜头，中低机位平视拍摄，人物与镜头距离适中，轻微浅景深，主体清晰，背景逐级虚化。

## 整体效果
月下古楼、花枝、石阶、圆月与暖灯共同构成静谧东方夜景，人物横向舒展占据主要画面，姿态慵懒妩媚但不过度夸张，整体性感、优雅、克制、具有高级古风商业写真的完成度。

<a id="renwu-12"></a>
### 古风金饰数字绘画（英文提示词 · 9:16）

a digital painting of a young east asian woman with dark hair and bangs, adorned in ornate ancient chinese attire.

she wears an elaborate gold headpiece featuring filigree work, pearls, and hanging tassel beads, along with matching dangling gold earrings and layered necklaces. a sheer, beige embroidered lace veil drapes over her head, partially covering the left side of her face and shoulder.

she wears a light green and pink embroidered robe with delicate metallic patterns.

the muted, beige background displays soft floral patterns, including large pink peonies in a traditional chinese painting style.

a small red seal stamp is visible in the lower left corner.

--ar 9:16

<a id="renwu-13"></a>
### 水汽镜面窄窗艺术人像（9:10）

以一位成年女性为主题，创作一张具有高级作品集封面秩序感的艺术人像，画幅比例 9:10。

核心概念是一面被水汽覆盖的镜面上，刚刚擦出一道狭长、清晰的窄窗，观者只能透过这道窗口窥见人物的局部，其余画面隐没在雾气、凝结水珠、柔和折射与朦胧失焦之中。

主体偏离画面中轴，以不对称构图呈现。女性身处安静的现代浴室或梳妆空间，穿着简洁优雅的白色浴袍或素色居家服，姿态自然放松，神情平静。窄窗仅清晰呈现面部、眼神或肩部以上的局部，其余部分被雾面自然遮蔽。

画面具有真实细腻的镜面水雾质感，包括凝结水珠、细密雾滴、指尖擦拭痕迹、局部清洁路径与边缘折射。清晰窗口内保留自然皮肤纹理和真实光影，窗口外逐渐过渡为乳白雾面、低对比轮廓和柔焦暗部。

以低饱和灰蓝、雾白、暖灰和深石墨色为主，少量柔和暖光映照人物面部。简洁背景、柔和侧光、自然阴影、浅景深与细腻玻璃反射，营造电影般的真实质感。

采用现代无衬线字体，以白色或近白色呈现简短粗体标题、角落编号、日期、档案标签和底部微型注释，形成极简技术档案式版式。文字避开人物面部和清晰窗口。

仅擦开的窄窗保持高清细节；标题和编号略带雾面质感但清晰可读；其余人物轮廓、背景与边缘信息逐渐融入雾气。

整体呈现高级艺术人像摄影、极简编辑设计、静谧电影氛围、朦胧诗意与现代美学作品集封面感。

严格约束：成年女性；不使用高饱和装饰、夸张特效、杂乱背景、错误文字、水印或拼图。

<a id="renwu-14"></a>
### 日系Cosplay影棚写真｜哥特修女·暗黑圣女（9:16半身胸像·真人实拍）

> 模型：通用文生图（含独立 `negative prompt:` 段，适用 Stable Diffusion / GPTimage 等；**非 Midjourney**）
> 用途：日系 Cosplay 影棚写真 · 哥特修女 / 暗黑圣女主题 · 9:16 竖版半身胸像 · 真人实拍质感。白色缎面修女头纱（扇贝裁边 + 镂空刺绣带）与黑色双层缎面荷叶边的强黑白纵向对比，可作造型 / 服装结构参考卡。

日系 Cosplay 影棚写真，哥特修女 / 暗黑圣女主题，9:16 竖版半身胸像，高清 4K，真人实拍，非动漫、非插画、非 3D 渲染、非游戏 CG。
【主体】明确成年的东亚女性，二十岁出头，身形纤细，肩颈线条修长。面部是精致但仍是真人的骨相：脸型小巧偏鹅蛋，下颌线柔和收束，鼻梁细直、鼻头圆润，唇形小巧饱满；妆容为日系 Cosplay 精致妆，底妆白皙通透但保留真实皮肤纹理，苹果肌大面积淡粉腮红向眼下自然晕开，浅粉色眼影、细长眼线、根根分明的睫毛与淡淡卧蚕，浅棕偏琥珀色美瞳带湿润反光，眉色浅粉棕、眉形平缓，唇色淡玫瑰粉、唇纹清晰；眉心正中一枚极小的深色花钿装饰。表情平静、略带疏离，眼神直视镜头，嘴唇自然闭合，没有夸张笑容。
【发型】淡粉金色（pastel pink-blonde）超长直发，发根略深、发尾渐浅泛粉，发丝顺滑柔软、带细腻光泽；厚重齐刘海平切至眉上，两侧各有一缕较长的鬓发垂至胸前，其余长发从头纱下披散到腰部以下，垂落在身体正面形成一条柔和的浅色纵向线条。
【头纱与头饰】一顶白色缎面修女式头纱罩住头顶与后脑，前额露出齐刘海，两侧垂片顺着脸颊与肩部垂落至胸口；头纱边缘为连续的扇贝形 / 花瓣形波浪裁边，层叠圆润；垂片下段有一道横向镂空刺绣装饰带，由连续的 X 形与十字形小纹样组成，露出细致织物孔洞；缎面呈柔和珍珠白光泽，有自然褶皱与厚度。画面左上方立着一枚细长的黑色哥特十字架道具，作为暗色视觉锚点，与白色头纱形成黑白对比。
【服装】象牙白高领立领长袖连衣裙，前襟自领口向下有一排黑色小圆纽扣，领口与门襟有细密压褶；袖子为白色缎面灯笼袖 / 宽袖，蓬松有自然褶皱，袖口收紧；肩部、手臂外侧与身体两侧垂挂大量黑色缎面双层荷叶边，褶皱细密、立体、带明显光泽，从前肩一路层叠到画面下缘，与白色衣身形成强烈的黑白纵向对比。下身隐于裁切之外。整体服装结构完整、层叠分明，布料厚实有真实织纹。
【动作】双手戴白色缎面短手套，贴合手型、指节清晰；靠近画面左侧的手轻握成拳、指背抵在下巴与唇下，手肘自然下沉；另一只手在胸前轻握成拳，搭在衣襟与长发之间。肩颈放松，头部微微低垂、视线略向上直视镜头，姿态收敛、安静、仪式感强，不做摆拍式的夸张动作。
【构图与宽高比】9:16 竖版，半身胸像取景，从十字架与头纱顶端到腰部以下裁切；人物居中，头纱占据画面上部约三分之一，黑色荷叶边沿画面左右两侧形成对称的深色边框感；中高机位平视，人物清晰锐利，背景轻微虚化，浅景深。
【地点与背景】室内影棚，纯中性灰无缝背景布 / 背景纸，色调均匀无杂物；画面左侧堆着一小片淡黄绿色缎面褶皱布料作为柔和的浅色衬托，左上方黑色十字架立在背景前；背景整体干净、低饱和、不抢主体。
【相机与布光】等效 50mm 标准人像焦段，f/2.0 大光圈浅景深，焦点锁在眼睛与面部，头纱边缘与荷叶边向后逐级柔化；一盏大尺寸柔光箱从正面偏左上方打光，光线柔和无硬边阴影，面部曝光略偏高、皮肤通透但不过曝，另一侧面颊与颈侧落入柔和浅影；白色缎面与黑色缎面各自呈现不同的反光质感，头纱边缘有细腻高光轮廓，黑色荷叶边保留褶皱内的暗部层次不过死；整体为干净的影棚柔光，低对比、轻微暗角。
【色彩与质感】主色仅四色：象牙白、纯黑、淡粉金发色、中性灰背景，淡黄绿缎布为极少量辅助色；低饱和、干净、克制。真实织物纹理：缎面的柔光与褶皱、镂空刺绣的孔洞、荷叶边的层叠厚度、纽扣的哑光质感；发丝分明、有真实光泽，皮肤保留细微纹理与极轻后期磨皮，不做塑料感、不做蜡像感。
【文本】画面中不出现任何文字、字母、水印、logo 或字幕；十字架与刺绣纹样仅为图形符号。
【参考图作用】上传的参考图仅用于锁定人物造型、黑白配色、头纱剪裁、荷叶边结构与半身构图；不得照搬参考图中的具体人物身份，不指向任何特定动漫或游戏角色名称，按上述视觉特征复现即可。
negative prompt: 动漫脸, 二次元, 游戏 CG 感, 3D 渲染, 塑料皮肤, 蜡像, 过度磨皮, 五官变形, 眼睛过大, 头纱变形或缺失, 扇贝裁边糊成一团, 镂空刺绣消失, 黑色荷叶边缺失或糊成一片, 纽扣错位或数量错乱, 灯笼袖变普通窄袖, 手套缺失, 畸形手指, 多手, 发色变纯白或纯黑, 刘海变空气刘海, 十字架缺失, 背景杂乱, 强硬阴影, 棚拍冷光过曝, HDR, 高对比, 多人, 低分辨率, 拼接, 文字, 水印。

<a id="renwu-15"></a>
### 2.5D 实景融合（现实照片 + 二维动漫角色）

以用户提供的现实照片作为严格固定的基础场景进行图像编辑。目标：在尽可能完整保留原始现实照片的前提下，将指定的二维动漫角色、动漫物体、车辆或其他元素自然地融入真实环境中，形成「现实摄影背景 + 原作二维动漫角色」的 2.5D 融合效果。

## 最高优先级规则

### 1. 严格保留原照片
- 不重新设计原始场景。
- 不修改建筑结构、道路、楼梯、栏杆、墙面、窗户、树木、山体、地面、天空及其他原有环境。
- 不随意移动、删除或重建背景元素。
- 保持原照片的构图、拍摄机位、焦距感、透视关系和画面裁切。
- 除非用户明确要求，否则不要改变天气、时间、光线方向和整体色调。

### 2. 动漫角色必须保持二维画风
- 保持角色原作中的二维动画造型、脸型、五官、发型、服装和色彩。
- 不要把角色真人化。
- 不要生成真人 cosplay 风格。
- 不要使用写实皮肤、真实毛孔或真人面部结构。
- 角色应看起来像真正的二维动画角色被放入现实照片中。
- 可以根据现实环境加入非常轻微的环境光、阴影和色温影响，但不能破坏原本的二维动漫质感。

### 3. 严格匹配真实场景透视
所有新增角色、车辆和物体必须根据现实照片中的：地平线、消失点、镜头高度、地面坡度、楼梯角度、建筑线条、前后景关系，重新计算正确的位置、大小、方向、旋转角度、透视压缩、遮挡关系。不得出现「贴纸感」或明显漂浮感。

### 4. 严格控制比例
根据场景中的门、栏杆、楼梯、成年人、车辆、道路宽度等现实参照物估算实际尺寸。角色必须符合正常人体比例，车辆必须符合真实车辆尺寸。禁止：人物过大、人物过小、车辆尺寸错误、前后景比例关系异常、越远的角色反而越大、角色头部比例失真。如果存在多人，所有人物之间必须处于统一空间尺度体系中。

### 5. 接触关系必须真实
人物脚底必须准确接触地面、台阶或其他承重表面。车辆轮胎必须真正压在地面上，履带必须贴合地面，不得悬空、不得陷入地面、不得穿模。坐姿角色必须真正坐在座椅、栏杆、台阶或指定物体表面上，而不是悬浮。手部如果扶墙、扶栏杆、握住车把或接触其他物体，手的位置和角度必须准确对应接触点。

### 6. 光照融合
分析原照片真实光源方向。新增元素必须匹配：主光方向、阴影方向、阴影长度、阴影软硬程度、环境光强度、色温、曝光、逆光或顺光状态。角色本身依旧保持二维动画渲染，但可以加入非常轻微的现实环境光影响。阴影应自然落在现实地面或建筑表面上。禁止出现与原场景相反的打光方向。

### 7. 遮挡关系
严格按照真实空间深度建立前后关系。例如：角色站在栏杆后方时，栏杆必须遮住角色对应部分；角色经过柱子后面时，柱子必须正确遮挡角色；车辆进入建筑或树木后方时，也必须出现正确遮挡。不得把新增角色简单覆盖在所有现实物体最上层。

### 8. 景深和清晰度
根据原照片镜头效果处理新增内容。如果背景本身略有虚化，同一焦平面的动漫角色保持对应清晰度，远处角色可轻微降低细节。如果照片使用广角镜头，边缘人物和物体必须产生对应的透视变化。

### 9. 车辆与机械物体
如果加入真实历史车辆、动漫车辆或机械设备，必须首先保证结构和朝向正确。特别检查：车头方向、前轮方向、车轮轴线、履带方向、车身长宽高比例、驾驶座方向、车辆与道路/楼梯的夹角。如果车辆正在转弯，前轮转向角度必须与运动方向一致。如果车辆位于弯曲楼梯、坡道或道路上，车辆朝向必须顺应场景真实曲线，而不是简单水平摆放。

### 10. 原图保护原则
编辑完成后，原现实照片应该仍然能够清晰辨认。新增内容只是融入原场景，而不是重新生成整个环境。除明确要求修改的区域外，其余区域尽量保持像素级接近原图。

## 视觉目标
最终效果应该像：「有人在现实世界中拍摄了一张照片，而二维动漫角色真的站在这个现实环境中。」
而不是：真人 cosplay / 全画面动漫化 / AI 重新绘制现实场景 / 简单贴图 / 插画背景 / 3D 动漫人物 / 塑料感角色。

## 负面约束
不要：realistic anime face, live-action cosplay, 3D anime character, photorealistic anime skin, realistic human skin, CG character, plastic skin, incorrect perspective, wrong scale, oversized character, undersized character, floating feet, floating vehicle, incorrect contact shadow, wrong shadow direction, wrong lighting direction, incorrect vanishing point, distorted anatomy, extra fingers, extra limbs, incorrect vehicle orientation, wrong wheel direction, warped architecture, modified building, changed background, redesigned scenery, different camera angle, different focal length, background replacement, unnecessary environmental changes, incorrect occlusion, sticker-like character, flat pasted-on appearance。

## 最终检查
生成前逐项确认：原建筑有没有被改变？相机机位有没有改变？角色是不是仍然保持二维原作画风？人物比例是否与现实场景一致？车辆尺寸是否正确？脚底/车轮是否真正接触地面？阴影方向是否与原图一致？遮挡关系是否正确？车头和车轮方向是否合理？是否存在明显「贴上去」的感觉？
如任意一项不正确，优先修正空间关系和比例，而不是增加更多细节。

<a id="renwu-16"></a>
### 暖橙红舞狮·迎光特写（negative prompt 版）

> 模型：Stable Diffusion / Illustrious 系（`negative prompt:` 段；**非 NovelAI 语法**）
> 用途：暖橙红异角色反例 · 迎光特写；同一画风下的暖色盘变体。
> 来源：2026-11-15 小黑盒 807972cf5ffa 逆向收尾交付。

masterpiece, best quality, 1girl, solo, brown hair, straw hat, amber eyes,
red festive outfit, close-up, looking at viewer, Warm lighting, Hard light,
red theme, Practical Lighting, golden sparks only in the background, bokeh,
depth of field, warm orange and crimson palette
negative prompt: lowres, bad anatomy, extra limbs, text, watermark, jpeg artifacts, worst quality

<a id="renwu-17"></a>
### 青蓝水折射·草帽窗边仰视（negative prompt 版）

> 模型：Stable Diffusion / Illustrious 系（`negative prompt:` 段；**非 NovelAI 语法**）
> 用途：青蓝水折射 · 草帽窗边；玻璃与水面折射、气泡、体积光、高调青蓝白。
> 来源：2026-11-15 小黑盒 807972cf5ffa 逆向收尾交付。

masterpiece, best quality, 1girl, solo, silver-blue hair, blunt bangs, straw hat,
blue eyes, white summer dress, three-quarter view, medium shot, sitting by a window,
Backlit, Volumetric lighting, Colorful lighting, Reflection, refraction only inside
the glass and water surface, transparent bubbles in blurry foreground, bokeh,
depth of field, high-key cyan and white palette, tiny light specks only in the air
negative prompt: lowres, bad anatomy, extra limbs, text, watermark, jpeg artifacts, worst quality

<a id="renwu-18"></a>
### 半脸枝叶遮挡·单眼特写（NovelAI · 局部人脸）

> 模型：通用 Danbooru tag 串（无负面段；`{}` 为 NAI 加权）
> 用途：局部人脸特写；前景枝叶横切画面、半张脸被遮挡、只露一只眼，逆光穿叶形成额头叶影与发缘轮廓光；青白高调、前景虚化。
> ✅ 入库状态：2026-11-16 用户确认入库；与 `novelai-6`（风格母版）同源，是其在「局部人脸」场景下的完整成图写法。
> ⚠ 用法边界：`glossy hair` / `individual hair strands` 为裸材质词，人物全身或手部入画时易致塑料发与崩手；本条目把人脸裁到局部，风险低。
> 来源：2026-11-16 用户提供，正文原样保留，不翻译不改写。

masterpiece, best quality, ultra-detailed, extremely detailed, absurdres, highres, delicate face, highly detailed eyes, intricate iris, multiple eye highlights, glossy hair, individual hair strands, fine lineart, soft painterly gradients, 1girl, close-up, half of the face hidden by leaves, foreground branch crossing the frame, one eye visible, partial face, cropped face, hair over one eye, {backlighting}, {volumetric lighting}, dappled sunlight filtering through leaves, leaf shadows across the forehead, rim light along the hair edge, lens flare, rainbow flare, sparkling particles, floating light dots, high-key lighting, cyan and white color grading, pastel accents, soft contrast, foreground foliage out of focus, depth of field, bokeh, cinematic composition
Undesired content: lowres, bad anatomy, extra limbs, text, watermark, jpeg artifacts, worst quality

<a id="renwu-19"></a>
### Arcane 修女装·庭院石阶侧坐抽烟（NovelAI · 多画师加权）

> 模型：NovelAI（`0.4::artist:q_azieru::` 多画师加权语法，正面 + 负面两段）
> 用途：日系半写实厚涂；《明日方舟》Arcane 修女装，废弃欧式庭院石阶侧坐、叼烟、午后斜光透过树影；低饱和鼠尾草绿 / 风化灰 / 象牙白 / 纯黑四色。
> ✅ 入库状态：2026-11-18 用户提供并确认归档，正文原样保留。
> ⚠ 用法边界：多画师加权对底模敏感，换底模需重新配比；`very aesthetic` 为 NAI v4 质量词，混入 Illustrious / Pony 会污染画面。
> 来源：2026-11-18 用户提供，正文原样保留，不翻译不改写。

正面：
0.4::artist:q_azieru::, 0.5::artist:monicanc::, 1::artist:yoneyama_mai::, 1.5::artist:quuni::, 0.9::artist:moritan::, 0.6::artist:asortofcolorfag::, 1.2::girl_focus::, very aesthetic, masterpiece, no text,  best quality, very aesthetic, absurdres

girl, solo, Arcane (Arknights), nun, black and white nun habit, white wimple, black veil, side-slit outfit, high heels, garter straps, white thighhighs, knee up, holding cigarette, smoking, thin wisps of smoke drifting upward, calm aloof expression, half-lidded eyes, relaxed posture,
sitting sideways on an old weathered stone step outside an aged European building, one knee raised and bent, the other leg extended diagonally downward into the grass, elegant relaxed pose, one hand holding a cigarette near her lips, the other hand casually supporting her body against the stone step, black habit draped naturally over her hips and legs, subtle fabric folds,
a tall weathered wooden doorway behind her, faded gray wooden door panels, aged off-white plaster walls, peeling paint, cracked and chipped plaster, exposed stone near the base of the wall, old architectural columns and doorframe, uneven stone steps, wild grass and small weeds growing between cracks in the foreground, overgrown greenery surrounding the steps,
a quiet abandoned courtyard, rustic European architecture, natural outdoor setting, late afternoon sunlight filtering through nearby trees, dappled shadows cast across the wall and ground, soft directional sunlight illuminating her pale stockings and blonde hair, gentle highlights on the black fabric, muted earthy colors, desaturated sage green, weathered gray, ivory white and deep black palette,
full-body composition, vertical portrait, eye-level to slightly low camera angle, subject positioned in the center-right, architectural background filling the upper frame, lush grass filling the lower foreground, natural perspective, candid editorial photography composition, cinematic stillness, vintage film atmosphere, realistic textures, subtle film grain, soft natural lighting, highly detailed environment, atmospheric realism, no text, no watermark

负面：
blurry, lowres, error, film grain, scan artifacts, worst quality, bad quality, jpeg artifacts, very displeasing, chromatic aberration, logo, dated, signature, multiple views, gigantic breasts, nsfw, lowres, bad, error, fewer, extra, nsfw, lowres, bad, error, fewer, extra, missing, worst quality, jpeg artifacts, bad quality, watermark, unfinished, displeasing, chromatic aberration, signature, extra digits, artistic error, username, scan, abstract

<a id="renwu-20"></a>
### 超真实AIGC-A 室内窗边捧杯·午后树影（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。人物双手捧杯、低头不看镜头，密集叶影光斑覆盖全身，冷调低饱和。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, short wavy black hair with wispy flyaways, wearing a soft gray-blue oversized knit cardigan over white shirt, medium cinematic shot from slightly elevated angle, sitting by cafe window holding a ceramic mug with both hands close to chest, looking down at the mug with serene peaceful expression, gentle afternoon sunlight streaming through window, dense dappled leaf shadows casting intricate patterns across face shoulders clothing and table surface, soft daylight global illumination, luminous highlights on hair strands ceramic surface and knit texture, creamy Cooke lens rendering, large aperture f/2.2, soft bokeh background with blurred indoor furniture and overexposed window, subtle golden lens flare from window light, dreamy quiet cafe atmosphere, cool-toned color grading with heavily desaturated palette, subtle cyan-green shadows, soft contrast, --ar 9:16 --hd --raw --p

negative prompt: warm tone, warm yellow, high saturation, bright cheerful mood, clean even lighting, minimal shadows, long hair, bangs, brown hair, looking at camera, standing pose, outdoor scene, clear sharp background

<a id="renwu-21"></a>
### 超真实AIGC-B 蓝紫绣球花丛·俯视捧花（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。高位俯视 30°、蹲姿捧绣球、蓝闪蝶停落，冷蓝紫配暖肤色。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, long flowing dark hair with numerous wispy strands blowing across face, wearing a deep blue spaghetti-strap floral dress with translucent sheer sleeve details and silver jewelry, high-angle cinematic shot from 30 degrees above looking down, crouching low in dense blooming hydrangea garden holding a large cluster of blue-purple gradient hydrangeas close to chest, tilting head up looking directly into camera with gentle smile, bright summer sunlight from behind and above, dappled leaf shadows casting patterns on shoulders arms dress and flowers, soft daylight global illumination, luminous highlights on hair edges flower petals butterfly wings and silver accessories, 3-4 blue morpho butterflies landing on hair shoulder and flower cluster, creamy Cooke lens rendering, large aperture f/2.8, sparkling circular bokeh background with blurred hydrangeas and overexposed pale blue sky, soft colorful lens flare, dreamy garden atmosphere, cool blue-purple color grading with warm skin contrast, desaturated palette, --ar 9:16 --hd --raw --p

negative prompt: warm tone, high saturation, even lighting, minimal shadows, short hair, bangs, standing pose, eye-level shot, clear sharp background, sparse flowers, no butterflies

<a id="renwu-22"></a>
### 超真实AIGC-C 秋日白桦林·转身回眸（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。白桦林转身回眸、发辫与裙摆被风带起，暖琥珀金配冷蓝天空。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, long light brown hair styled in loose side braids with pink ribbon ties and red flower accessory, green eyes, wearing a soft pink buttoned midi dress with brown cropped leather jacket, medium cinematic shot from eye level, standing in autumn birch forest turning body back to look over shoulder at camera, dress hem and hair braids flowing in wind, afternoon low-angle sunlight filtering through golden leaves, dappled leaf-shadow patterns casting across dress arms face and forest floor, soft daylight global illumination, luminous highlights on hair edges ribbons dress fabric and leather jacket, creamy Cooke lens rendering, large aperture f/2.5, sparkling circular bokeh background with blurred golden leaves white birch trunks and falling leaves, soft golden lens flare, dreamy autumn forest atmosphere, warm amber-gold color grading with cool blue sky contrast, desaturated warm tones, --ar 9:16 --hd --raw --p

negative prompt: warm yellow, high saturation, even lighting, dark hair, short hair, bangs, front-facing pose, no wind movement, clear sharp background, summer scene, green leaves

<a id="renwu-23"></a>
### 超真实AIGC-D 花圃天使·白羽翼光环（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。白羽翼＋金色光环＋花圃，逆光穿透羽毛呈半透明发亮。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, long light brown hair in loose braid with pink ribbon and red flower accents, green eyes, wearing wine-red backless dress or white lace sheer dress with thin straps and pearl necklace, large white feathered wings spreading from back with detailed layered feathers, delicate golden halo floating above head with soft glow, medium cinematic shot from slightly low angle, standing in dense blooming flower garden holding orange-yellow roses or resting hand on lace neckline, turning to look back at camera or eyes gently closed, 2-3 pink butterflies landing on straw hat hair and shoulders, bright sunlight from behind illuminating wing feathers making them translucent and glowing, soft daylight global illumination, luminous highlights on wing edges hair strands flower petals and lace details, creamy Cooke lens rendering, large aperture f/2.2, sparkling circular bokeh background with blurred orange roses white daisies blue hydrangeas, soft golden-white lens flare, dreamy ethereal garden atmosphere, warm golden-white color grading with soft pink-blue accents, desaturated warm palette, --ar 9:16 --hd --raw --p

negative prompt: warm yellow, high saturation, even lighting, dark hair, short hair, front-facing pose, symmetrical composition, clear sharp background, minimal flowers, wings look flat

<a id="renwu-24"></a>
### 超真实AIGC-F 樱花树下·仰望花瓣（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。低机位仰拍、抬手接落樱，粉白配冷影。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, long flowing black hair with pink ribbon tied at side and numerous flyaway strands, wearing a soft white lace blouse with pale pink cardigan, medium-low cinematic shot looking up from below, standing under blooming cherry blossom tree reaching one hand up toward falling petals, tilting head back looking up at petals with serene smile, bright spring sunlight filtering through pink blossoms, dappled petal shadows and light spots casting patterns on face clothing and ground, soft daylight global illumination, luminous highlights on hair edges falling petals and white fabric, dozens of pink petals floating in air around her, creamy Cooke lens rendering, large aperture f/2.5, sparkling circular bokeh background with blurred pink blossoms and pale blue sky, soft pink lens flare, dreamy spring atmosphere, soft pink-white color grading with cool shadows, desaturated warm palette, --ar 9:16 --hd --raw --p

negative prompt: warm yellow, high saturation, even lighting, short hair, bangs, indoor scene, still air, no petals, clear sharp background

<a id="renwu-25"></a>
### 超真实AIGC-H 海边栏杆·逆风回眸（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。海边木栏杆、逆风回眸、发丝与白丝带扬起，冷青白配暖肤色。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, long flowing light brown hair in loose ponytail with white ribbon, hair and ribbon blowing dramatically in sea breeze, wearing a soft mint green sundress with thin straps and white cardigan draped over shoulders, medium cinematic shot from side-front angle, standing at seaside wooden railing holding the rail with one hand, turning back to look at camera with playful gentle smile, bright afternoon sunlight from behind and side, soft rim lighting on hair edges and dress fabric, soft daylight global illumination, luminous highlights on flowing hair white ribbon dress fabric and wooden railing, sea spray mist in air, creamy Cooke lens rendering, large aperture f/2.2, sparkling circular bokeh background with blurred ocean horizon and clouds, soft colorful lens flare with blue-white tones, dreamy seaside atmosphere, cool cyan-white color grading with warm skin contrast, desaturated cool palette, --ar 9:16 --hd --raw --p

negative prompt: warm yellow tone, high saturation, still air, no wind, indoor scene, short hair, front-facing pose, clear sharp background

<a id="renwu-26"></a>
### 超真实AIGC-M 夏日向日葵花田·仰头遮阳（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。向日葵花海、抬手遮阳仰头笑，暖金黄配艳蓝天。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, long black hair tied in a loose high bun with numerous wispy strands and sunlit flyaways, wearing a white cotton slip dress with thin straps and holding a woven straw hat in one hand, medium cinematic shot from slightly low angle, standing deep in a blooming sunflower field with one hand raised to shade her eyes, tilting head up toward the sun with a bright carefree smile, blazing midsummer sunlight from above and behind, dense sunflower leaf shadows casting dappled patterns across her face shoulders dress and the flowers, soft daylight global illumination, luminous highlights on hair strands straw hat edges dress fabric and sunflower petals, creamy Cooke lens rendering, large aperture f/2.2, sparkling circular bokeh background with blurred sunflowers and vivid blue sky, warm golden lens flare with soft sun rays, dreamy summer field atmosphere, warm golden-yellow color grading with vivid blue sky contrast, desaturated warm palette, soft glowing highlights, --ar 9:16 --hd --raw --p

negative prompt: warm yellow filter, high saturation, even lighting, cold tone, short hair, indoor scene, no flowers, clear sharp background

<a id="renwu-27"></a>
### 超真实AIGC-P 竹林小径·撑伞侧行（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。雨雾竹林、撑纸伞侧行回头，青玉绿配暖光斑。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, long black hair in a low ponytail with a pale jade ribbon and loose strands framing her face, wearing a pale celadon green modern hanfu-inspired dress with sheer layered sleeves and subtle embroidery, medium cinematic shot from side angle at eye level, walking slowly along a narrow mossy stone path through a dense bamboo grove holding a translucent paper umbrella over her shoulder, turning her head to look at camera with a calm gentle expression, soft diffused light after rain filtering through tall bamboo stalks, dappled light spots and fine mist drifting between the bamboo, soft daylight global illumination, luminous highlights on hair strands umbrella paper wet bamboo leaves and dress embroidery, creamy Cooke lens rendering, large aperture f/2.5, sparkling circular bokeh background with blurred bamboo trunks and glowing mist, soft green lens flare, dreamy misty bamboo forest atmosphere, cool jade-green color grading with warm light spots, desaturated cool palette, --ar 9:16 --hd --raw --p

negative prompt: warm yellow, high saturation, harsh sunlight, dry ground, short hair, modern western clothing, clear sharp background, no mist

<a id="renwu-28"></a>
### 2.5D厚涂角色三视图设定·橙红卫衣熊耳（Midjourney）

> 模型：Midjourney｜后缀：`--ar 1:1 --hd --raw --p`
> 用途：2.5D 厚涂（impasto）角色三视图设定：左全身 3/4、中背面、右半身特写。核心比例为大头＋超长细腿，暖橙受光＋蓝紫阴影。

2.5D anime digital painting, painterly impasto, visible thick brush marks, blocky color planes, minimal smooth gradients, semi-realistic stylized illustration, not photorealistic, not 3D render, not flat cel-shading, character reference sheet with three equal vertical panels side by side, clean studio layout.

[Character lock — identical across all three panels] petite young woman, oversized head with a chubby doll-like face, very long slender legs, short silver-white bob hair with soft wispy strands, large teal-green eyes with bright catchlights, pale skin with soft coral blush across both cheeks and the nose bridge, calm neutral expression with a small pout. Wearing an oversized coral-orange hoodie with a bunched bear-ear hood, one white circular paw patch on each side of the hood, white drawstrings, black line-art tiger-head graphic print on the chest, wide drooping sleeves, white shorts barely visible under the hem, white scrunched slouch socks, chunky white platform sneakers.

[Panel 1 | left, full-body front three-quarter] standing straight with both hands tucked into the hoodie pockets, body turned about 30 degrees, head slightly tilted, eyes looking off-camera to the side, oversized hoodie swallowing the torso and hips, bare slender legs, relaxed idle posture.

[Panel 2 | middle, full-body back view] the same girl seen from behind, hands still in the pockets, hood bunched at the back of the neck with both white circular patches visible, boxy oversized silhouette, loose hem, same thin legs, socks and sneakers.

[Panel 3 | right, close-up half-body portrait] hood pulled up over the head forming two pointed bear-like ears with white circular patches, silver-white hair framing the face, large teal eyes looking directly into the camera, calm neutral expression, warm light on one side of the face and cool violet shadow on the other.

[Lighting and color] strong warm side light from the upper left, intense coral-orange highlights on the hoodie, cool blue-violet shadows and bounce light in the folds and on the skin, complementary orange-versus-blue-violet palette, high color contrast with clean color separation, soft ambient bounce filling the face, painterly rim light along the hair edges.

[Background] flat solid warm gray-beige for the left and middle panels, flat cool blue-gray for the right panel, completely empty, no environment, no props.

[Brushwork] thick confident impasto strokes, visible paint texture and canvas grain, simplified blocky shapes, deliberate color blocking instead of airbrushed gradients, slightly unfinished edges with subtle color bleeding, small signature watermark in the bottom right corner.

--ar 1:1 --hd --raw --p

<a id="renwu-29"></a>
### 游戏风CG人物资产图｜三视图角色参考（Midjourney · 中文提示词 16:9）

> 模型：Midjourney v8.2（含 `--profile` 风格码、`--stylize 200 --hd`）
> 用途：多角度角色参考图 / 角色资产图；正面全身 + 背面全身 + 头肩特写三联，3D转2D 卡通渲染 CG。
> 来源：小黑盒「Midjourney关键词|游戏风CG人物资产图」 https://www.xiaoheihe.cn/app/bbs/link/0ef672d24450
> 备注：帖内其余图片为成品效果图与 Miku AI 画廊截图，不含可复制的提示词文字；正文原样保留。

人物资产图提示词：
多角度角色参考图：三张并排的摄影棚风格图像，置于无缝的中性灰色背景上，采用均匀柔和的照明。左侧：全身正面视角。中央：全身背面视角。右侧：头部和肩膀特写。所有视角保持一致的角色、特征和服装。风格：“3D转2D”卡通渲染CG，融合《蜘蛛侠：平行宇宙》和《守望先锋》动画短片。手绘纹理，明亮温暖的日光，柔和辉光，次表面散射，充满活力的画家式色彩调色板，从柔和到高度饱和的色调。角色：动漫风格女性，温暖发光的皮肤，穿着性感，携带武器。背光日光品质，丰富的画家式纹理，电影般的广角构图。无文字。--ar 16:9 --raw --profile rltlvol gq831zn --stylize 200 --hd --v 8.2

Midjourney风格码 --profile gq831zn rltlvol

更多提示词分享放在最后图中啦~

<a id="renwu-30"></a>
### 林中男孩与浅蓝巨熊｜童话写实（Midjourney · 俄语原文）

> 模型：Midjourney v8.2（`--ar 9:16 --sref <两条短链> --profile 21mxn2g tpmh4bm --v 8.2`）
> 用途：俄语原文提示词；森林中男孩遇见两倍身高的浅蓝色巨熊、伸手轻触鼻尖；真实电影美学、童话写实、强调可触摸的毛发质感。
> 来源：2026-11-16 用户直接提供，正文原样保留，不翻译不改写。

Мальчик встречает в лесу огромно в 2 раза больше него нежно синего медведя, осторожно касается его носа рукой . Эстетика настоящего кино, сказочный реализм Выраженная фактура шерсти , хочется потрогать --ar 9:16 --sref https://s.mj.run/0vQjjCcfmHk https://s.mj.run/KTBJspWPiJg --profile 21mxn2g tpmh4bm --v 8.2

<a id="renwu-31"></a>
### 宋代宫装女帝｜湖心亭听政·极致留白（Midjourney · 中文长提示词）

> 模型：Midjourney v8.2（`--no 水印、文字、杂乱道具 --chaos 20 --ar 9:16 --raw --profile z4yrncu f8mdws1 --stylize 750 --hd --v 8.2`）
> 用途：仿 5mm 复古电视剧慢镜头，变焦推近；宋代鹅黄暗纹宫装女帝坐湖心亭木榻，对面老臣背对镜头完全虚焦；f/1.4 极浅景深，只对焦面部与捏扇之手，人物 60% 偏左，宋式极致留白。
> 来源：2026-11-16 用户直接提供，正文原样保留，不翻译不改写。

二十岁左右绝美的宋代年青宫装女帝，身穿鹅黄暗纹宋宫装，头戴素银垂珠小冠，耳坠， 坐在湖心皇家凉亭的木榻上，手边只摆一只影青茶盏和一把素纱团扇。对面仅坐一名穿青衫的老臣，背对镜头完全虚焦脱焦，四周湖面铺满碧色荷叶，风卷着一两片荷叶轻轻晃过水面。柔白天光漫反射，风轻轻吹动女帝的衣摆，她指尖捏着团扇边缘，微微侧头听对面说话，眼睫轻眨，表情认真但不紧绷。5毫米复古电视剧慢镜头，变焦镜头从荷叶侧面向女帝推近，f/1.4大光圈，景深极浅，画面只精确对焦女帝的面部和捏扇的手，人物占比60%偏左构图，四周湖面大面积留空，宋代美学极致留白。暖绿柔调，空气通透，胶片颗粒细腻。 --no 水印、文字、杂乱道具 --chaos 20 --ar 9:16 --raw --profile z4yrncu f8mdws1 --stylize 750 --hd --v 8.2

<a id="renwu-32"></a>
### 电影级 3D CGI 半身像｜象牙白丝衬衫·侧逆光（Midjourney · 9:16）

> 模型：Midjourney v8.2（`--chaos 5 --ar 9:16 --raw --profile h9ajbv4 7imd4r5 mr5wjr3 --v 8.2`）
> 用途：写实女性半身像；象牙白宽松真丝衬衫、侧逆光暖金轮廓光、体积光、次表面散射皮肤、浅景深暗棚背景；Octane 渲染与 VFX 级质感。
> 来源：2026-11-16 用户直接提供，正文原样保留，不翻译不改写。

cinematic 3D CGI portrait of a beautiful young woman, busty, photorealistic detailed face, natural symmetrical facial features, soft skin texture with subtle pores and fine fuzz, dark long hair falling over one shoulder, wearing a loose ivory silk blouse, soft side-back lighting, warm golden rim light outlining hair, volumetric atmospheric light, delicate soft shadows on face, subsurface scattering for skin, shallow depth of field, blurred dark studio background, movie-level cinematography, ultra realistic skin material, octane render, VFX grade, 8k, ultra detailed --chaos 5 --ar 9:16 --raw --profile h9ajbv4 7imd4r5 mr5wjr3 --v 8.2

<a id="renwu-33"></a>
### 超真实AIGC 21:9-A 晨露少女·湿园珠镜（Midjourney）

> 模型：Midjourney｜后缀：`--ar 21:9 --hd --raw --p`
> 系列：超真实AIGC 21:9 材质母题（A–G）——同一套骨架换母题、换色盘、换站位，单条可用，也可整组出同系列横幅壁纸。
> 骨架：右或左「三分之一」站人 + 另「三分之二」全部让给景（水珠 / 花棚 / 溪面 / 浅滩 / 樱林 / 深水 / 枫径），人物只露半身、不占满画面。
> 光法：日光全局照明 + 每一个透光边缘给高光 + Cooke 镜头 + 大光圈缓落 + 远处才起圆点散景 + 角落一道柔眩光。
> 色盘：一律低饱和，主色不超过三色（母题色 / 珍珠白 / 冷灰或午夜蓝）。
> 用途：黎明湿园，几十颗悬空水珠各当一枚透镜、各含一枚朝阳亮点；薄纱吸水贴身、发丝带虹彩。
> 要点：水珠必须「有焦点、有高光、有体积」，不是白点；左侧三分之二全部给湿叶与水线蛛网。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG, ultra-wide 21:9 composition, a dew-themed girl standing on the right third at dawn in a wet garden, dozens of small water droplets suspended in the air around her, each one a tiny lens holding a bright point of the rising sun, her sheer dress damp and clinging with fine droplets beaded on the surface, long wet dark hair with iridescent strands, pale grey-green eyes with layered reflections, cool blush on the cheeks, quiet expression. Layered translucent chiffon in pale mint and pearl white. The left two thirds open across a wet garden with dew-covered leaves and spider threads holding water, low sun near the horizon creating long shafts through the morning mist. Soft daylight global illumination through moisture, luminous highlights on every droplet, creamy Cooke lens rendering, large aperture with gentle falloff, sparkling bokeh in the mist, soft cool lens flare, subsurface scattering on skin, palette of pale mint, pearl and soft grey, fresh and quiet --ar 21:9 --hd --raw --p

<a id="renwu-34"></a>
### 超真实AIGC 21:9-B 紫藤少女·花棚垂帘（Midjourney）

> 模型：Midjourney｜后缀：`--ar 21:9 --hd --raw --p`
> 系列：超真实AIGC 21:9 材质母题（A–G）——同一套骨架换母题、换色盘、换站位，单条可用，也可整组出同系列横幅壁纸。
> 骨架：右或左「三分之一」站人 + 另「三分之二」全部让给景（水珠 / 花棚 / 溪面 / 浅滩 / 樱林 / 深水 / 枫径），人物只露半身、不占满画面。
> 光法：日光全局照明 + 每一个透光边缘给高光 + Cooke 镜头 + 大光圈缓落 + 远处才起圆点散景 + 角落一道柔眩光。
> 色盘：一律低饱和，主色不超过三色（母题色 / 珍珠白 / 冷灰或午夜蓝）。
> 用途：紫藤花棚下，垂落花串当帘幕，人物站左三分之一；右侧三分之二让花串一路虚化、留一条下午光带。
> 要点：花瓣「尖端透光」是这张的命门，写清 tip 近乎透明才不糊成紫团；落瓣要飘过空白区，别堆在人身上。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG, ultra-wide 21:9 composition, a wisteria-themed girl standing on the left third beneath a wisteria trellis, long cascading clusters of translucent violet blossoms hanging around her like a curtain, individual petals catching light and turning almost transparent at the tips, long pale lilac hair with iridescent strands, violet eyes with layered reflections, soft blush across the cheeks, quiet upward gaze. Layered sheer fabric in lilac and pearl white, small blossoms caught in the folds. The right two thirds open along the trellis, clusters receding into soft focus with a wide band of afternoon light falling through them, petals drifting down across the empty space. Soft daylight global illumination filtered through blossoms, luminous highlights along every petal edge, creamy Cooke lens rendering, large aperture with gentle falloff, sparkling bokeh deep in the trellis, soft violet lens flare, subsurface scattering on skin, palette of lilac, pearl and pale green, languid and fragrant --ar 21:9 --hd --raw --p

<a id="renwu-35"></a>
### 超真实AIGC 21:9-C 萤火少女·夏夜溪园（Midjourney）

> 模型：Midjourney｜后缀：`--ar 21:9 --hd --raw --p`
> 系列：超真实AIGC 21:9 材质母题（A–G）——同一套骨架换母题、换色盘、换站位，单条可用，也可整组出同系列横幅壁纸。
> 骨架：右或左「三分之一」站人 + 另「三分之二」全部让给景（水珠 / 花棚 / 溪面 / 浅滩 / 樱林 / 深水 / 枫径），人物只露半身、不占满画面。
> 光法：日光全局照明 + 每一个透光边缘给高光 + Cooke 镜头 + 大光圈缓落 + 远处才起圆点散景 + 角落一道柔眩光。
> 色盘：一律低饱和，主色不超过三色（母题色 / 珍珠白 / 冷灰或午夜蓝）。
> 用途：夏夜庭园，萤火落在薄纱上、把布料从里面点亮；左侧三分之二给一条溪水的长倒影与远树入蓝夜。
> 要点：夜戏靠「冷月光全局 + 暖点光源」两层光，萤火要带 bloom 光晕，不是贴图亮点；流水必须留长条反射。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG, ultra-wide 21:9 composition, a firefly-themed girl standing on the right third in a summer night garden, dozens of warm glowing points drifting slowly around her, some settling on the sheer fabric of her dress and lighting it from within, long dark hair with iridescent strands, warm amber eyes with layered reflections, soft blush on the cheeks, gentle expression. Layered translucent chiffon in deep teal and pale gold, faint glowing speckles caught in the cloth. The left two thirds open into a dark garden with a single stream holding long soft reflections, distant trees fading into blue night, fireflies scattered across the empty width. Soft moonlight global illumination with warm point glows, luminous highlights blooming around each firefly, creamy Cooke lens rendering, large aperture with gentle falloff, sparkling bokeh across the water, soft warm lens flare, subsurface scattering on skin, palette of deep teal, warm amber and midnight blue, still summer night --ar 21:9 --hd --raw --p

<a id="renwu-36"></a>
### 超真实AIGC 21:9-D 贝壳少女·浅滩珠光（Midjourney）

> 模型：Midjourney｜后缀：`--ar 21:9 --hd --raw --p`
> 系列：超真实AIGC 21:9 材质母题（A–G）——同一套骨架换母题、换色盘、换站位，单条可用，也可整组出同系列横幅壁纸。
> 骨架：右或左「三分之一」站人 + 另「三分之二」全部让给景（水珠 / 花棚 / 溪面 / 浅滩 / 樱林 / 深水 / 枫径），人物只露半身、不占满画面。
> 光法：日光全局照明 + 每一个透光边缘给高光 + Cooke 镜头 + 大光圈缓落 + 远处才起圆点散景 + 角落一道柔眩光。
> 色盘：一律低饱和，主色不超过三色（母题色 / 珍珠白 / 冷灰或午夜蓝）。
> 用途：浅清水中，母贝甲片胸衣每道边都折出彩虹；右侧三分之二给低平海平线与软镜面。
> 要点：写清 nacre 的「厚度 + 边缘折射」才不变成塑料亮片；水面倒影要「软、碎、有断口」，别做成镜面玻璃。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG, ultra-wide 21:9 composition, a shell-themed girl standing on the left third in shallow clear water, a bodice of layered nacre plates with visible thickness and rainbow refraction along every edge, iridescent pearl strands draped over her shoulders, long pale rose hair wet and clinging, aqua eyes with layered reflections, warm blush on the cheeks, salt water beading on her skin. Layered translucent fabric in pearl and pale pink, thin gold wire and tiny shell fragments caught in the cloth. The right two thirds open across shallow water toward a low horizon, the surface holding a soft mirror of the sky, gentle ripples catching broken highlights, distant breakers fading into haze. Soft daylight global illumination off the water, luminous highlights on every nacre edge and ripple, creamy Cooke lens rendering, large aperture with gentle falloff, sparkling bokeh across the far water, soft warm lens flare upper right, subsurface scattering on skin, desaturated palette of pearl, blush and pale turquoise, airy and open --ar 21:9 --hd --raw --p

<a id="renwu-37"></a>
### 超真实AIGC 21:9-E 蝶翼少女·樱林落英（Midjourney）

> 模型：Midjourney｜后缀：`--ar 21:9 --hd --raw --p`
> 系列：超真实AIGC 21:9 材质母题（A–G）——同一套骨架换母题、换色盘、换站位，单条可用，也可整组出同系列横幅壁纸。
> 骨架：右或左「三分之一」站人 + 另「三分之二」全部让给景（水珠 / 花棚 / 溪面 / 浅滩 / 樱林 / 深水 / 枫径），人物只露半身、不占满画面。
> 光法：日光全局照明 + 每一个透光边缘给高光 + Cooke 镜头 + 大光圈缓落 + 远处才起圆点散景 + 角落一道柔眩光。
> 色盘：一律低饱和，主色不超过三色（母题色 / 珍珠白 / 冷灰或午夜蓝）。
> 用途：巨大半透明蝶翼自背后展开如叠层披风，逆光时每片翼都发亮；右侧三分之二给樱林落瓣与一道低阳穿枝。
> 要点：翼面要有「脉络 + 鳞粉」两级结构，只写 translucent 会变成果冻片；边缘必须交代虹彩鳞粉。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG, ultra-wide 21:9 composition, a butterfly-themed girl standing on the left third, enormous translucent butterfly wings rising from her back like a layered cape, each wing panel thin enough to glow when backlit, fine vein structure and iridescent scale dust along the edges, long rose-tinted silver hair with pearlescent strands, violet-blue eyes with layered reflections, warm blush across the cheeks, lips slightly parted. Layered chiffon in blush pink and pearl white, tiny crystal beads, trailing silk ribbons catching the wind. The right two thirds open into a cherry grove shedding petals, a wide band of low sun pouring through the branches, petals drifting across the empty width. Soft daylight global illumination, luminous highlights along every wing edge and hair strand, creamy Cooke lens rendering, large aperture with gentle falloff, sparkling bokeh deep in the grove, soft pink lens flare at the right edge, subsurface scattering on skin, desaturated palette of blush, pearl and pale gold, light and transient --ar 21:9 --hd --raw --p

<a id="renwu-38"></a>
### 超真实AIGC 21:9-F 水母少女·深水光柱（Midjourney）

> 模型：Midjourney｜后缀：`--ar 21:9 --hd --raw --p`
> 系列：超真实AIGC 21:9 材质母题（A–G）——同一套骨架换母题、换色盘、换站位，单条可用，也可整组出同系列横幅壁纸。
> 骨架：右或左「三分之一」站人 + 另「三分之二」全部让给景（水珠 / 花棚 / 溪面 / 浅滩 / 樱林 / 深水 / 枫径），人物只露半身、不占满画面。
> 光法：日光全局照明 + 每一个透光边缘给高光 + Cooke 镜头 + 大光圈缓落 + 远处才起圆点散景 + 角落一道柔眩光。
> 色盘：一律低饱和，主色不超过三色（母题色 / 珍珠白 / 冷灰或午夜蓝）。
> 用途：钟形半透明披篷罩肩、拖出发光触丝；人物略偏左，画面右侧开进深水与一道宽阔焦散光柱。
> 要点：这组是唯一「站位略偏左」而非贴三分之一，为的是让光柱在右侧完整落下；水下粒子与气泡负责补满空宽。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG, ultra-wide 21:9 composition, a jellyfish-themed girl standing slightly left of centre, a translucent bell-shaped cape floating around her shoulders like a jellyfish dome with glowing trailing filaments, long deep violet hair drifting as if underwater, luminous aqua eyes with layered reflections, pale skin with a soft pink blush, faint bioluminescent freckles along her cheekbones. Layered sheer fabric in lilac and deep indigo, glass beads and tiny bubbles suspended inside the cloth. The right side of the frame opens into deep dark water with a single wide shaft of caustic light descending from above, drifting particles and rising bubbles filling the empty width, the bell cape glowing from within. Soft global illumination filtered through water, luminous highlights on every translucent edge, creamy Cooke lens rendering, large aperture, sparkling bokeh in the depths, soft violet lens flare, subsurface scattering on skin, desaturated palette of lilac, indigo and pale aqua, weightless and vast --ar 21:9 --hd --raw --p

<a id="renwu-39"></a>
### 超真实AIGC 21:9-G 琥珀少女·秋林金径（Midjourney）

> 模型：Midjourney｜后缀：`--ar 21:9 --hd --raw --p`
> 系列：超真实AIGC 21:9 材质母题（A–G）——同一套骨架换母题、换色盘、换站位，单条可用，也可整组出同系列横幅壁纸。
> 骨架：右或左「三分之一」站人 + 另「三分之二」全部让给景（水珠 / 花棚 / 溪面 / 浅滩 / 樱林 / 深水 / 枫径），人物只露半身、不占满画面。
> 光法：日光全局照明 + 每一个透光边缘给高光 + Cooke 镜头 + 大光圈缓落 + 远处才起圆点散景 + 角落一道柔眩光。
> 色盘：一律低饱和，主色不超过三色（母题色 / 珍珠白 / 冷灰或午夜蓝）。
> 用途：本组是「无母题件」的纯净版——不挂水珠、不披花帘、不添光点，只靠蜂蜜金发、雀斑与琥珀色透纱压住画面，用来验证骨架本身成不成立。
> 要点：左侧三分之二给枫林小径向光里退远、落叶片片穿过金色光带；暖调但不许过饱和。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG, ultra-wide 21:9 composition, a girl standing on the right third in an autumn forest, long warm honey-blonde hair with iridescent strands, amber eyes with layered golden reflections, warm blush across the cheeks, a small smile, freckles catching the light. Layered translucent chiffon in amber and pale gold, thin silk ribbons, tiny amber beads and dried petals caught in the fabric. The left two thirds open into a maple grove receding down a sunlit path, falling leaves drifting through a wide band of low golden light, warm bokeh filling the distance. Soft daylight global illumination, luminous highlights blooming along every lit edge, creamy Cooke lens rendering, large aperture with gentle focal falloff, sparkling circular bokeh across the far background, soft warm lens flare crossing the left corner, subsurface scattering on skin, desaturated palette of amber, honey and dusty gold, warm and expansive --ar 21:9 --hd --raw --p

<a id="renwu-40"></a>
### MJ349-01 CRT故障美学 / 代码幽灵（@u7336349152）

> 模型：Midjourney｜`--chaos 20 --ar 9:16 --raw --stylize 80 --hd --v 8.2` + 7 枚 `--profile` 码
> 用途：赛博版《光环》斯巴达头盔长焦特写——极简沙漠、色差（chromatic aberration）、褪色 CRT 图形叠加、飘过的 C++ 代码残影，冷调颗粒、寂静荒凉。
> 手法：把「UI/故障层」当画面元素写进提示词（CRT graphics / code elements），是这类冷科幻的通用做法；`--chaos 20` 保证构图不完全收敛。
> ⚠ 原文疑误（照录未改）：首句 `chromatic adoration` 依文章中文译注应为 `chromatic aberration`（色差）；`murmillio` 应为 `murmillo`（罗马角斗士的一种）。照抄使用前请自行更正这两处拼写。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
Long-distance telephoto capture of the head of a cybernetic Halo Spartan Warrior armor, with vivid chromatic adoration, light wind blowing, layered depth composition, high-speed high-ISO vision, the cybernetic murmillio gladiator head in sharp focus with soft gradient, tilted framing, minimalist desert environment with soft palette, wired mechanics fused with organic forms, minimal washed-out CRT graphics superimposed on the image, faded C++ code elements drifting like ghosts across the frame, cold tones, visible grain, profound spiritual atmosphere, silent and desolate beauty --chaos 20 --ar 9:16 --raw --profile ujlvnie zfja8g1 5smhjri 4lj6eu6 qpfs1tj lncun5f mc9ebw2 --stylize 80 --hd --v 8.2

【中文对照】
远摄长焦拍摄，一个赛博《光环》斯巴达战士头盔，带着鲜明的色差，微风吹拂，层次纵深构图，高速高感的视觉，赛博穆尔米洛角斗士头盔锐利清晰、带柔和渐变，倾斜构图，极简沙漠环境配柔和色调，有线机械与有机形态融合，画面上叠加极简褪色的 CRT 图像，褪色的 C++ 代码元素如幽灵般飘过画面，冷色调，可见颗粒，深邃的精神氛围，寂静荒凉之美。

<a id="renwu-41"></a>
### MJ349-02 超写实人像 / 旅拍打卡（@xbxbkk）

> 模型：Midjourney｜`--chaos 60 --ar 9:16 --raw --stylize 500 --hd --v 8.2` + 2 枚 `--profile` 码
> 用途：红色丹霞峡谷中的全身正面对称构图，极低角度仰拍；焦糖针织长裙 + 复古铜发夹，落日光把岩壁染橙，厚涂质感。
> 手法：正负分离写（`正向:` / `负面:` / `参数:` 三段），负面用等价说法封死镜像视角（side view / 3/4 view / profile / half-side），比只写正面更稳。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
正向:extreme low angle, ant's eye view, looking up, full body, front shot, symmetrical front pose, black wavy hair girl directly facing the camera, eyes looking straight into lens, standing in red danxia canyon, caramel knit long dress, vintage copper hair clip, towering red rock cliffs, winding canyon stretching far, sunset glow dyeing rock orange, sparse desert wildflowers, strong light and shadow contrast, heavy paint texture, magnificent atmosphere 负面:side view, 3/4 view, three-quarter view, profile, half-side, sideways turn, text, watermark, broken rock, thunderstorm, overhead shot, monster 参数: --chaos 60 --ar 9:16 --raw --profile bb4q62q h3h9kgm --stylize 500 --hd --v 8.2

【中文对照】
正向：极低角度，蚂蚁视角，向上仰望，全身，正面镜头，对称正面姿势，黑色波浪长发女孩正对镜头，双眼直视镜头，站在红色丹霞峡谷中，焦糖色针织长裙，复古铜色发夹，高耸红色岩壁，蜿蜒峡谷伸向远方，落日光晕把岩石染成橙色，稀疏沙漠野花，强烈光影对比，厚重颜料质感，宏大氛围负面：侧视，3/4 视角，四分之三视角，侧面，半侧，侧身转，文字，水印，破碎岩石，雷暴，俯拍，怪物

<a id="renwu-42"></a>
### MJ349-04 雕塑感时装 / 极简哥特潮玩（@u5993167493）

> 模型：Midjourney｜`--no ... --ar 2:3 --raw --stylize 20 --v 8.2` + 1 枚 `--profile` 码
> 用途：把潮玩手办的双脚换成巨大厚底靴——用「REPLACE X WITH Y」大写指令做局部替换，同时锁死脸/头身比/发型/外套/配色/正面对称姿态，其余一律极简哑光。
> 手法：局部替换必须写成「保留清单 + 替换指令 + 占比数字 + 反向封死」，否则模型会顺手把全身重做；`--stylize 20` 压到很低才守得住几何。
> ⚠ 原文疑误（照录未改）：`occupying 20 25% of total figurine height` 的连字符被排版吞掉，实际应为 `20-25%`；文章中文译作「20—25%」可反证。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
PashCoLab Universe figurine: oversized doll like head, pale porcelain face, narrow half lidded eyes, black bowl cut hair, mysterious expression, enormous architectural black collar, long sculptural black coat. REPLACE FEET WITH EXTREMELY MASSIVE OVERSIZED PLATFORM BOOTS: gigantic chunky matte black boots, enormous rounded bulbous toe boxes, exaggerated wide silhouettes, thick double layer platform soles, massive geometric heels, solid architectural shapes. Boots dramatically wider than tiny legs, visually heavy and sculptural, occupying 20 25% of total figurine height. Both boots fully visible beneath slightly shortened coat. Ultra minimalist smooth matte surfaces, bold rounded geometry, no laces, no stitching, no texture details. Preserve exact facial features, head proportions, hairstyle, coat shape, colors, and symmetrical front facing pose. Full body orthographic front view, entire figurine visible including complete platform soles, centered composition, light gray studio background, premium collectible 3D sculpture render. --no small feet, tiny shoes, normal boots, thin soles, sneakers, narrow footwear, realistic shoe details, cropped feet --ar 2:3 --raw --profile hdaz9lo --stylize 20 --v 8.2

【中文对照】
PashCoLab 宇宙手办：超大玩偶式头部，苍白瓷质面孔，细长的半眯眼，黑色锅盖头，神秘表情，巨大的建筑感黑色领子，长而具雕塑感的黑色外套。将双脚替换为极度巨大夸张的厚底靴：巨大的厚实哑光黑靴子，超大浑圆的鞋头，夸张宽大的轮廓，双层厚底鞋底，巨大的几何鞋跟，坚实的建筑感造型。靴子相比细小的腿宽得多，视觉沉重而具雕塑感，占整个手办高度的 20—25%。两只靴子在略微缩短的外套下完全可见。极致极简的光滑哑光表面，大胆的圆润几何，无鞋带、无线迹、无纹理细节。保留精确的面部特征、头部比例、发型、外套形状、色彩与对称的正面姿态。全身正交正视图，整个手办可见，包括完整的厚底鞋底，居中构图，浅灰摄影棚背景，高端收藏级 3D 雕塑渲染。反向提示：小脚、小鞋子、普通靴子、薄鞋底、运动鞋、窄鞋型、写实的鞋履细节、被裁切的双脚。

<a id="renwu-43"></a>
### MJ349-08 昭和特摄 / 跨界混搭（@magamyrbulakh_1991）

> 模型：Midjourney｜`--no ... --chaos 55 --ar 2:3 --raw --sref 6100925307 1186035479::1.2 213683707::1.1 --profile zqfzua5 x8vf82r --hd --v 8.2`
> 用途：年轻成龙穿科学特搜队（SSSP）橙色飞行服的侧脸半身，背景是蒸汽中升起的巨大银红奥特曼；35mm 胶片、浅景深、低饱和银蓝配暖高光。
> 手法：三条 `--sref` 各带 `::` 权重（1.2 / 1.1）分层控制风格；负面把「插画 / 绘画 / CGI / 3D」一并封死，才守得住胶片摄影的真。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
waist-up portrait of young Jackie Chan in an orange Science Patrol flight suit with the SSSP badge, seen in profile facing left, calm expression, head in the upper third of the frame, standing in front of a colossal silver-and-red Ultraman rising through a veil of glowing steam, only its head and shoulders visible, pale silver light separating foreground and background, 35mm film photograph, shallow depth of field, soft grain, natural light from upper left, desaturated silver-blue palette with warm highlights --no smile, grin, laughter, illustration, painting, digital art, cgi, 3d render, cartoon --chaos 55 --ar 2:3 --raw --sref 6100925307 1186035479::1.2 213683707::1.1 --profile zqfzua5 x8vf82r --hd --v 8.2

【中文对照】
年轻成龙的半身肖像，身穿印有 SSSP 徽章的橙色科学特搜队飞行服，侧脸朝左，神情平静，头部位于画面上三分之一，站在一个巨大的银红色奥特曼之前，奥特曼从发光的蒸汽帷幕中升起，只见其头与肩，淡银光分隔前景与背景，35mm 胶片摄影，浅景深，柔和颗粒，来自左上方的自然光，低饱和银蓝色调配暖高光。反向提示：微笑、咧嘴笑、大笑、插画、绘画、数字艺术、CGI、3D 渲染、卡通。

<a id="renwu-44"></a>
### MJ349-09 笔触人像 / 燃情现场（@AHK）

> 模型：Midjourney｜`--ar 3:4 --profile b3x14sa --stylize 950 --v 8.2`
> 用途：极短英文句 + 一句引号内的自定台词（`"I play my rules"`），百万根手指在扭曲的巨型吉他上，照片超现实主义。
> 手法：`--stylize 950` 接近上限，把「照片写实」整体推向表现主义；台词直接写进提示词，模型会当成画面文字处理。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
Beautiful jazz , explosive energy, photo surrealist, love music, million fingers on distorted giant guitar, big to small, "I play my rules" --ar 3:4 --profile b3x14sa --stylize 950 --v 8.2

【中文对照】
优美的爵士，爆发性的能量，照片超现实主义，热爱音乐，百万根手指在扭曲的巨型吉他上，由大到小，「I play my rules」（我按我的规则演奏）。

<a id="renwu-45"></a>
### MJ349-11 赛璐璐动漫 / 机娘美学（@u7483534782）

> 模型：Midjourney｜`--ar 1:2 --profile 6m8cuqb --stylize 50 --hd --v 8.2`
> 用途：黑色铬合金装甲的女性机器人全身，外露机械、发光红眼、优雅女性轮廓 + 阴森表情，动漫赛璐璐上色；1:2 极窄竖幅拉出全身比例。
> 手法：`--stylize 50` 压住 MJ 的「精致化」倾向，才留得住赛璐璐的平涂边线。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
Beautiful yet terrifying female android, fully mechanical body, sleek black chrome armor, intricate exposed machinery, glowing red eyes, elegant feminine silhouette, sinister expression, dark sci-fi, anime cel-shading, full body --ar 1:2 --profile 6m8cuqb --stylize 50 --hd --v 8.2

【中文对照】
美丽却令人恐惧的女性机器人，全机械身体，光滑的黑色铬合金装甲，繁复的外露机械结构，发光的红眼，优雅的女性轮廓，阴森的表情，黑暗科幻，动漫赛璐璐上色，全身。

<a id="renwu-46"></a>
### MJ349-13 复古超现实 / 绅士与蒸汽朋克（@modmuzik）

> 模型：Midjourney｜`--ar 3:4 --v 8.2`
> 用途：超现实复古奇幻编辑摄影——千鸟格绅士提焦橙皮箱走在黑白棋盘跑道上，身后是形如巨脸的热气球，旁边停着蒸汽机车与巴洛克雕塑、眼球气球；Tim Walker × Wes Anderson 美学。
> 手法：直接点名两位摄影师做风格锚，比描述「复古超现实」精确；物件密度极高，全靠并列名词铺开。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
Surreal retro-fantasy editorial photography, a whimsical bearded gentleman with an extravagant curled mustache wearing a full houndstooth patterned overcoat and suit, walking down a black-and-white checkered runway carrying a vintage burnt-orange leather suitcase. Looming directly behind him is a colossal surreal hot-air balloon shaped like a giant face with realistic blue eyes, a houndstooth flat cap, and checkered patterns. Beside him sits an antique steampunk steam locomotive, surrounded by ornate white baroque sculptures, floating checkered surreal airships, and giant eyeball balloons against a soft blue sky, Tim Walker and Wes Anderson aesthetic, highly detailed, photorealistic, 8k --ar 3:4 --v 8.2

【中文对照】
超现实复古奇幻编辑摄影，一位奇趣的蓄须绅士，留着夸张的卷曲八字胡，穿着一整套千鸟格图案的大衣与西装，走在一条黑白棋盘格跑道上，提着一只复古焦橙色的皮箱。他身后正对着一个巨大的超现实热气球，形如一张巨脸，有写实的蓝眼睛、千鸟格鸭舌帽与格纹图案。他身旁停着一台古董蒸汽朋克蒸汽机车，周围环绕着华丽的白色巴洛克雕塑、漂浮的格纹超现实飞艇与巨大的眼球气球，映衬着柔和的蓝天，蒂姆·沃克（Tim Walker）与韦斯·安德森美学，高度精细，照片写实，8k。

<a id="renwu-47"></a>
### 佳能 EOS R6 · 真实人像摄影（非 AI 插画）

> 用途：AI 图像生成，佳能 EOS R6 + 85mm f1.8 拍摄感的真实素人人像摄影，强调非 AI 插画、非影楼风。

用佳能EOS R6配85mm f1.8镜头拍的一张人像摄影作品，不是AI插画。
一位二十多岁的中国女生，侧脸对着画面左前方，眼睛没有看镜头，像是被人叫了名字
正要走神中。她长得不算标准漂亮：眼睛不大，内双，右眼比左眼略小一点，鼻梁不算高，
鼻头有点圆，嘴唇偏厚，左边眼睛下方有一颗很淡的小痣。皮肤是真实的黄二白肤色，
鼻翼两侧微微泛红，脸颊有细小绒毛和一点点出油的光，没有磨皮，能看到淡淡的痘印。
只化了很淡的妆，眼线只画了后半段，口红是有点褪色的砖红，唇纹清晰。
头发是深棕色，中分，被风吹乱，几缕碎发贴在脸上和嘴角，发尾很干。耳垂上一枚
很小的深色耳钉。
光是傍晚从西边斜进来的自然日光，从画面左侧照过来，把她的额头、鼻梁、颧骨
照亮，另一侧脸落在阴影里，阴影带一点傍晚的冷青色，光比自然不夸张。
背景是虚化的城市傍晚，灰蓝色调，没有明显光斑。整张照片有轻微的胶片颗粒，
色调偏teal and orange但不重，暗部没有死黑，高光略微过曝。
构图偏右，人物脸部占据画面大部分，头顶略微出框，像抓拍时来不及构图。注意：不要影楼风，不要过度磨皮，不要网红脸，不要眼神光，不要假笑，不要HDR。

<a id="renwu-48"></a>
### Q 版蜡笔涂鸦角色插画（角色名驱动）

用户会提供一个角色名。请根据角色的标志性外形和性格，直接生成一张 Q 版半身涂鸦插画，统一采用以下画风。

画面为方形，纯白背景。人物大头小身，头部微歪，身体下缘裁出画面，周围保留适量空白。帽子、发饰等标志性部件应完整呈现。

采用潦草、简省的粗蜡笔与油画棒画法，像随手快速画出的可爱小涂鸦。轮廓用粗重、不规则的黑色笔触勾出，局部加入深蓝色描线。线条允许抖动、断笔、轻微错位和重复描画，收笔随意，保留干擦和颗粒感。

用少量大块形状概括头发、衣服和配饰。头发只保留几束明显的刘海与外轮廓，衣服只画必要的领口、袖口和少数褶皱。色块用几笔宽而随意的笔触薄涂，保留明显漏白，少量颜色可以轻微超出轮廓。黑色头发、帽子和衣服也应保留未涂满的空隙。

脸部、头发和衣服内部保留大片白色，只添加极少量浅灰、蓝灰阴影。省略鼻子，眼睛和嘴巴用几笔概括，腮红用两三道粉色短线表示。

潦草感主要通过减笔、形状概括和不规则轮廓体现。

根据角色性格选择合适的表情和一个简单、生动的小动作。例如慵懒角色可以半眯眼、垂肩；活泼角色可以咧嘴笑、挥手；自信角色可以挑眉、叉腰；神秘角色可以歪头、露出含蓄的笑。不同角色应有不同的神态与姿势，同时保留最容易辨认的发型、配色和服装特征。

整体扁平、简洁、可爱，带有随性而鲜活的手绘感。配饰以角色本身的标志性特征为主。

避免精细发丝、复杂虹膜、密集排线、繁琐衣饰、均匀铺满的纹理、光滑矢量线条、精细赛璐璐、复杂渐变、强烈立体光影、3D 渲染、复杂背景、文字和水印。

收到角色名后直接出图。角色名存在歧义时，只询问所属作品。

<a id="renwu-49"></a>
### 《明日方舟》Q 版涂鸦插画（铅笔水彩）

根据原图全部要素，画一张《明日方舟》某某角色的 Q 版动漫插画，角色样子参考游戏原本的角色形象。

画风采用粗黑线条、凌乱的手绘笔触、铅笔涂鸦质感和轻微水彩阴影。

采用近距离构图，头大身小，人物微微侧身并回头看向镜头。

整体简洁、自然、有手绘感，避免过度精致的数码质感和复杂背景。

<a id="renwu-50"></a>
### 雨后玻璃窗·水珠折射侧脸（NovelAI · Undesired content）

> 模型：NovelAI（`{word}` / `[word]` 加权，`Undesired content:` 负面段）
> 用途：日系高精细半写实插画 · 雨后玻璃窗侧脸；水珠折射、逆光、高调青蓝白。
> 来源：2026-11-15 小黑盒 807972cf5ffa 逆向收尾交付。

masterpiece, best quality, absurdres, 1girl, solo, silver-blue hair, blunt bangs,
high ponytail, hair ribbon, blue eyes, mole under eye, white off-shoulder dress,
side view, bust shot, head tilt, looking away, {Backlit}, {High-key lighting},
Practical Lighting, bokeh, depth of field, blurry foreground,
rain droplets only on the window glass, refraction only inside the droplets,
tiny light specks only in the background air, [detailed background],
soft cyan and white palette
Undesired content: lowres, bad anatomy, extra limbs, text, watermark, jpeg artifacts, worst quality


<a id="changjing"></a>
## 二、场景

- [卧室随手拍（原 realistic_snapshot_prompt.md）](#changjing-1)
- [汴京全景（原 bianjing_panorama_prompt.md）](#changjing-2)
- [未来景观（原 futuristic_landscape_prompt.md）](#changjing-3)
- [巨构提示词（神龙天宫 + 未来巨构景观）](#changjing-4)
- [超现实科幻概念艺术（荒凉星球巨物）](#changjing-5)
- [樱花树下·捧发光玻璃球（negative prompt 版）](#changjing-6)
- [超真实AIGC-O 黄昏海滩·赤脚回眸（Midjourney）](#changjing-7)
- [宋代荷塘｜巨莲汪洋·扁舟一叶（Midjourney · 巨物尺度）](#changjing-8)
- [超现实满月修补｜1960s 复古梦幻夜场（Midjourney · 9:16）](#changjing-9)
- [MJ349-03 东方仙侠 / 极致尺度反差（@ycx699）](#changjing-10)
- [MJ349-15 实景卡通 / 素人童画（@u1254462849）](#changjing-11)
- [晨雾林间·叶影光斑俯视特写（NovelAI · Undesired content）](#changjing-12)

<a id="changjing-1"></a>
### 卧室随手拍（原 realistic_snapshot_prompt.md）

# 真实感随手拍提示词（卧室趴卧 · 手机快照风）

> 用途：AI 图像生成，追求「普通卧室里一个真实瞬间」的生活化、低饱和、柔和自然光效果。
> 风格：手机随手拍、26mm 广角、低对比低饱和、奶油白调、无影棚感。

---

## 主体
一名年轻的东亚女性，黑色中短发，头发自然扎起，使用浅色方形发夹固定后脑勺的头发，头发略显凌乱地垂落在脸庞，拥有光滑的肌肤、柔和的双唇。脚上穿着白色薄款袜子。人物穿着修身的白色长袖针织上衣和浅蓝灰色高腰直筒牛仔裤，牛仔裤长度刚好盖过脚踝，勾勒出曼妙的身形，整体穿搭简洁、日常、自然。人物身体比例真实，具有年轻女性的自然身材曲线。

## 动作
人物趴在一张柔软的床上，身体呈斜向构图。上半身向画面左侧延伸，双臂自然向前伸展，双手放在床面上。头部自然望向前方，与身体朝向保持一致。双腿自然向后伸展并略微弯曲，一条腿向画面右下方延伸，膝盖形成 60 度角度的自然弯曲。整体姿态像是在卧室里随意趴在床上休息，身体放松，没有刻意摆拍感。

## 构图
竖幅手机摄影构图。镜头位于人物身体后侧偏右的位置，接近床面高度，从人物腰部和腿部方向向前拍摄。采用中近距离取景，以人物完整上半身、腰部、双腿以及脚部作为主要视觉主体。人物身体形成明显的对角线，从画面左上区域延伸至右下区域，使画面具有自然的纵深感。人物位于画面中央偏下区域，大面积保留床铺和背景窗帘。画面前景是柔软的浅白色床品，中景为人物，背景是从地面或床面延伸至顶部的大面积白色半透明窗帘。不要使用棚拍式正面构图，不要居中证件照式构图，不要刻意摆姿势，要像真实生活中随手拍摄到的瞬间。

## 场景
安静、整洁、采光柔和的私人卧室。人物趴在铺有白色床单和被褥的床上，床品具有轻微的织物纹理和自然褶皱。背景是一整面落地窗，覆盖白色半透明纱帘，窗外自然光透过窗帘进入室内。画面右侧可以看到浅米色或暖灰色的厚窗帘。整体环境没有明显奢华装饰，呈现普通现代住宅卧室的真实生活感。

## 光线
以窗户透入的自然日光作为主要光源。柔和的侧逆光从画面后方和左侧窗户方向进入，经过白色纱帘漫反射后形成非常柔和、均匀的室内光线。人物白色上衣和浅色床品受到自然光照射，呈现柔和高光，但不过曝。阴影非常柔软，没有明显硬阴影。窗帘区域略微高亮，产生轻微的自然曝光溢出。整体色温偏暖中性，具有真实家庭室内光线的感觉。

## 摄影
手机随手拍摄效果。26mm 等效广角焦段。自然透视，不使用明显夸张的超广角畸变。相机高度较低，接近床面。自动曝光略微偏向高光区域，保留真实手机摄影的动态范围。人物主体清晰，背景窗帘略微柔化，不要产生过度人工的电影级虚化。

## 色彩与风格
整体色调以米白色、奶油白、浅粉色、浅蓝灰色为主。低饱和度、低对比度、柔和高光、自然阴影。画面略带柔和的奶油质感，但保持真实摄影细节。不要商业时尚摄影感，不要影棚写真感，不要过度磨皮。强调「普通卧室里的一个真实瞬间」，具有自然、安静、慵懒、生活化的氛围。

## 材质细节
白色针织上衣具有清晰但细腻的针织纹理，衣物随着身体姿势产生自然拉伸和褶皱。浅蓝灰色牛仔裤具有真实的牛仔布织物纹理、缝线、口袋结构和自然褪色。白色床品具有细微的织物纹理、绗缝纹路和自然压痕。床垫和被褥由于人物身体重量产生真实的凹陷。窗帘具有半透明织物质感，可以看到柔和的自然光透射。所有材质都符合真实摄影中的物理光照规律。

## 真实感
保留轻微毛孔、细小皮肤纹理和自然肤色变化。衣服和床品出现自然褶皱。人物身体与床垫接触处产生真实压痕。真实皮肤纹理、真实布料纹理、真实牛仔布纤维。细微镜头锐度、自然边缘畸变和轻微计算摄影痕迹。柔和的过曝、褪色的中性色调、低对比度、细微的颗粒感以及略带瑕疵的快照式构图。

---

## 调用建议
- 直接整段复制使用即可，各小节共同构成完整提示词。
- 如需更强「随手拍」感，可追加：`iPhone 实拍，snapshot，everyday life，no retouching`。
- 可与脸模提示词（天鹅/鹿系/狐系/猫系）组合，例如「鹿系脸 + 真实感随手拍」同时调用两者。

<a id="changjing-2"></a>
### 汴京全景（原 bianjing_panorama_prompt.md）

# 汴京全景图提示词文本

> 来源：图片截图

---

## 【一、视角与构图】

电影级俯拍大全景，摄影机架设在北宋汴京城内制高点——一座多层佛塔顶层外围回廊上，视点高度约为城内最高建筑，镜头以约60度至70度倾角向下俯拍，视野覆盖虹桥，汴河主航道，马行街及周边大片街区。

画面底部保留塔顶围栏的深色木构件作为前景边界，稳固构图并强化"身处高处实拍"的临场感，但并非斜侧方低视角。

暖金色侧逆光穿透河面薄雾与万千炊烟，形成一道道肉眼可见的丁达尔光柱。

---

## 【二、光线与时间】

光线为日出后约一个半小时的柔和暖阳，光线充足但不刺眼。

暖金色阳光以约45度倾角斜射全城，屋顶和街道的朝光面呈现温润暖调，背光面呈现带暖意的深灰褐色，明暗过渡自然流畅。

高光柔和呈暖米色，暗部细节丰富不死黑。

整体明亮通透但绝不刺眼。

---

## 【三、色彩与质感】

色彩整体浓郁温润但绝不过饱和。

彩楼欢门的朱红绸缎呈现真实的织物色泽而非荧光红，酒旗的明黄色温润如熟杏，青瓦屋顶在光线下泛着沉稳的赭石与深灰交织的自然色调，早市蔬菜摊的绿叶是真实的新鲜草绿色，天青釉碗保持宋瓷特有的含蓄雅致，木材的包浆反光柔和自然。

街头行人衣袍有藕荷色、葱绿、石榴红、月白、靛蓝、姜黄等色，颜色种类丰富，但都控制在古代天然染料可达的柔和色域内。

整体色彩对标好莱坞古装史诗电影明亮场景的调色体系，色彩饱满且物理真实，保留胶片颗粒感与轻微光学暗角。

---

## 【四、人物与活动可辨识度】

在这个高度下，街道上的人群不再是米粒，而是清晰可辨身形姿态的小人。

虹桥桥面上挑担的脚夫弯腰发力，牵驴老者步履蹒跚，三五士子拱手作揖，都能通过动作轮廓分辨。

沿河码头上，赤膊船工从船舱搬货上岸的动作轨迹连贯可读。

早市摊位前，顾客伸手取物，小贩挥臂揽客的体态语言全可辨识。

---

## 【五、河流与桥梁细节】

汴河蜿蜒穿过画面中部，水面在俯拍视角下呈现深绿底色上跳跃着碎金般的光斑，货船的桅杆在河面上投下长长的平行斜影，船舱内堆放的麻袋与陶瓷轮廓清晰。

虹桥的木质拱形结构在俯拍中展现出优美的抛物线弧度，桥面板缝隙与两侧栏杆的投影交织成细密的线条纹理。

---

## 【六、街区与建筑细节】

马行街两侧商铺屋顶排列有序，"孙羊正店"的朱红彩楼欢门在灰色瓦顶海洋中非常醒目，门前空地撑开的布棚和地摊形成一块块彩色方块，蒸笼白气呈柱状向上升腾，在半空中散开成薄雾。

街巷网络清晰，独轮车、轿子、驴马在石板路上的移动轨迹可辨。

---

## 【七、整体氛围与层次感】

全画面细节密度高但不拥挤，远近层次分明。

近景有塔顶围栏与回廊木构件作前景框定，中景为虹桥、汴河与马行街，远景为延伸至地平线的汴京城全域，炊烟与薄雾在阳光中层层晕染，气势恢宏。

> 注：截图末尾文字被截断，最后一句可能未完全呈现。

<a id="changjing-3"></a>
### 未来景观（原 futuristic_landscape_prompt.md）

# Futuristic Landscape Prompt

> 来源：英文截图

---

1. a digital painting of a futuristic landscape from a high angle. in the foreground, a single human figure stands on a rocky, snow dusted ledge overlooking a vast sea of clouds. huge, angular, beige megastructures frame the scene, curving overhead and plunging down towards the clouds. in the distance, a sprawling city with numerous skyscrapers rises above the cloud layer under a pale, hazy blue sky. the scene is illuminated by soft, warm light from the side, casting long shadows and highlighting the textures of the stone and metal surfaces.

2. a high angle view of a science fiction world. a person stands on a rocky, snow covered precipice in the lower left. looking out over a thick layer of clouds. enormous, geometric, light colored architectural arches span the upper portion of the frame. in the distance, a dense city of tall towers emerges from the clouds. the lighting is soft and golden, suggesting early morning or late afternoon, with a gentle pink and blue gradient in the sky.

3. a sci fi digital illustration depicting a massive scale environment. from a rocky ledge in the foreground, a small figure looks out at a distant city of skyscrapers rising above a blanket of clouds. overhead, giant, curving, beige colored structures frame the view. the atmospheric perspective shows a hazy distance under a light colored sky with soft pink hues from the low sun, creating a serene and expansive mood.

4. a distant, high angle shot of a futuristic city rising above a sea of clouds. a small human silhouette stands on a snowy rocky ledge in the foreground. overhead, massive, angular, beige structural beams curve across the sky, framing the view of the city in the distance. the lighting is soft and warm, casting a gentle glow on the clouds and the geometric surfaces of the structures.

<a id="changjing-4"></a>
### 巨构提示词（神龙天宫 + 未来巨构景观）

> 用途：AI 图像生成，表现「宏大尺度 / 巨构建筑」，以微小人物反衬神圣或科幻尺度的场景。
> 风格：神话题材（天宫神龙）+ 科幻题材（未来巨构），均以极小人形强化空间纵深。

### 神龙绕天宫（Midjourney）

Chinese dragon, giant white dragon coiling around celestial palace, massive scale, symmetrical composition with slight asymmetry, dragon head upper right looking down-left, front claw resting on palace roof 1:3 ratio, dragon tail disappearing into clouds upper left, translucent white dragon body with pale blue-green glowing scales, vermilion and gold-roofed celestial palace center, white jade base, layered flying eaves, three tiny human figures lower left 0.3% frame height wearing pale cyan robes, one looking up one pointing one kneeling, cloud sea extending to horizon, pale blue sky, white cumulus clouds, morning light from right creating golden rim light on dragon scales, warm light on palace roof, cold blue-grey shadows elsewhere, cool white main tone with vermilion and gold warm accents, cinematic photography, volumetric clouds, atmospheric perspective, HDR, 8K ultra-detailed, ethereal and solemn, extreme sense of smallness embraced by divine realm --ar 16:9 --style raw --s 750 --v 6

### 未来巨构景观 ×4（英文）

1. a digital painting of a futuristic landscape from a high angle. in the foreground, a single human figure stands on a rocky, snow dusted ledge overlooking a vast sea of clouds. huge, angular, beige megastructures frame the scene, curving overhead and plunging down towards the clouds. in the distance, a sprawling city with numerous skyscrapers rises above the cloud layer under a pale, hazy blue sky. the scene is illuminated by soft, warm light from the side, casting long shadows and highlighting the textures of the stone and metal surfaces.

2. a high angle view of a science fiction world. a person stands on a rocky, snow covered precipice in the lower left, looking out over a thick layer of clouds. enormous, geometric, light colored architectural arches span the upper portion of the frame. in the distance, a dense city of tall towers emerges from the clouds. the lighting is soft and golden, suggesting early morning or late afternoon, with a gentle pink and blue gradient in the sky.

3. a sci fi digital illustration depicting a massive scale environment. from a rocky ledge in the foreground, a small figure looks out at a distant city of skyscrapers rising above a blanket of clouds. overhead, giant, curving, beige colored structures frame the view. the atmospheric perspective shows a hazy distance under a light colored sky with soft pink hues from the low sun, creating a serene and expansive mood.

4. a distant, high angle shot of a futuristic city rising above a sea of clouds. a small human silhouette stands on a snowy rocky ledge in the foreground. overhead, massive, angular, beige structural beams curve across the sky, framing the view of the city in the distance. the lighting is soft and warm, casting a gentle glow on the clouds and the geometric surfaces of the structures.

<a id="changjing-5"></a>
### 超现实科幻概念艺术（荒凉星球巨物）

> 用途：AI 图像生成，表现「宏大尺度 / 荒凉星球巨物」的超现实科幻概念场景，以极小人形反衬天体级的空间纵深。
> 风格：电影级概念设计，低饱和灰蓝与岩土色，孤独、宇宙恐惧、强烈尺度反差。

超现实科幻概念艺术，一个孤独的人类身影坐在荒凉岩石星球上，远处悬浮着一个巨大无比、表面破裂并具有空洞结构的球形天体，占据天空大部分区域。地面是一条干涸蜿蜒的河床，将视线引向巨大球体。天空接近完全黑暗，一处遥远黑洞吞噬破碎行星。人物极小，环境极大，低机位广角，强烈尺度反差，灰蓝、岩土色低饱和调色，压抑、孤独、宇宙恐惧、电影级概念设计

<a id="changjing-6"></a>
### 樱花树下·捧发光玻璃球（negative prompt 版）

> 模型：Stable Diffusion / Illustrious 系（`negative prompt:` 段；**非 NovelAI 语法**）
> 用途：樱花树下捧发光玻璃球；前景樱枝与风铃虚化、逆光、粉白高调。
> 来源：2026-11-15 小黑盒 807972cf5ffa 逆向收尾交付。

masterpiece, best quality, 1girl, solo, silver-blue hair, blunt bangs, high ponytail,
pink ribbon hair ornament, blue eyes, mole under eye, white kimono with red collar,
sideways/profile view, bust shot, looking down, holding a glowing glass orb in front
of her chest, wrists covered by wide sleeves, cherry blossom branches and wind chimes
in blurry foreground, Backlit, High-key lighting, Practical Lighting, bokeh,
depth of field, refraction only inside the glass orb, tiny light specks only in the
background air, soft pink and white palette
negative prompt: lowres, bad anatomy, extra limbs, text, watermark, jpeg artifacts, worst quality

<a id="changjing-7"></a>
### 超真实AIGC-O 黄昏海滩·赤脚回眸（Midjourney）

> 模型：Midjourney｜后缀：`--ar 9:16 --hd --raw --p`
> 用途：超真实 AIGC · 日式电影级 3D CG 动画静帧风格竖版壁纸。黄金时刻海岸线涉水回眸，暖橙金高光配冷紫蓝阴影。

cinematic Japanese 3D CG animation still, semi-realistic stylized CG adult woman, long flowing light brown hair and white linen dress hem both blowing dramatically in the sea breeze, wearing a flowing white linen maxi dress with thin straps and barefoot, wide cinematic shot from side-front angle at eye level, walking through shallow water along the shoreline and turning back to look at camera with a soft wistful smile, golden hour sunlight low on the horizon behind her creating strong rim light, sea foam and shallow waves rippling around her ankles, soft daylight global illumination, luminous highlights on hair edges dress fabric wet skin and water surface, creamy Cooke lens rendering, large aperture f/2.2, sparkling circular bokeh background with blurred ocean horizon glowing golden and pastel clouds, soft colorful lens flare with warm orange and cool violet tones, dreamy twilight seaside atmosphere, warm golden-orange color grading with cool magenta-blue shadows, desaturated cinematic palette, --ar 9:16 --hd --raw --p

negative prompt: midday harsh sun, high saturation, still air, no wind, indoor scene, shoes, front-facing pose, clear sharp background

<a id="changjing-8"></a>
### 宋代荷塘｜巨莲汪洋·扁舟一叶（Midjourney · 巨物尺度）

> 模型：Midjourney v8.2（`--ar 9:16 --raw --profile votj2t8 --v 8.2`）
> 用途：超广角建立镜头；荷花被放大到几十倍人体的巨物尺度，宋代青瓷绿汉服女子于扁舟起舞；高调柔光、真实电影摄影质感。
> 来源：2026-11-16 用户直接提供，正文原样保留，不翻译不改写。

Extreme wide establishing shot, surreal Song dynasty lotus pond, monumental lotus leaves towering like enormous canopies dozens of times larger than a human, colossal stems rising like pillars. A tiny traditional Chinese wooden sampan drifts through center; a graceful young Chinese woman dances on the boat wearing pale celadon green layered Song inspired hanfu, translucent chiffon sleeves, delicate embroidered neckline, long black hair in simple updo. Bright soft high key luminous daylight, soft even fill light, feather soft shadows. Photorealistic cinematic photography, not illustration. Tiny figure dwarfed by vast celadon sage green lotus leaves and one or two translucent blush pink blossoms. Megalophobia scale. --ar 9:16 --raw --profile votj2t8 --v 8.2

<a id="changjing-9"></a>
### 超现实满月修补｜1960s 复古梦幻夜场（Midjourney · 9:16）

> 模型：Midjourney v8.2（`--ar 9:16 --profile a76x72n 93xl4ib --hd --v 8.2`）
> 用途：超现实郊区夜场；巨型缺角满月、高空作业平台修补月片、两名地面工人与吊车工具箱等道具；1960s 复古梦幻摄影，奶白 / 浅粉 / 薄荷绿 / 灰紫蓝。
> 来源：2026-11-16 用户直接提供，正文原样保留，不翻译不改写。

Surreal suburban night, a gigantic full moon occupying 55% of the frame with one curved piece missing from its edge, one female worker on an aerial platform carefully fitting the glowing lunar piece back into the opening, exactly two background workers operating a small crane and preparing luminous adhesive on the lawn, padded fragment tray, adhesive bucket, trowel, ropes, ladder, toolbox, crates and trolley, crane cable creating an upward visual route, repaired seam in sharpest focus, distant houses and workers softened, 1960s retro dreamcore photography, cream white, pale pink, mint green and muted violet-blue --ar 9:16 --profile a76x72n 93xl4ib --hd --v 8.2

<a id="changjing-10"></a>
### MJ349-03 东方仙侠 / 极致尺度反差（@ycx699）

> 模型：Midjourney｜`--chaos 10 --ar 3:4 --raw --stylize 580 --weird 2 --hd --v 8.2` + 1 枚 `--profile` 码
> 用途：中文长句写景，超广角航拍远景——巨型弧形单檐宫殿横亘云海，迎客松当画框，翘角处一个极小的宋代仙人背影，靠「人物占比极小」做出极致尺度反差。
> 手法：尺度感不靠形容词，靠「把参照物写小」+ 明确占比；`--weird 2` 只给一点点结构松动，多了会散。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
超广角航拍远景全景，极简东方仙侠天庭场景，巨型弧形单檐悬挑中式宫殿横亘云海之上，下方是汉白玉露台，白玉栏杆，深灰黑色琉璃瓦大屋顶线条平直修长，朱红檐口整齐利落，石质殿身半掩于云雾间，体量宏伟克制。画面左下角是一棵褐色粗壮茎杆覆盖茂密深绿松针的迎客松，苍劲松枝舒展当画框，松枝条上站着一只洁白的仙鹤红冠，黑嘴，屋顶最远端翘角处伫立着一个极其渺小的白色长袍橙色色披风，宋代男仙人背影，衣摆长长拖曳，披风飘逸，人物占比极小，形成极致尺度反差。无边无际的洁白云海翻涌环绕建筑，清冷淡蓝的晴空开阔辽远，柔和清晨侧光勾勒屋顶轮廓，明暗层次干净利落。大面积留白，静谧空灵的东方仙界意境，极简主义构图，电影级氛围感，超写实3D渲染，8K超清，深景深，画面干净无杂物，无黑框， --chaos 10 --ar 3:4 --raw --profile ahcvi36 --stylize 580 --weird 2 --hd --v 8.2

<a id="changjing-11"></a>
### MJ349-15 实景卡通 / 素人童画（@u1254462849）

> 模型：Midjourney｜`--chaos 15 --ar 9:16 --raw --v 8.2`
> 用途：手绘卡通小孩走在写实摄影的班堡海滩上——人物平涂鲜艳、背景真实虚化，Schulz × Leunig 两种「发抖的线」合流；黄金时刻、内省温柔。
> 手法：同一画面里「两种媒介」必须写清谁写实谁手绘、谁主谁次（background secondary + shallow depth of field），否则会糊成一种。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
hand-drawn expressive cartoon child, clear focal point, walking thoughtfully along Bamburgh Beach at golden hour, simple delicate linework, flat vivid colours, stylised illustration, strong subject emphasis realistic photographic beach background with Bamburgh Castle, softly blurred, shallow depth of field, bokeh, muted and subdued tones, background secondary, faint seagulls, introspective gentle mood, blend of Charles Schulz and Michael Leunig style, fine art print aesthetic --chaos 15 --ar 9:16 --raw --v 8.2

【中文对照】
手绘表现力强的卡通小孩，清晰的视觉中心，在黄金时刻沿着班堡海滩沉思着散步，简洁细腻的线条，平面鲜艳的色彩，风格化插画，强烈的主体强调，带班堡城堡的写实摄影海滩背景，柔和虚化，浅景深，散景，低饱和柔和的色调，背景为次要，隐约的海鸥，内省温柔的情绪，查尔斯·舒尔茨与迈克尔·鲁尼格风格的融合，美术印刷品美学。

<a id="changjing-12"></a>
### 晨雾林间·叶影光斑俯视特写（NovelAI · Undesired content）

> 模型：NovelAI（`{word}` / `[word]` 加权，`Undesired content:` 负面段）
> 用途：日系高精细半写实插画 · 晨雾林间俯视特写；银蓝发少女、逆光叶影、高调青蓝白。
> 来源：2026-11-15 小黑盒 807972cf5ffa 逆向收尾交付。

masterpiece, best quality, absurdres, 1girl, solo, silver-blue hair, blunt bangs,
Dynamic hair, blue eyes, white dress, from above, high angle, close-up,
looking at viewer, {Volumetric lighting}, {Natural lighting}, Backlit,
motion_blur, bokeh, depth of field, blurry foreground of leaves,
dawn, light specks only among the leaves, [detailed background],
pale cyan and white palette
Undesired content: lowres, bad anatomy, extra limbs, text, watermark, jpeg artifacts, worst quality


<a id="goutu"></a>
## 三、构图

- [动漫角色三视图提取·重绘模板（中文结构化 · 16:9 版式规范）](#goutu-1)
- [短剧景别构图（原 short_drama_shot_prompts.md）](#goutu-2)
- [Renaissance 平面构成（原 renaissance_poster_prompt.md）](#goutu-3)
- [设计可视化合集（原 design_visual_prompts.md）](#goutu-4)
- [拔剑视频分镜（原 video_sword_storyboard_prompt.md）](#goutu-5)
- [汴京一镜到底（原 bianjing_one_shot_video_prompt.md）](#goutu-6)
- [猫狗客厅（原 cat_golden_retriever_storyboard.md）](#goutu-7)
- [温泉视频分镜（红发少女）（原 video_onsen_storyboard_prompt.md）](#goutu-8)

<a id="goutu-1"></a>
### 动漫角色三视图提取·重绘模板（中文结构化 · 16:9 版式规范）

> 模型：通用文生图模板（中文结构化指令，未绑定具体模型；无负面段）
> 用途：从参考图提取角色并重绘；16:9 横版左侧 2/3 放正面 / 侧面 / 背面三视图，右侧 1/3 放上半身特写（右上）与 3–4 个关键细节（右下），含 FRONT / SIDE / BACK / PORTRAIT / DETAILS 英文标注规范与一致性检查项。
> ✅ 入库状态：2026-11-18 用户提供并确认归档，正文原样保留。
> ⚠ 用法边界：模板第 7 节的【】为待填空位，需填入角色名与身份注释；直接照搬会输出空占位。
> 版式说明：原文的二级小节在总表内降为四级标题以适配层级，文字未改。
> 来源：2026-11-18 用户提供，正文原样保留，不翻译不改写。

#### 1. 核心任务｜角色提取与三视图重绘
提取参考图1中的目标人物，综合分析全部截图与分镜，绘制角色全身正面、侧面、背面三视图，以及上半身正面特写（完整头部与肩部，自然中性表情），并展示3–4个关键局部细节，如眼睛、发型、鞋袜、服装结构或标志性装饰。
#### 2. 角色还原｜设计特征与风格一致性
准确提取并保留角色原有的视觉特征与艺术风格。学习参考图的绘画风格、色彩体系、线条粗细、笔触质感与光影处理，保持面部特征、发型、妆容、服饰、眼睛和整体气质的一致性。
综合不同角度与场景的信息，区分角色设计与临时姿势、透视。对未展示的部分进行合理、协调且不过度复杂的补全，不擅自改变原有设计。
#### 3. 画面质量｜线条、细节与背景
线条清晰、连贯，细节细腻而不过度刻画，保留必要的轮廓、服装层次和关键设计特征。 对于漫画中的网点、扫描颗粒，以及重复线条和草稿痕迹，适当清理与简化，避免噪点、杂乱排线、随机笔触及光斑。清理画面时仍须保留原作风格与角色特征。 使用纯白背景，保持高清晰度与整洁的画面效果。
#### 4. 版式布局｜三视图、特写与细节
采用16:9横向构图。左侧约**三分之二**画幅展示全身正面、侧面、背面三视图；右侧约**三分之一**展示上半身正面特写（右上）与3–4个关键细节（右下）。 细节图在空白处灵活、紧凑地排列，以清晰展示重要特征为优先。根据角色实际设计选择展示项目，避免重复内容，并确保各视图与局部细节之间具有清晰的视觉层级。
#### 5. 视图标注｜简洁、清晰、对应准确
为主要视图和关键细节添加简短、清晰的英文标签： - 三视图：FRONT、SIDE、BACK - 上半身特写：PORTRAIT - 局部细节区域：DETAILS，并根据实际内容使用简短标签，如 EYE、HAIRSTYLE、FOOTWEAR、ORNAMENT 标签应靠近对应区域，不遮挡人物或细节，保持清晰整齐。可添加简短的角色姓名或必要标题，但避免冗长的说明文字。
#### 6. 最终检查｜一致性与成图完整度
禁止直接复制参考图中的原始画面、姿势或构图，应提取角色特征后重新绘制。上半身特写采用不同于参考图的姿势与神态。 检查人物头身比例及人体结构是否自然合理，三视图之间的造型是否一致，服装与配件结构是否协调，关键细节是否清晰可辨。
默认不添加表情差分、人物介绍或格言。最终结果应完整、协调、清晰，适合作为后续图像与视频生成的角色参考素材。
#### 7. 其他提示：该角色为【】（仅为身份注释，角色具体特征和气质参考图片，不影响其他输出）
标注角色姓名【】
注意【】

<a id="goutu-2"></a>
### 短剧景别构图（原 short_drama_shot_prompts.md）

# AI短剧人物景别构图提示词（×30）

> 使用说明：复制对应提示词，即可生成同款效果
> 来源：6 张截图，每张 5 条

---

## 截图 1

### 1. 头肩近景
```
镜头取人物头部至肩部，保留发丝与眼神细节，背景轻度虚化，突出角色气质与情绪识别
```

### 2. 特写脸部
```
特写：镜头紧贴人物脸部，突出五官表情，背景虚化。
```

### 3. 大特写眼睛
```
大特写：极致特写眼睛或局部细节，强调纹理与情绪
```

### 4. 半身构图
```
半身：人物半身构图，兼顾表情与肢体语言，画面平衡。
```

### 5. 胸部以上取景
```
从胸部以上取景，突出表情与情绪，背景简洁。
```

## 截图 2

### 6. 环境肖像构图
```
环境肖像构图：人物与城市天台、步道等共同构成叙事，突出场景身份感。
```

### 7. 长焦压缩构图
```
长焦压缩构图：模拟长焦镜头压缩空间层次，强化人物与环境关系。
```

### 8. 镜中窥视构图
```
镜中窥视构图：借助反光镜、橱窗等反射面观察人物，制造故事性。
```

### 9. 侧脸剪影构图
```
侧脸剪影构图：采用逆光或侧逆光表现侧脸与发丝轮廓，突出氛围与情绪。
```

### 10. 居中对称构图
```
居中对称：人物居中，画面左右对称，构图稳定平衡。
```

## 截图 3

### 11. S形视线构图
```
S形视线构图：借助弯曲步道等形成S形视线路径，引导目光流向人物。
```

### 12. 三角稳定构图
```
三角稳定构图：通过头部、双臂等形成隐性三角结构，画面稳定庄重。
```

### 13. 负空间构图
```
负空间构图：角色占比较小，天空或墙面留出大片空白，强调孤独感与呼吸感
```

### 14. 前景遮挡构图（一）
```
前景遮挡构图：以前景树叶、栏杆等进行局部遮挡，营造拍摄感与空间纵深。
```

### 15. 倒影映射构图
```
倒影映射构图：通过水面、玻璃等反射人物形象，形成虚实对照。
```

## 截图 4

### 16. 胸像构图
```
胸像构图：取景至胸部位位置，兼顾面部表情、手势和服装领口细节。
```

### 17. 膝上构图
```
膝上构图：画面截取至膝部以上，平衡人物动作与环境信息。
```

### 18. 框中框构图
```
框中框构图：利用栏杆、窗框等边框引导视线聚焦主体。
```

### 19. 前景遮挡构图（二）
```
前景遮挡构图：以前景树叶、栏杆等进行局部遮挡，营造拍摄感与空间纵深。
```
> **注：** 与截图 3 第 4 条内容相同。

### 20. 对角线动态构图
```
对角线动态构图：让道路、栏杆等形成对角线，强化速度感与视觉推进力。
```

## 截图 5

### 21. 鸟瞰
```
鸟瞰：垂直俯瞰视角，展现场景布局与几何美感
```

### 22. 荷兰角
```
荷兰角：画面倾斜构图，营造动感、紧张或不稳定感
```

### 23. 三分法
```
三分法：将人物放在三分线交点或线条上，构图更自然。
```

### 24. 引导线
```
引导线：利用道路、栏杆等线条引导视线，增强纵深感。
```

### 25. 头肩近景（二）
```
镜头取人物头部至肩部，保留发丝与眼神细节，背景轻度虚化。
```
> **注：** 与截图 1 第 1 条内容基本相同。

## 截图 6

### 26. 远景
```
远景：人物在环境中占较小比例，强调环境氛围。
```

### 27. 大远景
```
大远景：人物极小，突出宏大环境与空间感。
```

### 28. 过肩镜头
```
过肩镜头：从人物肩膀后方拍摄，营造代入感与视线引导
```

### 29. 低角度仰拍（一）
```
低角度：从下方仰拍人物，增强气势与视觉冲击力。
```

### 30. 低角度仰拍（二）
```
低角度：从下方仰拍人物，增强气势与视觉冲击力。
```
> **注：** 与本截图第 4 条内容完全相同。

---

## OCR 说明

- 全部 30 条提示词均已忠实转录，保留原文用词与标点。
- 重复条目说明：
  - "头肩近景"出现于截图 1 和截图 5（第 1 条 / 第 25 条），内容基本一致。
  - "前景遮挡构图"出现于截图 3 和截图 4（第 14 条 / 第 19 条），内容完全相同。
  - "低角度仰拍"在截图 6 内部重复两次（第 29、30 条），内容完全相同。
- 以上重复均已分别收录并标注，保留原始截图的完整信息。

<a id="goutu-3"></a>
### Renaissance 平面构成（原 renaissance_poster_prompt.md）

# 平面构成海报提示词（主题：Renaissance）

> 用途：AI 图像生成，生成现代设计感的平面构成海报。
> 风格：几何感、镂空排版、反色蒙版、天蓝 + 银灰冷色调、英日文字点缀。

---

## 主题与风格
- 主题：**Renaissance**
- 平面构成海报，整体充满几何感
- 部分构成要素使用**镂空排版**
- 用**反色蒙版**遮住人物一部分，呈现现代设计感

## 人物（基于参考图）
- 以给出参考图的场景人物为标准
- 人物动作改为：**十指交叉、胸前交握**
- 表情：**低垂眼眸**

## 配色
- 以**天蓝色和银灰色**为主
- 其他冷色为辅

## 文字
- 加入英文、日文文字点缀
- 图片中**必须包含文字「ヰ世界情緒」**

---

## 调用建议
- 使用时需提供参考图（场景人物），并明确其原动作以便改为「胸前交握 + 低垂眼眸」。
- 可追加：`graphic design poster, geometric composition, knockout typography, duotone, modern editorial` 强化平面构成感。

<a id="goutu-4"></a>
### 设计可视化合集（原 design_visual_prompts.md）

# 设计 / 可视化类提示词（5 条合集）

> 用途：AI 图像生成，偏产品、教学、技术架构、UI、科普封面等「信息可视化」图。
> 说明：以下均含【占位符】，使用时替换为具体内容即可。

---

## 一、产品爆炸视图拆解图
生成一张「【产品名】」的爆炸视图拆解图。

**画面要求：**
1. 横版 16:9，科技产品说明书风格；
2. 产品悬浮在画面中央，各组件沿结构方向分层展开；
3. 每个关键组件用中文标注名称；
4. 用细线连接组件和说明框；
5. 右侧列出 3-5 个核心卖点；
6. 材质要真实：金属、玻璃、塑料、织物等质感明确；
7. 背景干净，浅灰或白色，带轻微阴影；
8. 整体像苹果官网 / 科技发布会里的产品结构图。

**组件包括：**
- 【组件1】/ 【组件2】/ 【组件3】/ 【组件4】

**禁止：** 乱码、错别字、过度赛博朋克、组件乱飞

---

## 二、黑板粉笔风格教学图
生成一张黑板粉笔风格的中文教学图，主题是「【主题】」。

**画面要求：**
1. 横版 16:9；
2. 深绿色或黑色黑板背景；
3. 使用白色、浅黄、浅蓝粉笔线条；
4. 画面像老师在黑板上一步步讲解；
5. 包含标题、3-5 个知识点、箭头、简笔画图解；
6. 中文文字清晰，字数控制，不要密密麻麻；
7. 用一个核心视觉比喻解释主题；
8. 保持手绘感，但排版要整齐。

**内容结构：**
- 标题：【标题】
- 第一步：【内容】
- 第二步：【内容】
- 第三步：【内容】
- 结论：【一句话总结】

**不要：** 真实照片、水印、英文乱码

---

## 三、现代技术架构图
生成一张现代技术架构图，主题是「【系统名】」。

**画面要求：**
1. 横版 16:9；
2. 风格类似专业技术白皮书里的架构图；
3. 包含以下模块：用户入口、API 网关、业务服务、数据库、消息队列、模型服务、监控告警；
4. 模块之间用箭头连接，箭头方向要符合调用链路；
5. 每个模块使用中文标签；
6. 背景简洁，线条清晰，信息层级明确；
7. 使用蓝灰色科技风，不要炫光，不要过度装饰；
8. 小字必须清楚可读。

**补充业务逻辑：** 【粘贴你的系统流程】

---

## 四、虚构 App 中文 UI 界面截图
生成一张虚构 App 的中文 UI 界面截图，主题是「【产品/功能】」。

**画面要求：**
1. 手机竖屏 9:16；
2. UI 看起来像真实可用的产品原型，而不是概念插画；
3. 顶部有清晰导航栏，中间是核心内容区，底部有操作按钮；
4. 使用现代中文互联网产品设计风格；
5. 字体清晰，层级明确，留白舒服；
6. 内容全部为虚构示例，不要使用真实平台 Logo；
7. 不要出现真实名人、真实新闻、真实账号；
8. 适合用作产品概念图、功能说明图或演示稿。

**页面内容：**
- 页面标题：【标题】
- 核心模块1：【内容】
- 核心模块2：【内容】
- 核心按钮：【按钮文案】

---

## 五、科普文章公众号封面图
为一篇中文科普文章生成公众号封面图。
- 文章标题：「【标题】」
- 核心观点：「【一句话解释文章在讲什么】」

**画面要求：**
1. 横版 16:9；
2. 封面需要有一个强视觉隐喻，不要只是堆元素；
3. 主体放在画面中央偏左，右侧或上方留标题空间；
4. 风格：明亮、聪明、有一点荒诞幽默，但不要恐怖；
5. 画面像高质量科普杂志封面；
6. 使用干净的光影、清晰主体、少量辅助元素；
7. 不要出现任何文字，标题后期再加；
8. 不要 Logo，不要水印，不要复杂背景。

---

## 调用建议
- 全部为模板型提示词，复制后把【占位符】替换为实际内容即可使用。
- 若某条需反复使用，可单独拆成独立文件，告诉我即可。

<a id="goutu-5"></a>
### 拔剑视频分镜（原 video_sword_storyboard_prompt.md）

# 视频生成分镜脚本（开天辟地 / 剑）

> 用途：视频生成（图生视频 / 分镜），需提供【@图1】【@图2】两张参考图。
> 时长：5 秒，3 个镜头段落。

---

## 分镜脚本

**0–1s**：首帧为【@图1】，【@图2】人物剪影的一只手去拿【@图1】的长剑，并给这只手特写，拿到剑柄之后，身体微侧。

**1–3s**：【@图2】人物发力，开天辟地拿着长剑【@图1】从右上向左下划出一道纯黑色的弧线。镜头跟随剑刃运动，轻微晃动，增强力量感。

**3–5s**：剑刃和纯黑色弧线定格在画面中央，形成强烈的视觉焦点。镜头推近，剑刃占据画面主体。

---

## 调用建议
- 需提供【@图1】（含长剑的图）与【@图2】（人物图）两张参考图。
- 适合用于图生视频工具，按段落分别生成再剪辑，或整体作为一段 prompt 输入。

<a id="goutu-6"></a>
### 汴京一镜到底（原 bianjing_one_shot_video_prompt.md）

# 汴京春晓 剧情穿越一镜到底提示词

> 来源：图片截图（bilibili 黑脸木木AIGC）
> 组合方式：由「上」「下」两部分截图合并而成，共 30 秒 / 1-10 节点

---

## 【核心强制基底】

- **唯一画面基础**：北宋汴京早市大全景俯视图（高密度人群，虹桥，汴河，孙羊正店，漕船，书院，民居）
- **绝对禁令**：严禁出现任何现代物品，水印，严禁出现红色标注线或节点数字。绝对禁止出现任何红色箭头，红色轨迹线条，节点数字，标注（如），草图标记，最终成品须为纯净无瑕的电影画面
- **空间锁定**：所有古建筑，桥梁，街道，河流，船只及人物的相对位置，透视关系必须与原图完全一致，不可改变原有构图

---

## 【视觉风格与运镜基调】

- **风格定位**：实景拍摄质感（Cinematic Live Action），电影级调色，高动态范围（HDR），浅景深，8K超高清分辨率
- **光线设定**：日出后柔和的暖金色侧逆光，丁达尔光效穿透晨雾与炊烟，明暗过渡自然，屋何与街道立体感强
- **镜头设定**：FPV第一人称视角，一镜到底
- **运镜载体**：镜头由一个微弱的，带有流动感的白金色魔法粒子光点作为视觉引导载体，贴地或贴物飞行，速度感适中，模拟昆虫或小精灵视角的灵动穿梭
- **氛围基调**：活色生香的北宋烟火气与仙气并存，市井讨价还价的争吵，早餐摊的热气，达官贵人的宴饮，书院的朗朗书声，纤夫的号子等环境音效需在画面中具象化

整体场景为 北宋汴京早市大全景俯视图，镜头运镜轨迹参考为 原图的红色标注（成片禁止带有红色标注）

---

## 【详细分镜脚本（30秒 / 1-10节点）】

### [0-3秒] 节点 1 → 节点 2：市井讨价还价

- **画面内容**：镜头从画面右下角（节点1）低空启动，化作白金色光点贴地向前飞行，穿过挂着蓝布棚子的早市摊位，左侧一位穿着粗布短褐的菜农正弯腰整理青菜，右侧一位戴着幞头的顾客指着白菜与其讨价还价
- **人物细节**：菜农抬起头，眉头微皱，大声说道：
  > "客官，你看这菜叶上还挂着露水，昨儿个卖你三文，今儿个这价可不能再降了，"
  > 顾客哈哈一笑，伸手去掏钱袋：
  > "市价如此，你这菜虽好，若不便宜两文，我便去隔壁买去，"
- **动作捕捉**：两人手部动作幅度较大，伴随着生动的面部表情（菜农急切，顾客狡黠），镜头微微晃动，模拟光点飞行的轻盈感，不惊扰二人交易

### [3-6秒] 节点 2 → 节点 3：烟火气早餐摊

- **画面内容**：镜头顺着人流向左上方滑行（节点2至节点3），穿过一个冒着热气的早点摊，摊主是一位满脸红光的胖大婶，正熟练地拉扯面团
- **人物细节**：一位赶路的脚夫端着碗蹲在路边，呼噜噜地吃着热气腾腾的包子，嘴角沾着油渍也顾不上擦，他对面坐着一位书生模样的年轻人，正用筷子夹起一根油条，笑着对摊主说："老板娘，你家这豆浆真是愈发醇厚了，赶考路上全靠它提神，"摊主回头笑道："客气了客气了，愿公子金榜题名，"
- **环境互动**：镜头穿过升腾的白色蒸汽，光点在蒸汽中若隐若现，增强了"仙气"与"烟火"的交融感

### [6-9秒] 节点 3 → 节点 4：孙羊正店的奢华盛宴

- **画面内容**：镜头猛然拉升，贴着屋顶瓦片向左上方疾驰（节点3至节点4），瞬间穿入"孙羊正店"朱红大门内，店内宽敞明亮，雕梁画栋，光线透过窗棂洒在八仙桌上，
- **人物细节**：几位穿着锦缎长袍，头戴王冠的达官贵人围坐一桌，一位富商举杯站起，满脸堆笑："李大人，听闻您今日莅临，特备薄酒，祝您仕途顺遂，步步高升，"对面的官员微微颔首，端起酒杯轻抿一口，神情倨傲却又带着客套："王员外客气了，些许薄面，李某记在心里，"
- **运镜质感**：此处运镜速度稍缓，体现尊贵感，光点在厅堂内优雅盘旋，照亮青铜酒器与精致菜肴，

### [9-12秒] 节点 4 → 节点 5：虹桥上的赶早路人

- **画面内容**：镜头从正店后窗穿出，迅速向右上方攀升（节点4至节点5），来到虹桥桥头，桥面上人头攒动，摩肩接踵，
- **人物细节**：一位老者牵着一头毛驴，正焦急地对前方挡路的挑夫喊道："借过，借过，小孙子的药还在城里等着救命呢，"挑夫闻言赶紧侧身，憨厚一笑："哎，老哥你快走，莫耽误了事，"旁边几位士子模样的人正并肩而行，高谈阔论："昨夜观星象，似有不祥之兆，"
- **动态表现**：镜头在密集的人群头顶低空掠过，人物纷纷向两侧避让，表情丰富（焦急，匆忙，闲适），展现了早高峰的拥挤与活力，

### [12-15秒] 节点 5 → 节点 6：书院的朗朗书声

- **画面内容**：镜头越过虹桥，向左上方飞去（节点5至节点6），钻入一片相对清幽的街区，画面左侧出现一座书院，朱红门楣上"明伦堂"三字清晰可见，
- **人物细节**：院内传来朗朗书声，几名学童正摇头晃脑地诵读论语，一位身着青衫的教书先生手持戒尺，正轻声纠正其中一人的读音："'学而时习之'，这'习'字，要读出鸟儿练习飞翔的勤勉之意，你再读一遍，"学童脸涨得通红，大声跟读，
- **光影氛围**：此处光线略暗，晨光透过窗纸洒入，营造出静谧，专注的学术氛围，光点在书卷与先生的胡须间轻盈飞舞，

### [15-18秒] 节点 6 → 节点 7：贵族小姐的晨起梳妆

- **画面内容**：镜头贴着书院高墙向上攀升（节点6至节点7），越过墙头，窥见墙内一座精致庭院，一位贵族小姐正临栏梳妆，丫鬟手持铜镜与木梳，
- **人物细节**：小姐对着铜镜轻抚云鬓，满意地点点头，轻声对丫鬟说："今日上元灯会，这胭脂水粉可得细细涂抹，莫要让那些公子哥儿看低了去，"丫鬟一边递上簪子一边笑道："小姐天生丽质，便是素面朝天也是这汴京城最美的风景，"
- **镜头语言**：镜头在庭院外围小心翼翼地环绕飞行，透过花枝的间隙向内窥视，展现了闺阁生活的私密与娇贵，

### [18-21秒] 节点 7 → 节点 8：河畔的捣衣声

- **画面内容**：镜头从庭院右上方斜切而出（节点7至节点8），滑向临河的居民区，几名妇人蹲在青石板上捣衣，棒槌起落间水花四溅，
- **人物细节**：领头的妇人直起腰捶打后背，与旁边洗衣的邻居闲聊："你家相公昨儿个下工回来，可带回什么新鲜物事了，"邻居笑着回道："就带了二两肉回来，晚上熬汤给娃补补，这日子啊，总算有盼头了，"晾衣绳上挂满五颜六色的衣裳，随风轻扬，
- **环境互动**：镜头贴近水面滑行，水面倒影随着捣衣的震动泛起涟漪，光点在湿漉漉的石板路上跳跃，

### [21-24秒] 节点 8 → 节点 9：漕船上的号子声

- **画面内容**：镜头顺势滑向河边（节点8至节点9），聚焦在一艘满载货物的漕船上，船头老船工赤膊掌舵，对船尾伙计喊着号子，
- **人物细节**：老船工满脸皱纹，眼神坚毅，大声吼道："稳住橹，前面水深，莫要偏了方向，"船尾伙计应声调整，汗珠顺着脸颊滴落，回应道："晓得，大叔，这船载了这么多货，到了码头定能卖个好价钱，"
- **运镜质感**：镜头在船舷边低空快速掠过，激起的水花几乎要溅到镜头上，增强了速度感与力量感，

### [24-30秒] 节点 9 → 节点 10：归途与全景收束

- **画面内容**：镜头与漕船并行一段后，猛然拔高（节点9至节点10），穿过层层叠叠的屋檐与炊烟，向起点所在的制高点缓缓飞去，
- **画面细节**：随着高度上升，画面逐渐展现出汴京城的宏大全景，虹桥横跨汴河，货船穿梭不息，街巷网络清晰可见，
- **结尾定格**：镜头最终悬停在半空，俯瞰整座汴京城在晨光中苏醒，炊烟袅袅升腾，丁达尔光束穿过云层与炊烟交织，画面定格在繁华壮丽的画卷上，余韵悠长，

<a id="goutu-7"></a>
### 猫狗客厅（原 cat_golden_retriever_storyboard.md）

# 猫咪与金毛犬视频分镜脚本

> 来源：图片截图

---

## 一、全局规格与氛围

- **画幅规格**：16:9 电影宽画幅
- **视觉质感**：8K 超高清，写实电影级 CG，2D 插画蒸汽波风格，电影级胶片颗粒质感
- **运镜方式**：全片一镜到底、匀速运镜、无镜头跳跃
- **整体氛围**：深夜客厅，冷色月光，忽明忽暗的室内灯光，强明暗对比，低饱和暗调，悬疑、肃杀、权谋压迫感
- **音效设计**：纯环境原声，猫咪轻踩湿地面细微声响、远处微弱路灯电流声，全程无背景音乐、无字幕、无水印、无多余特效。

---

## 二、角色设定

### 四只高冷猫咪

成年猫咪，体态挺拔，气质冷峻，眼神锐利，动作克制，呈现"权力对峙"状态。全员无可爱萌态，姿态高傲、沉稳、腹黑。

### 金毛犬

最后出场。体型高大，毛发金棕色，初登场姿态霸气、步伐稳健、眼神严肃，像突然闯入权谋会议的"重量级新势力"。随后意外滑倒，动作滑稽，气场瞬间崩塌，形成强烈喜剧反差。

---

## 三、详细分镜

### 分镜 1｜00:00-00:02 中景起幅 · 弧形左移

**镜头运动**：中景起幅，镜头平稳静止起幅后，匀速顺滑向左侧弧形横移。

**画面内容**：深夜客厅内，猫 1 侧身优雅伫立，头颅微低，身形沉稳，像蛰伏沉思。片刻后，他高傲抬头，直视镜头，眼神疏离不屑，充满城府气场。

**视觉处理**：前景轻微失焦虚化，保留室内朦胧层次，焦点牢牢锁定猫咪主体。冷色灯光侧逆光打亮猫身，明暗切割强烈，暗调冷色氛围统一。

---

### 分镜 2｜00:02-00:05 拉焦切镜 · 贴脸特写

**镜头运动**：镜头持续向左弧形横移，同步极速前景拉焦。

**画面内容**：画面盲区中，猫 2 猛然转头直面镜头。低角度仰拍，极致贴脸大特写，瞬间填满前景画面。猫咪眼神冷酷凌厉，蔑视感拉满，死死锁定镜头。

**视觉处理**：后方猫 1 完全虚化退至远景，前后景形成超强空间拉扯张力。焦点精准锁死猫咪面部与眼神细节，背景客厅全盘虚化。冷硬侧光勾勒脸部轮廓，悬疑压迫感爆发。

---

### 分镜 3｜00:05-00:08 后拉摇移 · 卡位特写

**镜头运动**：镜头快速向后拉远，同步持续向左顺滑摇移。

**画面内容**：特写的猫 2 随镜头后拉收为中景，沉稳伫立房中。镜头持续拓展画面空间，猫 3 从画面左侧盲区突然卡位出镜，占据绝对前景，形成面部特写。猫 3 昂首抬颅，居高临下俯视镜头，神态张扬凌厉，自带嘲弄高傲的掌权气场。

**视觉处理**：焦点随镜头移动，最终精准定格在猫 3 面部。深夜微光硬光打亮主体，暗调权谋氛围持续拉满。

---

### 分镜 4｜00:08-00:11 斜向后撤升起 · 压轴登场

**镜头运动**：镜头不间断执行大范围斜向后撤 + 缓慢升起的摇臂顺滑运动，画面空间层层拓展，视野倍数放大。

**画面内容**：画面正中央，猫 4 压轴亮相，稳居 C 位。他身姿沉稳霸气，伫立客厅中央，体态松弛且极具掌控力，眼神深沉凛冽，呈现俯瞰全局、掌控一切的王者气场。四只猫咪形成明显权力对峙格局，气氛肃杀。

**视觉处理**：焦点随镜头后撤精准对焦，清晰定格 C 位猫咪主体。全景铺开，远处深邃，冷光错落，明暗对比极致，高级暗调电影感拉满。

---

### 分镜 5｜00:11-00:13 金毛闯入 · 气场反转

**镜头运动**：镜头继续匀速后撤，保持一镜到底，画面空间进一步打开。

**画面内容**：就在四只猫咪形成权力定格的瞬间，客厅后方一扇门被缓慢推开。一只体型高大的金毛突然闯入画面，金棕色毛发被冷色月光勾出轮廓。

金毛初登场姿态极其霸气，步伐沉重稳健，眼神严肃，像突然介入猫国权谋会议的"外来强援"。四只猫咪同时将目光转向金毛，气氛短暂凝固。

**视觉处理**：金毛先以强势剪影和低角度构图出场，压迫感接近高潮。冷色月光从背后打亮金毛轮廓，客厅内明暗对比进一步增强。

---

### 分镜 6｜00:13-00:15 滑倒翻车 · 滑稽破功

**镜头运动**：镜头轻微下沉并保持静止，形成大全景落幅。

**画面内容**：金毛正准备摆出威严姿态，却一脚踩过客厅地面的湿滑区域，身体突然失衡。前爪打滑，后脚翘起，整个身体狼狈地向前扑出，最终重重摔成一个滑稽的趴地姿势。

原本严肃的表情瞬间变成呆萌错愕，金毛的"霸气登场"彻底破功。

**视觉处理**：这一帧保留电影级冷光和暗调环境，但主体动作反差极强，严肃构图被滑稽动作突然打破。

---

### 分镜 7｜00:15 大全景落幅 · 猫群黑线定格

**镜头运动**：镜头匀速完全拉远至超大全景，最终定格。

**画面内容**：四只猫咪错落伫立在客厅核心位置，原本两两制衡、气场对峙。此刻，他们全部看向摔倒在地的金毛，表情从冷峻转为无语。四只猫脸上都呈现出明显的黑线式鄙夷反应：皱眉、眯眼、耳朵后压，眼神像在看一场严重破坏气氛的意外事故。金毛趴在地上，试图抬头，表情无辜又尴尬。

**最终画面**：深夜客厅幽暗静谧，冷光从窗外渗入。四只高冷猫咪保持权力站位，但全场焦点已经被一只滑倒的金毛抢走。悬疑权谋气氛被彻底破坏，画面在荒诞又滑稽的反差中静态收镜。

---

## 四、音效建议

音效建议在原环境声基础上加入：

金毛爪子踩过湿地面的轻微"啪嗒"声、金毛滑倒时短促的身体摩擦声、金毛摔落后的轻微闷响、四只猫咪沉默无语的安静停顿感。

**注意**：不要加入夸张卡通音效，否则会破坏"严肃氛围被意外打破"的高级喜剧反差。

<a id="goutu-8"></a>
### 温泉视频分镜（红发少女）（原 video_onsen_storyboard_prompt.md）

# 视频生成分镜脚本（温泉 / 红发少女）

> 用途：视频生成（图生视频 / 分镜），需提供「图片卡1」「图片卡2」两张参考图。
> 风格：顶级现代二次元 3D 渲染风过场动画，温馨私密疗愈氛围。

---

## 分镜脚本

| 镜号 | 景别 / 角度 | 运镜 | 画面内容 | BGM / 音效 / 旁白 | 时长 |
|------|-----------|------|----------|------------------|------|
| 1 | 特写 / 后侧低角度 | 固定 | 镜头从角色背后起始。女性角色正在温泉中，背对镜头。背景是带有古典韵味的室内建筑，墙上有亮起的复古壁灯。池边有岩石和紫色小花，水面散发着浓郁的白色蒸汽，遮挡了部分身体。 | BGM：节奏感轻快的 Chill-hop / Lo-fi 音乐；音效：细微的温泉流水声和蒸汽升腾的白噪音；旁白：无 | 1 |
| 2 | 中景 / 侧后方 | 环绕 / 左移 | 镜头向左缓缓绕过头，露出半张脸。发丝质感细腻。光影在她的肩膀和背部皮肤上形成柔和的明暗交界。水汽持续缭绕，营造出朦胧感。 | BGM：延续；音效：延续；旁白：无 | 1 |
| 3 | 特写 / 平视 | 微推 | 角色完全转过身面向镜头。她拥有黑色的瞳孔，眼神温柔且深邃。鼻梁挺拔，嘴唇微闭。水雾在她面前飘过，增加了画面的深度感。然后人物背靠池塘边缓慢进入池水中。 | BGM：延续；音效：延续；旁白：无 | 1 |
| 4 | 特写 / 平视 | 固定 / 角色动作 | 参考图片卡2 人物微微低头，双手交叉叠放在温泉池边的木质边缘上，身体前倾靠在手臂上。她眨着眼睛露出甜美的微笑，展现出极其放松的状态。 | BGM：节奏重音强化；音效：轻微的衣物与木材摩擦声；旁白：无 | 1 |
| 5 | 近景 / 平视 | 固定 | 角色睁开眼，近距离直视镜头（打破第四面墙），眼神充满温柔笑意。光影从上方打下来，勾勒出头发的金色高光和脸部的立体感。背景的壁灯产生柔和的虚化光斑。人物的衣服不要做任何改动。 | BGM：节奏持续至结束；音效：氛围环境音淡出；旁白：无 | 1 |

## 总结描述

### 画面整体风格
该视频呈现了顶级的现代二次元 3D 渲染风格的高级过场动画。

- **色彩与光影**：营造出一种温馨、私密且疗愈的氛围。采用了体积光效果来表现温泉的蒸汽，使光影具有厚度感。
- **角色设计**：角色细节丰富，材质表现力极强（金属质感、丝织品纹理、皮肤的柔光感）。
- **构图**：镜头运用了前景（岩石、花朵）、中景（角色）、背景（古典建筑）的层次划分，增加了画面的空间感。

> 人物要严格按照参考图进行生成，不可以更改人物模型。

---

## 调用建议
- 需提供「图片卡1」（温泉背影 / 红发少女）与「图片卡2」（正面角色）两张参考图，且两图人物模型须一致。
- 可逐镜生成后剪辑，或整体作为分镜脚本输入视频工具。


<a id="zhoubian"></a>
## 四、周边

- [立体冰箱贴转绘（原 fridge_magnet_prompt.md）](#zhoubian-1)
- [产品打光 · 高端商品摄影（原「产品打光」提示词）](#zhoubian-2)
- [电商商品图 01｜白底图精修](#zhoubian-3)
- [电商商品图 02｜主图场景融合](#zhoubian-4)
- [电商商品图 03｜产品光效增强](#zhoubian-5)
- [电商商品图 04｜3D 渲染材质](#zhoubian-6)
- [电商商品图 05｜模特换装](#zhoubian-7)
- [电商商品图 06｜服装平铺图](#zhoubian-8)
- [电商商品图 07｜鞋类白底图](#zhoubian-9)
- [电商商品图 08｜美妆口红](#zhoubian-10)
- [电商商品图 09｜护肤品](#zhoubian-11)
- [电商商品图 10｜食品饮料](#zhoubian-12)
- [电商商品图 11｜珠宝首饰](#zhoubian-13)
- [电商商品图 12｜手表](#zhoubian-14)
- [电商商品图 13｜3C 数码](#zhoubian-15)
- [电商商品图 14｜家电](#zhoubian-16)
- [电商商品图 15｜家具](#zhoubian-17)
- [电商商品图 16｜家居饰品](#zhoubian-18)
- [电商商品图 17｜宠物用品](#zhoubian-19)
- [电商商品图 18｜母婴用品](#zhoubian-20)
- [电商商品图 19｜运动户外](#zhoubian-21)
- [电商商品图 20｜汽车用品](#zhoubian-22)
- [漆器螺钿｜白虎祥云·金丝云纹（Midjourney · 9:16）](#zhoubian-23)

<a id="zhoubian-1"></a>
### 立体冰箱贴转绘（原 fridge_magnet_prompt.md）

# 立体冰箱贴转绘提示词（旅游纪念磁贴）

> 用途：AI 图像生成，将输入图中的主体建筑 / 场景转绘为一枚旅游纪念冰箱贴。
> 风格：商品化、精致高级、有收藏感，像真实可售卖的高品质城市纪念磁贴。

---

## 任务
将输入图中的【主体建筑 / 场景】设计成一枚旅游纪念冰箱贴。

## 轮廓与构图
- 采用**规整、完整、对称**的异形轮廓
- **主体居中**的组合式构图
- 底部设置**明显且更大**的题签区域

## 工艺质感
- 细金属包边
- 珐琅 / 烤漆填色
- 轻微浮雕层次
- 高完成度商品化表现

## 辅助装饰
可搭配【花卉 / 树木 / 山形 / 城市元素】作为辅助装饰。构图紧凑、平衡、饱满，边缘利落统一，**不要零碎杂乱**。

## 题签文字（底部艺术文字）
- 字体更大、更醒目，具有装饰性和设计感
- 文字在整体画面中占比更突出
- 保证清晰易读，与冰箱贴整体风格统一
- 作用：强化主题和视觉焦点

## 整体气质
精致、高级、有收藏感，像真实可售卖的高品质城市纪念磁贴。

## 背景与视角
- 背景为**简洁白底**
- **正面展示视角**
- 带轻微自然阴影

---

## 调用建议
- 使用时需提供输入图（主体建筑 / 场景），本提示词不含具体参考图。
- 可追加通用后缀增强商品质感：`product render, collectible enamel pin magnet, clean white background, soft drop shadow, front view`。
- 若需指定城市名 / 地标名，填入底部题签文字处即可。

<a id="zhoubian-2"></a>
### 产品打光 · 高端商品摄影（原「产品打光」提示词）

> 用途：为已有产品图重新打光，生成高端商业广告级产品摄影。
> 风格：Octane 渲染、8K 超写实、电影感体积光、极简科技产品摄影。
> 注意：需提供原始产品图作为参考，提示词要求「保持参考图材质和细节不变、不要改变产品角度」。

一副高端无线头戴式耳机放置在深色弧形地平线上，强烈的背光从后方射入，沿边缘勾勒出灿烂的轮廓光，电影感的体积光效果，底部有发光的光漏。保持参考图材质和细节不变。极简科技产品摄影，低视角，带有柔和蓝色渐变的干净背景。高端广告风格，Octane渲染，8k，超写实，光线追踪，不要改变产品角度。

<a id="zhoubian-3"></a>
### 电商商品图 01｜白底图精修

产品置于纯白无影背景，主体居中，边缘干净利落，完整保留原始结构、比例与细节。采用大面积柔光箱照明，高光过渡柔和，阴影极淡且自然落地。金属件提亮但不过曝，玻璃通透不发灰，塑料哑光不油腻。彻底清除指纹、灰尘、划痕、毛絮与瑕疵，让产品呈现全新状态。色温控制在五千六百开尔文，亮度均匀，对比适中，锐度清晰。输出电商白底主图，适合淘宝京东拼多多亚马逊等平台，画面无杂物，无多余投影，无抠图痕迹，满足平台规范并提升点击率。

<a id="zhoubian-4"></a>
### 电商商品图 02｜主图场景融合

把产品放进真实生活场景，保持产品位置、透视和细节不变。重新设定环境光，让产品高光、阴影、色温与环境完全一致。桌面反射、地面倒影、背景虚化自然衔接，去掉生硬抠图边，消除视觉接缝。融合元素不抢主体，暖调家居氛围，光线从左上方进入，阴影柔和，产品质感突出。适合详情页首图与信息流广告，画面真实，无违和，无重影，无悬浮感。整体色调统一，空间层次分明，消费者一眼能感知产品使用场景，从而增强购买欲望。

<a id="zhoubian-5"></a>
### 电商商品图 03｜产品光效增强

保留产品原始细节和背景完整，围绕内部机械元件加入橙蓝双色动态光效。橙色代表能量，蓝色代表科技，光带沿结构流动，粒子悬浮，线条拉丝。高饱和，强光晕，暗部深邃，亮部不溢。镜头光斑轻微，背景压暗，主体锐利。适合 3C 数码、电竞外设、智能硬件主图，呈现酷炫未来感，视觉冲击强。光效不遮挡产品关键结构，不改变原有颜色，不产生噪点，让画面具有强烈科技氛围，提升点击率与转化率。

<a id="zhoubian-6"></a>
### 电商商品图 04｜3D 渲染材质

产品放在纯白影棚，3D 渲染精准还原颜色与材质。玻璃表现通透折射，塑料表现细腻哑光，金属表现拉丝与高光，皮革表现纹理与柔韧。清除指纹、灰尘与瑕疵，产品崭新。光影立体，主光柔和，辅光均匀，轮廓光勾边。提升整体质感和高级感，突出精致细节。符合电商主图标准，适合美妆、珠宝、家电、数码。渲染无噪点，无穿模，无过曝，材质反射准确，颜色不偏，画面干净高级，能够直接用于详情页与广告投放。

<a id="zhoubian-7"></a>
### 电商商品图 05｜模特换装

保持模特面部、姿势、体型不变，将服装自然替换为目标款式。布料贴合身体，褶皱随动作变化，领口袖口下摆准确。光源与肤色协调，阴影落在正确位置。保留原背景或替换为简洁影棚。服装颜色不偏，材质清晰，纹理可见。适合服装电商测款、详情页展示、广告图制作。真实自然，无穿模，无违和，无僵硬感。模特气质与服装风格匹配，画面时尚干净，能够快速呈现上身效果，降低退货率并提高转化。

<a id="zhoubian-8"></a>
### 电商商品图 06｜服装平铺图

服装平铺于干净背景，版型对称，领口、袖口、下摆、拉链、纽扣细节完整。布料自然垂坠，褶皱少量且真实。柔光照明，颜色准确，纹理清晰，无阴影干扰。背景可选浅灰、米白或品牌色。适合淘宝主图、详情页规格图、跨境电商列表。画面整洁，质感高级，不皱乱，不偏色，不露线头。服装比例真实，不拉伸，不压缩，让消费者清楚看到版型与面料，提升购买信心。

<a id="zhoubian-9"></a>
### 电商商品图 07｜鞋类白底图

单只鞋或成对鞋置于纯白背景，角度四分之三侧面，展示鞋头、鞋侧、鞋底、鞋跟。保留皮革纹理、网布孔洞、橡胶纹路。柔光箱照明，高光柔和，阴影淡。清除灰尘、胶水痕、线头与瑕疵。鞋型饱满，立体感强。适合运动鞋、皮鞋、女鞋、童鞋电商主图。清晰锐利，颜色准确，符合平台白底规范。鞋带系法自然，鞋舌不歪，鞋底纹路清晰，整体呈现崭新状态，让消费者快速判断款式与品质。

<a id="zhoubian-10"></a>
### 电商商品图 08｜美妆口红

口红置于高级化妆台，膏体切面锐利，外壳金属反光。背景虚化，点缀花瓣、水珠、丝绸。光从侧逆方向来，膏体滋润，颜色饱满。色号准确，不偏色。高光细腻，阴影柔和。适合口红详情页、小红书配图、直播封面。氛围精致，女性向，轻奢，画面干净，主体突出，无杂乱元素。膏体不融化，不裂纹，外壳无指纹，色号与实物一致，让消费者产生强烈试色欲望。

<a id="zhoubian-11"></a>
### 电商商品图 09｜护肤品

护肤品瓶身立于水面或石台，水波轻漾，倒影清晰。瓶身玻璃通透，液体色泽真实，泵头塑料哑光。光感清透，冷调或自然调。背景有植物、水汽、光斑。强调补水、修护、纯净。适合精华、面霜、面膜电商图。画面高级，成分感强，不油腻，不假亮，细节锐利，氛围安静。瓶身标签清晰，液体不浑浊，水珠自然，整体传递安全有效与温和护肤的品牌印象。

<a id="zhoubian-12"></a>
### 电商商品图 10｜食品饮料

饮料罐或瓶置于冰块、水花、水果之间，水珠凝结，气泡上升。液体颜色真实，包装标签清晰。逆光打透液体，高光闪亮。背景虚化，色彩鲜艳。适合夏季饮品、汽水、果汁、啤酒电商主图。画面冰凉，解渴，动感，水花冻结瞬间，食欲感强，无违和，无过期感。冰块通透，水果新鲜，液体不溢出，标签不遮挡，让消费者立刻产生购买与饮用冲动。

<a id="zhoubian-13"></a>
### 电商商品图 11｜珠宝首饰

珠宝放在黑色丝绒或镜面，钻石火彩强烈，金属爪镶清晰。微距镜头，景深极浅，焦点在宝石。灯光多角度，反射细腻，无过曝。背景暗调，光斑柔和。适合钻戒、项链、耳环电商详情页。画面奢华，纯净，高贵，细节锐利，质感真实，无杂质，无划痕。宝石颜色准确，金属无氧化，镶嵌牢固，整体呈现高级珠宝的珍贵感，提升客单价与品牌调性。

<a id="zhoubian-14"></a>
### 电商商品图 12｜手表

手表置于岩石、金属或皮革表面，表盘指针清晰，表带纹理可见。玻璃表镜反光自然，金属拉丝细腻。侧光勾勒轮廓，阴影沉稳。适合男士表、女士表、智能手表主图。画面硬朗，精密，高级，时间感强，背景不抢主体，颜色准确，无指纹。表盘刻度清晰，指针位置合理，表带扣合自然，整体呈现精密工艺与可靠品质，吸引注重细节的消费者。

<a id="zhoubian-15"></a>
### 电商商品图 13｜3C 数码

手机、耳机、键盘、鼠标置于科技感桌面，暗色背景，蓝紫光效。产品边缘发光，屏幕显示纯净画面。金属边框高光，塑料哑光。粒子悬浮，线条流动。适合数码配件电商主图。画面酷炫，未来感，专业，细节清晰，光效不遮主体，无噪点，无杂乱。屏幕内容不侵权，接口清晰，按键完整，整体呈现高性能与科技美学，吸引年轻数码爱好者点击。

<a id="zhoubian-16"></a>
### 电商商品图 14｜家电

家电置于现代厨房或客厅，环境整洁，光线明亮。产品材质准确，不锈钢反光，玻璃通透，塑料细腻。阴影自然落地，比例真实。适合冰箱、洗衣机、空气炸锅、吸尘器电商图。画面温馨，实用，高级，空间感强，无多余杂物，色彩协调。家电与家居风格统一，操作面板清晰，容量与尺寸可感知，让消费者快速理解功能与使用场景。

<a id="zhoubian-17"></a>
### 电商商品图 15｜家具

家具放在北欧或侘寂空间，木纹清晰，布艺柔软，金属脚纤细。自然光从窗户进入，阴影柔和。构图稳定，透视准确。适合沙发、桌椅、柜子电商主图与详情页。画面舒适，有生活感，材质真实，不变形，不悬浮，不拥挤。家具比例与空间协调，坐垫饱满，抽屉顺滑，整体呈现高品质居家氛围，激发消费者布置灵感与购买意愿。

<a id="zhoubian-18"></a>
### 电商商品图 16｜家居饰品

花瓶、摆件、香薰置于木质台面，背景留白，光影斑驳。陶瓷温润，玻璃通透，金属复古。适合家居饰品电商图。画面安静，治愈，高级，色调统一，细节丰富，氛围自然，无杂乱，无廉价感。饰品与光影互动自然，材质纹理清晰，颜色柔和，整体传递生活美学与品味，让消费者愿意为家居氛围买单。

<a id="zhoubian-19"></a>
### 电商商品图 17｜宠物用品

宠物窝、玩具、食盆置于温馨家庭角落，宠物毛发柔软，眼神明亮。产品材质安全，颜色柔和。自然光，浅景深。适合宠物电商主图。画面有爱，干净，可信，无毛发杂乱，无污渍，突出产品与宠物互动。宠物表情自然，动作舒适，产品尺寸与宠物匹配，整体传递安全与陪伴感，让宠物主人放心购买。

<a id="zhoubian-20"></a>
### 电商商品图 18｜母婴用品

婴儿奶瓶、玩具、推车置于柔和婴儿房，色调奶油，光线柔和。材质安全，细节圆润。适合母婴电商图。画面温暖，安心，纯净，无尖锐，无杂乱，突出呵护感，色彩柔和不刺眼。产品无小零件脱落风险，材质标识清晰，整体传递专业与安心，让新手父母产生信任并快速下单。

<a id="zhoubian-21"></a>
### 电商商品图 19｜运动户外

运动装备置于山野、跑道、健身房，动态光线，汗水与水珠。产品材质耐磨，颜色鲜明。适合运动鞋服、水壶、背包电商图。画面有力量，速度感，阳光，健康，背景虚化，主体突出，无违和。运动轨迹与光影结合，产品功能清晰，整体呈现活力与挑战精神，吸引热爱运动的消费者。

<a id="zhoubian-22"></a>
### 电商商品图 20｜汽车用品

汽车用品置于车内或车库，金属与皮革质感，光线硬朗。适合脚垫、香薰、记录仪、坐垫电商图。画面专业，干净，科技感，细节清晰，阴影自然，不反光过度，无杂乱。产品与车型匹配，安装位置合理，材质耐用，整体传递品质与安全，让车主愿意为爱车升级。

<a id="zhoubian-23"></a>
### 漆器螺钿｜白虎祥云·金丝云纹（Midjourney · 9:16）

> 模型：Midjourney v8.2（`--ar 9:16 --stylize 200 --v 8.2`）
> 用途：东方漆器螺钿工艺画面；黑漆反光底、虹彩贝壳镶嵌白虎、金丝描边祥云、朱红方印，适合工艺品与文创产品视觉。
> 来源：2026-11-16 用户直接提供，正文原样保留，不翻译不改写。

an artisan lacquerware composition showcasing a majestic white tiger amidst stylized clouds. the tiger is crafted from pieces of iridescent shell inlay, giving its white coat a shimmering effect with stripes of metallic green, blue, and violet. the tiger's face features black stripes, green eyes, and white whiskers on a black background. swirling clouds made of the same iridescent material occupy the corners, outlined in gold wire. the background is solid black lacquer with a reflective surface, accented with tiny gold stars. a red square stamp is located in the bottom left corner, and the entire artwork exhibits the precise craftsmanship of traditional east asian nacre inlay technique. --ar 9:16 --stylize 200 --v 8.2


<a id="texiao"></a>
## 五、特效

- [仙侠人物特效 ×35（原 xianxia_fx_prompts.md）](#texiao-1)

<a id="texiao-1"></a>
### 仙侠人物特效 ×35（原 xianxia_fx_prompts.md）

# AI漫剧仙侠人物特效提示词（×35）

> 使用说明：复制对应提示词，即可生成同款大招效果
> 来源：7 张截图，每张 5 条

---

## 截图 1

### 1. 银紫星辰灵力
```
人物周身萦绕银紫星辰灵力，细碎星砂如银河绕体流淌，星轨纹路沿经脉走向闪烁明灭，周身似有夜幕垂垂、星斗罗列，气场浩瀚深邃、包罗万象，自带周天星斗的玄妙道韵，神秘不幽暗。
```

### 2. 淡青音律灵力
```
人物周身萦绕淡青音律灵力，细密音符如实体悬浮环绕，音纹在喉间与指尖随呼吸明灭，空气随灵波微颤发出极低共鸣，气场韵律十足、慑人心魂，自带九韶仙乐的悠扬道韵，悦耳不嘈杂。
```

### 3. 蒙蒙混沌元力
```
人物周身萦绕蒙蒙混沌元力，灰蒙气团如星云裹挟身躯，混沌纹路无序却自蕴规律，气团翻涌似开天辟地初分，气场原始莽荒、生灭不息，自带鸿蒙未判的太古道韵，厚重不浑浊。
```

### 4. 黑白阴阳二气
```
人物周身萦绕黑白阴阳二气，太极图纹在足下缓缓旋转，黑白灵流如双鱼缠绕躯干交汇融合，气场平衡调和、万法归宗，自带两仪相生的天道道韵，浑然不割裂。
```

### 5. 银灰时空灵力
```
人物周身萦绕银灰时空灵力，空间波纹如水晕向外扩散，表盘刻纹在胸前与后腰隐隐浮现，身周光线轻微扭曲折射，气场玄奥深邃、因果交织，自带时间长河的亘古道韵，神秘不紊乱。
```

## 截图 2

### 6. 翠绿草木灵气
```
人物周身缠绕翠绿草木灵气，藤蔓虚影与莹绿光点交织如春意缠绕，生机之力如细流温润游走，灵韵盎然蓬勃，自带万物复苏的馥郁生机，清新生动。
```

### 7. 无形剑意灵气
```
人物周身萦绕无形剑意灵气，透明剑气如细丝贴身游走，剑痕纹路在指尖与眉梢隐现锋芒，空气被无声切割出细微裂痕，气场锐不可当、一往无前，自带万剑归宗的凌厉道韵，锋锐不刺眼。
```

### 8. 青白翼风灵气
```
人物周身萦绕青白翼风灵气，无形风刃贴合体表流转不息，流线型风纹在衣袂间若隐若现，身周气流微旋却无声无息，气场轻盈迅疾、来去无影，自带九天罡风的缥缈道韵，灵动不浮散。
```

### 9. 冰蓝寒魄灵气
```
人物周身萦绕冰蓝寒魄灵气，细碎冰晶如星尘悬浮环绕身躯，霜花纹理随呼吸明灭闪烁，寒气内敛不侵外物，气场寂然冻结、万物凝滞，自带万古玄冰的寂灭道韵，清冽不刺骨。
```

### 10. 仙金曜日灵光
```
人物周身萦绕仙金曜日灵光，温热光粒如流沙垂落包裹全身，日轮纹路在背后缓缓转动，辉光柔和如照亮暗处，气场煌煌如日、普照八方，自带大日金乌的堂皇道韵，辉煌不刺目。
```

## 截图 3

### 11. 青碧色清风灵气
```
人物周身萦绕青碧色清风灵气，风旋柔和缠绕臂膀与腰际，细碎风刃若隐若现如柳叶飘舞，灵韵空灵飘逸，自带穿林过谷的逍遥意境，清爽不凌厉。
```

### 12. 白金锐金灵气
```
人物周身迸发白金锐金灵气，细碎金芒如针尖股环绕周身，金辉明灭间隐现锋锐剑意，灵场凌厉果决，自带百兵之王的肃杀锋芒，璀璨不刺眼。
```

### 13. 湛蓝流水灵气
```
人物周身流淌湛蓝流水灵气，水波柔韧如缎带环绕躯干，点点水珠折射微光如碎钻洒落，灵韵绵柔悠长，自带江河奔涌的生生不息之感，温润不张扬。
```

### 14. 冰蓝寒冰灵气
```
人物周身凝结冰蓝寒冰灵气，细密冰晶如星屑般悬浮环绕身躯，所过之处留下淡淡霜痕轨迹，灵场清冽纯净，自带雪域极地的凛然寒气，冷艳不刺骨。
```

### 15. 银辉星辰灵气
```
人物周身萦绕银辉星辰灵气，细小星点如银河碎屑环绕流转，星光与人物呼吸同步明灭，灵韵浩瀚悠远，自带仰望夜空的深邃与浪漫，梦幻不虚浮。
```

## 截图 4

### 16. 仙力瞬间暴涨炸开
```
人物周身仙力瞬间暴涨炸开，环形灵气光波层层震荡外放，漫天细碎光粒纷飞涌动，衣袂被灵力冲击波掀动翻飞，气场炸裂张力拉满，画面干净高级不杂乱。
```

### 17. 细碎通透紫金雷弧
```
人物周身缠绕细碎通透紫金雷弧，雷电灵力温顺游走躯干，雷光点点闪烁，灵场肃穆威严，自带九天神雷的天威气场，高级不刺眼。
```

### 18. 灵气虚实交错半透朦胧
```
人物周身灵气虚实交错、半透朦胧，淡淡的虚空灵雾环绕流动身躯轮廓微微虚化，气场缥缈玄妙、出尘脱俗，尽显虚空大道的静谧高深。
```

### 19. 翠绿温润草木灵气
```
人物周身萦绕翠绿温润草木灵气，细碎嫩芽光点、花叶灵粒乡爱浮动，灵气温润盎然、绵绵不绝，气场治愈平和、生机无尽
```

### 20. 流转灰白混沌灵雾
```
人物周身流转灰白混沌灵雾，无序细碎鸿蒙星尘漂浮环绕，力苍茫古朴、包罗万象，气场超脱世俗，自带太古至尊的原始仙魔质感。
```

## 截图 5

### 21. 幽青九幽冥气
```
人物周身萦绕幽青九幽冥气，薄冷阴雾层层裹体，幽暗灵点暮忽游走，气场阴冷死寂、肃穆诡异，专属九幽魔道清冷灵效。
```

### 22. 灰白死寂灵雾
```
人物周身笼罩灰白死寂灵雾，所有灵光趋于收敛凝滞，灵力、荒静谧、不生不灭，气场苍凉超脱，自带寂灭大道的至高意境
```

### 23. 灰白轮回灵力
```
人物周身萦绕灰白轮回灵力，六道轮盘虚影在足底缓缓转动，因果链纹如细圈缠绕四肢，光芒晦明交替似日夜轮换，气场循环往复、生死相缘，自带六道轮回的宿命道韵，深邃不压抑。
```

### 24. 赭黄大地灵气
```
人物周身萦绕赭黄大地灵气，厚重灵雾沉稳包裹身躯，岩层惑灵纹淡淡流转，气场稳固如山、镇压四方，大地道韵浑厚磅礴。
```

### 25. 冰蓝水行灵气
```
人物周身环绕冰蓝水行灵气，寒雾凝结成细碎冰晶悬浮身侧，发梢衣角覆上薄霜，气场幽寒如渊、冻结生机，北冥玄水道韵至柔至寒。画面干净高级不杂乱。
```

## 截图 6

### 26. 仙力瞬间暴涨炸开（二）
```
人物周身仙力瞬间暴涨炸开，环形灵气光波层层震荡外放，漫天细碎光粒纷飞涌动，衣袂被灵力冲击波掀动翻飞，气场炸裂张力拉满，画面干净高级不杂乱。
```
> **注：** 与截图 4 第 1 条内容相同。

### 27. 温润鎏金佛光（一）
```
人物周身笼罩温润鎏金佛光，米白柔光为底，细密金尘缓慢漂浮流转，规整梵文符文环绕，金色菩提灵粒轻轻垂落，气场祥和圣洁、万邪不侵，禅意氛围十足。
```

### 28. 温润鎏金佛光（二）
```
人物周身笼罩温润鎏金佛光，米白柔光为底，细密金尘缓慢漂浮流转，规整梵文符文环绕，金色菩提灵粒轻轻垂落，气场祥和圣洁、万邪不侵，禅意氛围十足
```
> **注：** 与本截图第 3 条内容相同。

### 29. 银蓝星河柔光
```
人物周身萦绕银蓝星河柔光，细碎星屑光点沿身躯脉络缓缓游走，薄薄星雾贴合体表流转，气场浩瀚空灵，自带星空大道的苍茫仙气，画面通透高级。
```

### 30. 淡青寒霜灵雾
```
人物周身萦绕淡青寒霜灵雾，细微冰晶纹路附着肌肤流转，冷色微光均匀闪烁，空气萦绕清冷薄雾，气场凛冽绝尘、干净通透，寒系仙韵十足。
```

## 截图 7

### 31. 凝结厚实暖白光罩
```
施人物周身凝结厚实暖白光罩，表层符文淡淡闪烁，体内同时流转暖红纯阳火韵，细碎金芒与火星粒子交织升腾，气场稳固厚重，隔绝外界侵袭，气场圣洁炽热，国风超清质感
```

### 32. 橘红丹霞灵气
```
人物周身萦绕橘红丹霞灵气，药香凝成流霞状薄雾包裹，丹纹在掌心和胸口如炉火明灭，热气氤氲却无灼烧感，气场温和煦、生生不息，自带九转金丹的醇厚道韵，暖融不燥热。
```

### 33. 墨黑暗紫煞气
```
人物周身翻滚墨黑暗紫煞气，雾状灵力层层萦绕，暗红幽火只点跳动，细密暗红灵纹如丝缠缚搏动，气场诡谲压抑，画面高级暗黑仙侠质感。
```

### 34. 规整金色道罡
```
人物周身凝聚规整金色道罡，圈层灵气匀速流转；细小道家个文缠绕四肢躯干，灵气厚重沉稳，光影温润不刺眼，尽显正道肃穆、道法浩然合场。
```

### 35. 炽白辉光灵气
```
人物周身绽放炽白辉光灵气，光芒万丈如旭日初升，身后隐现环形日轮虚影，气场光明浩荡、邪祟避散，大日金乌道韵煌煌正大。
```

---

## OCR 说明

- 全部 35 条提示词均已忠实转录，保留原文用词与标点。
- 截图 4 与截图 6 的第 1 条（"仙力瞬间暴涨炸开"）内容完全相同，已分别收录并标注。
- 截图 6 内部第 3、4 条（"温润鎏金佛光"）内容完全相同，已分别收录并标注。
- 第 19 条中"乡爱浮动"疑似为"相爱浮动"或"向爱浮动"之 OCR 误差，按原图文字保留。
- 第 34 条中"个文"疑似为"符文"之 OCR 误差，按原图文字保留。


<a id="chahua"></a>
## 六、插画

- [二次元动画海报 黑川茜（原 anime_poster_blackchuan_prompt.md）](#chahua-1)
- [浮世绘双联海报（原 illustration_prompt.md）](#chahua-2)
- [艺术字「纵有疾风起」（原 calligraphy_prompt.md）](#chahua-3)
- [城市转极简海报（原 city_poster_prompt.md）](#chahua-4)
- [工笔线描 · 微立体法阵 / 手绘空间阵盘](#chahua-5)
- [撕纸镂空式数字拼贴](#chahua-6)
- [Doodle 手绘生活方式海报（少色克制版）](#chahua-7)
- [Brutalist 粗野主义角色海报（含 voxCAT 品牌）](#chahua-8)
- [单色 editorial 印刷海报（halftone 制版）](#chahua-9)
- [极简等距建筑沙盘海报](#chahua-10)
- [黑底彩色手写艺术字（7 例）](#chahua-11)
- [和纸拼贴动画插画（washi paper collage）](#chahua-12)
- [日本先锋漫画 Y2K 原宿封面（16:9）](#chahua-13)
- [极简纸艺插画上下海报（3:4 · 编辑体文字）](#chahua-14)
- [朦胧几何插画上下海报（鼠尾草绿 · 3:4）](#chahua-15)
- [复古装饰插画海报（雾霾蓝 65% · 3:4）](#chahua-16)
- [几何母题拓印海报（上下 1:1 · 木刻丝网）](#chahua-17)
- [包豪斯抽象几何重构海报（上下 1:1 · Risograph）](#chahua-18)
- [吐槽贴纸插画（上下 3:4 · 钴蓝明黄）](#chahua-19)
- [东方诗意书法构成 × 实验水墨海报（3:4）](#chahua-20)
- [日式手绘漫画风对照海报（少色印刷 · 3:4）](#chahua-21)
- [明日方舟 SideStory「时间啊，向前！」塔露拉极简剧情海报（16:9）](#chahua-22)
- [ABOVE THE GRID｜电力线路检修海报（英文 · 包豪斯 × 半调拼贴）](#chahua-23)
- [《女神异闻录5》总攻击胜利定格·动漫海报版式（中文结构化 · 角色替换模板）](#chahua-24)
- [Rossi｜高级时装杂志封面·先锋编辑设计（NovelAI tag 串）](#chahua-25)
- [Rossi｜万圣节幽灵装·平面图形插画（NovelAI 长文本分段）](#chahua-26)
- [少女策马逐羊群｜天野喜孝风环境插画（Midjourney · sref 双参考）](#chahua-27)
- [MJ349-06 半写实插画 / 家居日常（@b64140483）](#chahua-28)
- [MJ349-07 儿童涂鸦 / 风景想象画（@kansan）](#chahua-29)
- [MJ349-10 水印木刻 / 古今叠合（@c_cc）](#chahua-30)
- [MJ349-12 和柄平涂 / 讽刺漫画（@mycari）](#chahua-31)

<a id="chahua-1"></a>
### 二次元动画海报 黑川茜（原 anime_poster_blackchuan_prompt.md）

# 日系二次元动画电影海报提示词（黑川茜）

> 用途：AI 图像生成，生成 anime key visual 风格的官方动画主视觉海报。
> 标签：二次元、动画主视觉、双重曝光、舞台戏剧氛围。

---

生成日系二次元动画电影海报，anime key visual 官方动画主视觉专属风格，高级双重曝光氛围感构图，低饱和雾感柔化渐变浅底色洁净背景。

- **黑川茜**为画面绝对核心主体角色，超大占比精致正脸 / 氛围感侧脸双可选构图，贴合原作正统日常舞台双向适配精致穿搭，柔顺黑长直发自然发丝灵动飘动，原生通透水润双瞳神态特写完整清晰无遮挡，面部神情清冷共情力拉满，藏隐忍偏执极致认真感，自带内敛破碎氛围感。
- 主体人物剪影内层无缝深度融合剧场聚光灯璀璨舞台幕布、live 演出星光灯海手写剧本稿、剧场幕帘追光光影、聚光灯射线细碎荧白舞台星光、剧本台词纹路沉浸式戏剧氛围感专属意象，全程紧扣表演演绎人性共情戏剧演绎专属核心视觉主题。
- **星野爱、星野露比、星野阿库亚**本作核心人气配角全员正统原作画风标准二次元精致立绘自然分层融入远景背景与剪影空余内层，人物比例和谐自然全员画风全程高度统一无违和割裂感。
- 整体主色调沉稳柔雾冷黑、哑光柔白、柔暖酒红、低饱和豆沙粉专属适配色系，点缀柔光舞台鎏金暖光、清冷冰蓝高光特效，日系动画正统干净赛璐璐平涂上色明暗分区利落通透，全片光影重心全部聚焦舞台追光、发丝柔光与人物神态面部氛围感塑造。
- 全域添加柔润漫感发光轮廓描边、漫天细碎悬浮星光粒子、浅柔朦胧漫感柔光雾面光晕全幅烘托氛围，全程规避真人写实肌理、厚重噪点颗粒、复古胶片粗糙质感。
- 整体画面氛围感极致拉扯共情隐忍倔强、双向奔赴暗藏执念、温柔破碎宿命拉扯感拉满，自带漫改剧场版专属浓强戏剧叙事张力，克制氛围感适配、无过度浮夸夸张中二堆砌设计。
- 全局构图极简高级克制、留白充足、排版规整规整合规、全适配官方正版动画剧场版宣发主海报规格，竖版画幅完整输出。

---

## 调用建议
- 直接使用即可；如需换核心角色，把「黑川茜」及相关配角名替换掉。
- 可追加：`anime key visual, cinematic lighting, double exposure, cel shading, official poster` 强化风格。

<a id="chahua-2"></a>
### 浮世绘双联海报（原 illustration_prompt.md）

# 插画提示词（浮世绘木刻双联海报）

> 用途：AI 图像生成，生成「参考图 → 现代浮世绘木刻」的上下双联海报。
> 风格：新版画 / 浮世绘木刻 / 现代海报构成，安静、现代、克制、高级，可打印质感。

---

## 插画师设定
一名擅长新版画、浮世绘木刻、现代海报构成与主题再创作的插画师。

## 任务
生成一张**竖版 3:4、可打印质感**的上下双联海报，画面**严格平均分为上下 1:1 两部分**。

## 上半部分
呈现参考的图片（原始参考图）。

## 下半部分
根据参考图片转化为**现代浮世绘木版画**：
- 提炼参考图的外轮廓、层次关系、装饰性节奏和关键动作
- 用清晰轮廓、平涂色面、木刻纹理、细密线条与装饰性纹样表达

## 配色
- 背景以宣纸米白、浅靛蓝、朱红、炭黑为主，可加入少量暖黄
- 颜色数量控制在 **4 种以内**

## 装饰元素（允许）
- 轻微木版套色错位
- 纸张吸墨边缘
- 刻刀纹理
- 平面化构图线

## 文字
可加入少量竖排或横排英文主题词，清晰克制；下半部分高度提炼但一眼能识别原始图的主题。

## 整体风格
像独立出版物封面、艺术展览海报或收藏级视觉研究页。构图安静、现代、克制、高级。

## 负面提示（Negative Prompt）
传统旅游纪念品感、廉价和风模板、过度卡通、写实照片复制、复杂背景、色彩杂乱、厚重油画、水彩晕染、3D 渲染、精细机械描边、文字乱码、水印、主体过大。

---

## 调用建议
- 使用时需额外提供「上半部分」的参考图（本提示词本身不含具体参考图）。
- 负向提示词直接整体复制到生成工具的 Negative / 排除项。
- 可追加通用后缀增强版画质感：`woodblock print, flat color, visible carving lines, washi paper texture, printmaking`。

<a id="chahua-3"></a>
### 艺术字「纵有疾风起」（原 calligraphy_prompt.md）

# 创意艺术字体提示词（「纵有疾风起」）

> 用途：AI 图像生成，生成具有强烈视觉冲击力的手写书法艺术字。
> 风格：秀丽笔手写、挥毫泼墨、飞白顿挫、Dutch angle 冲刺感、纯黑背景。

---

## 核心文字
**纵有疾风起**

## 字体与笔法
- 创意艺术字体，秀丽笔手写风格
- 深度融合手写书法笔意，笔触带毛笔书写的粗犷洒脱，如挥毫泼墨的肆意劲道
- 起收笔的飞白、顿挫，尽显促销的火爆张力
- 文字形态打破规整，笔画的粗细变化

## 构图与动势
- 整体文字**横版排列**
- **Dutch angle（荷兰角 / 倾斜构图）**，营造动感冲刺的气势
- 字形呈奔放之势；重心上扬如蓄势待发
- 笔画的伸展、穿插毫无拘束，似全力冲刺的劲道
- 整体架构疏密交织：紧密处如促销热潮的汹涌，留白处似优惠间隙的呼吸感

## 背景与氛围
- 纯净**黑色背景**打底，完美契合热烈氛围
- 艺术字的形态与色彩酣畅传递

---

## 调用建议
- 直接整段复制使用；文字固定为「纵有疾风起」，如需换词替换即可。
- 可追加：`brush calligraphy, ink splash, flying white, bold poster type, dynamic tilt` 强化书法与动感。

<a id="chahua-4"></a>
### 城市转极简海报（原 city_poster_prompt.md）

# 城市风景照片转极简艺术海报提示词

> 用途：AI 图像生成，将真实城市 / 风景照片转换为上下分区的高级艺术海报。
> 风格：minimal editorial、诗意城市插画、当代艺术书、北欧极简 + 日式编排、软粉彩。

---

## 任务
将提供的真实城市 / 风景照片，转换为一张**上下分区**的高级艺术海报。

## 整体风格
minimal editorial poster, poetic city illustration, contemporary art book aesthetic, Scandinavian minimalism, Japanese editorial design, soft gouache illustration, quiet luxury, refined print design.

## 上半部分｜真实摄影
- 严格保留原照片的主体、建筑、天空、灯光、云层、月亮及整体构图
- 仅进行**轻微电影感调色**
- 降低饱和度，保留自然光影与真实摄影质感
- 色调柔和、克制，以蓝灰、暖黄、米白等低饱和色为主
- **避免** HDR、过度锐化和 AI 重绘感

## 下半部分｜极简艺术插画
- 提炼上方照片中最具辨识度的天际线、建筑、云层、灯光、月亮等元素，保持明显对应关系，但**不要机械临摹**
- 建筑简化为几何色块
- 远景压缩为小型剪影
- 云层转化为柔软横向笔触
- 月亮简化为新月
- 灯光以少量暖黄色点缀

## 质感
soft gouache, dry brush texture, watercolor-like opacity, subtle paper grain, hand-painted editorial illustration, soft imperfect edges, matte printed texture.

## 配色
warm ivory, muted navy blue, blue grey, smoky grey, warm ochre, mustard yellow, soft beige, low saturation.

## 整体效果
- 保持大量米白负空间，元素疏朗、平衡、安静、诗意、现代
- 不要明显描边，不要卡通、赛博朋克、3D、矢量图标感，不要复杂装饰和商业广告感
- 最终效果类似独立艺术杂志、城市摄影集、当代艺术书籍封面或博物馆商店艺术海报
- 形成「真实摄影 + 极简手绘插画」的双重视觉表达

## 技术参数
vertical poster, 2:3 ratio, high resolution, premium editorial composition, no cheap AI look.

---

## 调用建议
- 使用时需提供原始城市 / 风景照片作为输入。
- 此提示词与「浮世绘木刻双联海报」思路相似（上真实 / 下再创作），但风格更偏北欧极简粉彩，可按需二选一。
- 可追加：`gallery poster, art book cover, matte print, paper grain` 强化印刷质感。

<a id="chahua-5"></a>
### 工笔线描 · 微立体法阵 / 手绘空间阵盘

> 用途：AI 图像生成，将照片重构为「上真实摄影 + 下工笔线描微立体法阵 / 手绘空间阵盘」的 3:4 竖版高级设计海报。
> 风格：工笔线描 / 微立体 isometric 手绘 / 东方仪式结构 / 大留白。

3:4竖版高级设计海报，每张上传照片单独成稿，不多图拼接。画面上下严格1:1，各占50%。上半部分保留原照片，保持主体身份、结构、姿态、真实质感、自然光影与原有色彩氛围，仅轻微高级调色，呈现艺术杂志与展览图像质感。为适配画幅可自然扩展环境，不得拉伸、扭曲或改变主体。下半部分只提取照片中最具识别性的主体、轮廓、结构、姿态与叙事关系，重新做美术判断，重构为工笔线描感的微立体法阵 / 手绘空间阵盘。不要完整转绘原场景，不保留无关背景；让原图主体成为法阵的核心，根据其形态、方向和叙事重新设计阵盘结构，使人一眼认出原物，又明显感受到艺术化再创造。

法阵应是复杂图形经过严格秩序组织后的集合体，由多层同心结构、放射轴线、环形轨迹、几何切片、多边形、弧线、断环、节点、细密纹样、方向符号、重复图腾和局部悬浮结构共同组成。复杂度主要集中在主体周围，由中心向外逐层疏开；每一层都有明确比例、方向和节奏，不做随机魔法纹样。整体像一件被精心设计的东方仪式结构：近看丰富复杂，远看依然拥有清晰轮廓和视觉中心。

阵盘具有轻微 isometric / illustrative 3D 空间感：部分圆环、台基、纹样和结构可有高低错层、前后关系、浅浮雕和局部悬浮，但仍以手绘插画语言为主。线条采用纤细、精致、带轻微提按、停顿与人工误差的工笔式手绘线描，不要机械描边、CAD感、游戏UI感或真实CG建模感。

构图保持小尺度精致主体 + 超大量有意识留白。阵盘不需要占满下半部分，可根据主体方向与视觉重心偏心、悬置或局部裁切，让大量空白包围复杂主体，形成"密集核心 / 极静外围"的强烈对比。背景必须非常浅，以纯净暖白、象牙白、奶油白或根据原图综合色温智能匹配的近白色为主，不使用明显米黄、灰褐或暗色背景，让主体像精致标本般悬浮在明亮纸面中。

配色从上方照片中提取最明亮、最鲜活、最有生命力的颜色重新调制，而不是平均取色。整体提高明度与色彩纯净度，可自然形成清澈天空蓝、湖水青、嫩绿、暖黄、珊瑚橙、桃粉等明快色相，通过清爽冷暖关系形成治愈感。以大量纯净暖白作为呼吸空间，主色鲜明但不刺眼，局部暖橙、金黄或粉红可作为阳光般的点睛色，使画面具有晴朗、鲜活、温暖、轻快、有生命力的色彩精神。避免灰脏、发旧、低沉莫兰迪化、暗褐滤镜、荧光色和廉价糖果感。

文字仅作极少量编辑性介入，不限制语种，可根据主体、情绪或隐喻自由生成少量字词或短句，安静地置于大片留白或阵盘边缘，与复杂结构形成克制的图文关系。

<a id="chahua-6"></a>
### 撕纸镂空式数字拼贴

> 用途：AI 图像生成，将照片重构为「上真实摄影 + 下中心构图撕纸镂空式数字拼贴」的 3:4 竖版高级设计海报。
> 风格：纸艺触感 / 撕裂裂缝 / 几何色块分层拼贴 / 大留白。

请将我上传的每一张照片分别制作成一张独立的高级设计海报，不多图拼接，每张照片单独输出。整体采用 3:4 竖版构图，上下两个区域高度严格 1:1，各占画面 50%。

上半部分保留原始照片，保持主体身份、结构、姿态、真实质感、自然光影和原有色彩氛围，仅进行轻微高级调色，使其具有艺术杂志与展览图像质感。为适配画幅，可自然扩展环境背景，但不得拉伸、扭曲或改变主体。下半部分只提取照片中最具识别性的主体、轮廓、结构、姿态与叙事关系，重构为中心构图的撕纸镂空式数字拼贴。不要完整复制照片，不要逐物转绘，不要保留大部分背景；主动删去无关细节，只保留最能代表原物的结构、走势和视觉记忆点。

下半部分采用中心构图：在大面积浅色纤维纸背景中央设置一道纵向、不规则、有真实毛边与厚度的撕裂裂缝，裂缝本身就是画面的核心视觉。裂缝内部的内容不是写实场景，而是将主体用概括的几何色块、简化轮廓和分层拼贴重新组织，形成更克制、更抽象、但仍然一眼可识别的重构画面。必要的关键部分可以以局部突破裂缝边缘向外延伸，形成更有张力的穿出感，但仍保持整体克制。哪怕原图构图差、背景乱、主体小，也要主动重新做美术判断，通过删减、重组、裁切、尺度变化和留白把它救成一张成立的作品，真正重新导演画面，而不是照搬原图。

画面必须保留超大量有意识的留白。留白不是空背景，而是与中央裂缝、内部色块主体和少量辅助元素共同构成呼吸感、空间感与停顿感。整体宁可少，不要满，以中心裂缝和少量高价值图形建立高级秩序。材质强调纸艺触感：保留纸纹、纤维、毛边、卷曲、层叠厚度和柔和阴影，使裂缝和纸面具有真实可触摸的质感。整体是高级数字拼贴，而不是手工成品照。避免光滑矢量、廉价3D、照片滤镜和过度写实。配色从上方照片中提取 2‑4 种最有气质、最有生命力的颜色重新调制，整体偏浅色、清透、克制、雅致。

<a id="chahua-7"></a>
### Doodle 手绘生活方式海报（少色克制版）

> 用途：AI 图像生成，将上传照片做成 3:4 上下 1:1 的「上图下 Doodle 手绘」生活方式插画海报。

请将我上传的每张照片分别制作成一张独立的高级设计海报，一图一报，不拼接。整体采用3:4竖版构图，上下两个区域高度严格1:1，各占50%。上半部分保留原始照片，保持主体身份、结构、姿态、真实质感、自然光影与原有色彩氛围，仅做轻微高级调色，呈现艺术杂志与展览图像质感；为适配画幅可自然扩展环境，但不得拉伸、扭曲或改变主体。下半部分只提取最具识别性的主体、轮廓、结构、姿态与叙事关系，重构为Hand-drawn Doodle Lifestyle Illustration / Naïve Illustration / Marker Drawing。

不要保留所有对象，不复制原场景，不完整还原全部人物、服饰、背景和道具，须主动删除大多数无关信息，并通过删减、重组、裁切与尺度变化重新导演画面。造型简化、符号化、松弛有个性，使用轻微抖动、断续、不完全规整的手绘线条，以及马克笔、蜡笔、油画棒般的自然涂色，允许轻微越线、露白和手工误差，不追求写实比例、完整透视和精细描绘。

下半部分必须以超大量有意识留白为核心，实体图形只占较小比例，其余空间主动留空；主体可偏心、贴边、悬置或局部裁切，宁可少画，也绝不填满。配色严格克制，仅使用2–3种主色＋黑/深灰线条＋暖白纸底；若原图颜色复杂，主动舍弃大部分颜色，只保留最关键的一组色彩记忆点，整体少色、轻色、净色、统一色。图形与文字必须整体排版，先建立隐形网格、视觉轴线与阅读路径；文字可贴近主体轮廓、顺势排列、落在负空间中，形成错位、穿插和不对称呼应，避免机械居中、上下堆叠和固定模板。文字不限语种，仅保留少量有意义的字词或短句，使用轻巧自然、略带字宽差异与笔压变化的手写字体，可用一个稍明显短句配合极小辅助文字，但不要菜单式标题、长段文案或满版文字。整体追求稚拙的画、成熟的构图、聪明的图文关系、超大量留白与少色克制的高级感，像高级独立杂志、生活方式editorial illustration或艺术出版物，而不是儿童手帐。

负面提示词：保留全部背景、保留全部角色、复制原场景、多人物全量复刻、色彩过多杂乱、高饱和糖果色、满版构图、主体过大、随机小图标堆积、儿童手帐感、廉价卡通感、复杂透视、精细写实描摹、厚涂、赛璐璐、3D渲染、机械工整线稿、正式商业海报排版、长段文字、信息堆积、模板化设计、AI塑料感。

> 关联：与「手绘涂鸦 Lifestyle 插画海报」（yishu-8）同族，本版约束更严（限定 2–3 主色 + 超大量留白 + 明确负面清单）。

<a id="chahua-8"></a>
### Brutalist 粗野主义角色海报（含 voxCAT 品牌）

> 用途：AI 图像生成，将角色转译为 9:16 竖版 Brutalist 粗野主义 × 编辑人像角色海报（含 voxCAT 品牌元素）。

角色】将其转译为 Brutalist Graphic Design × Editorial Character Poster × Oversized Type × Extreme Crop。 9:16 竖版单人角色海报。

人物采用大比例中近景或近距离裁切，占据画面主要视觉面积，脸部为第一视觉焦点。角色姿态自然克制，可加入托腮、扶脸、侧头、轻微前倾或贴近镜头的动作，但不改变角色身份。

背景采用 黑色 × 暖灰白 × 单一高饱和强调色 的粗野主义平面系统，强调色根据角色代表色自动选择。

加入：
巨型抽象数字 / 字母形状 oversized typography
粗黑几何块
矩形裁切框
极细垂直线与水平线
非对称网格
大面积留白
局部笔刷刮痕与喷溅图形
前后穿插的几何版式层

文字与几何元素允许被极端裁切、偏移、放大，只作为视觉结构存在，不生成可读长文本，也不要覆盖眼睛和主要五官。

人物本体保持较真实、精致的 editorial 人像质感，与背景粗粝的平面设计形成强烈反差。画面可加入轻微纸张颗粒、旧印刷纹理、粗颗粒网点和磨损感，但人物皮肤与五官保持清晰。

品牌元素：左上角加入 stylized "V" + 猫元素图形 logo；右下角加入小尺寸签名 "voxCAT"。除这两个品牌元素外，不加入其他 Logo、水印或无关文字。

整体重点： 大人物裁切 + 巨型抽象字体 + 黑白底 + 单一高饱和色 + 非对称粗野主义版式 + 编辑人像与旧印刷质感反差。 无平台 UI、无对白字幕、无水印、无无关 Logo、无随机长文字。

<a id="chahua-9"></a>
### 单色 editorial 印刷海报（halftone 制版）

> 用途：AI 图像生成，将人物或场景图转化为单色制版印刷质感的 editorial 海报（halftone 网点 + 套印偏移）。

01 画布与配色
使用mono-color，将我上传的人物或场景图片转化为一张具有强烈视觉张力的 editorial印刷海报。平面正视画布，干净的白色或浅灰白纸底。从技能配色库中选择适合主体的单色或克制双色：主墨负责线稿、阴影与主标题，副墨仅强调少量具有意义的部位、物件或标注。双色时主墨占印墨面积约75%-85%，副墨约 15%-25%，纸色不算第三种油墨。

02 构图与空间
围绕主体最有表现力的动作、视线或空间关系组织构图，选择一个主要视觉事件：近景透视、极端裁切、斜向动作，或巨型文字与主体的穿插。放大主体，让局部越出画面边缘，建立明确前后层次。标题与人物或场景必须发生遮挡、穿插、紧贴或透视呼应，同时保持可读性。采用不对称编辑网格，集中一处高密度视觉区域，另一处保留安静纸面；留白约25%-45%，依据构图调整。不要固定套用"左边文字、右边完整人物"的模板。

03 主体与细节
保留上传主体的身份、脸型、发型、服饰、关键道具和核心动作。保留清晰的漫画线稿、轮廓与表情，将明暗转换为主墨实色、halftone 网点和纸色高光。让纸白进入皮肤、头发、衣褶或建筑细节内部。背景根据内容处理：无关装饰可以删减；如果建筑、街道或室内空间与主体形成重要关系，应保留并简化为同一套印墨语言，不要一律抠图。

04 字体与层级
Typography是主要构图元素。根据图像气质选择一种展示字体：有力量、速度或宣言感时，使用超粗超窄无衬线大写字；有叙事、亲密或观察感时，使用粗细反差鲜明的大幅编辑衬线字。标题保持简短，紧凑排列，可堆叠、斜向展开或跨入图像，但不要遮挡眼睛和关键动作。若未提供标题，根据画面拟定一句2-5个词的自然英文短句，不照搬参考文案。搭配少量边角等宽微文，形成"大标题—主体—小注释"的清晰层级。最多选择一种辅助标记方式，如圈线、箭头或短划线；不编造品牌、日期、坐标和机构信息。

05 印刷与质感
呈现真实制版印刷的视觉质感：清楚可见但不过度粗糙的 halftone 网点、局部油墨浓淡、轻微干墨边缘，以及少量约1mm的套印偏移。偏移只出现在适合的色版交界处，不给整个人物加彩色描边。底纸保持干净，复古感主要来自印刷方式。避免数字渐变、光泽渲染、电影光效、整图泛黄、满屏污渍、装饰堆砌和无意义的大色块；忽略参考截图中的播放按钮、翻页箭头和页码控件。重新设计标题、裁切、网格和字图关系，保留视觉规律。

<a id="chahua-10"></a>
### 极简等距建筑沙盘海报

> 用途：AI 图像生成，将上传照片做成 3:4 上下 1:1 的「上照片 + 下极简等距建筑沙盘」插画海报。

请将上传的每张照片分别制成一张独立的高级设计海报。 整体采用 3:4 竖版构图，画面上下分为两个区域，高度严格按 1:1 对半，各占 50%。
上区 · 原始照片
保留照片原始画面，主体结构、真实质感、自然光影与原有色彩氛围均保持不变。 仅做轻微的高级摄影级调色，使其呈现出艺术杂志、独立出版物与展览摄影的气质。 为适配画幅，可自然延伸天空、地面或环境背景，但严禁拉伸、扭曲或改动主体。
下区 · 极简等距插画
从照片中提取最具识别度的主体、轮廓、姿态与叙事关系，重构为精致的极简等距视角插画，如同一件陈列于纸面的微缩立体模型，或一座建筑沙盘。 不做细节的机械复刻，而是以概括的体块、清晰的边缘、简洁的层级与微型场景关系来重新表达主体。 要求保留一眼可辨的身份特征，同时具备安静、克制、诗意的编辑插画气质。
构图逻辑 · 等距微缩 · 纸上模型感
主体如同被切割后安放于一小块纸面或微型基座之上，四周保留大面积留白。 通过体量对比、边缘裁切、轻微投影与少量微小细节，建立尺度感与孤独感。 可加入极少量辅助元素托举主体，但不得构成第二个视觉中心。
配色
完全取自上方原照片，优先保留最具辨识度、最能代表主体气质的颜色。 将复杂色彩归纳、提纯、柔化并统一为有限色盘，保留原图的冷暖关系与色彩性格，同时降低杂色与视觉噪声。 使颜色趋于平静、克制、柔和，带纸上编辑插画感；以同色深浅、邻近色关系与少量色差区分体块，绝不凭空加入与原图无关的固定色系。 以精细墨线、扁平色面、轻微阴影与纸张颗粒来表现结构与层次。
文字
文字作为构图的一部分巧妙介入，从照片的主题、地点、动作、状态或情绪中提炼一个简短英文标题，并搭配极少量编号、短句或微型注释。 采用细瘦、克制、具现代编辑感的字体。 可沿留白边缘、主体基座、水平轴线或等距结构排列，与图形共同构成安静而精致的版式节奏。
最终气质
整体参考极简等距插画、微缩立体模型、纸上景观与高级编辑设计。 呈现安静、诗意、克制、精致、有收藏感的视觉气质。 避免卡通感、高饱和撞色、与原图无关的固定配色、塑料 3D 感、复杂场景堆积、电商感与模板感。

> 关联：与「等距微缩景观海报」（yishu-5）同族，本版更强调建筑沙盘感与画面上下 1:1 分区的表述。

<a id="chahua-11"></a>
### 黑底彩色手写艺术字（7 例）

> 用途：AI 生成黑底彩色手写艺术字/书法海报，7 例同风格变体，仅换文字与颜色
> 关联：与库内「艺术字『纵有疾风起』」（yishu-2）同属书法艺术字类；字色采样值见 `配色库.md` 第 2.2 节。

> 说明：7 条同风格的书法艺术字提示词，每例仅换文字内容与颜色。字色采样值见 `配色库.md` 第 2.2 节。

### 例 1 ｜我还有一生可以浪费（湖蓝）
提示词：“我还有一生可以浪费”手写体，飘逸灵动的笔触，部分笔画收尾处上扬或者拉长，似被风肆意吹拂，彰显出洒脱与自由，黑色背景，湖蓝色文字。

### 例 2 ｜突然好想你（紫）
提示词：字体设计“突然好想你”，潇洒随性的手写风格。笔画灵动流畅，富有变化，粗细相间，体现出书写的自然节奏。整体呈现出自由不羁之感，仿佛是快速书写而成，传递出一种情感的宣泄与洒脱，像极了现代个性签名，黑色背景，紫色文字。

### 例 3 ｜漂洋过海来看你（蓝 · 狂草）
提示词：“漂洋过海来看你”主题，黑底蓝字，极细字体，撒捺笔画拉得很长墨水不匀手写字体狂草，手写质感，线条奔放，富有张力，节奏跳跃，气势磅礴，部分笔画夸张拖长

### 例 4 ｜黄昏咬碎了最后一颗柑橘（橘 · 复古）
提示词：字体设计“黄昏咬碎了最后一颗柑橘”潇洒灵动的手写风格。笔画流畅自然，粗细变化丰富，富有书写的节奏感和韵律感。运笔随性洒脱，部分笔画的连笔、牵丝处理巧妙，增添了飘逸之感，整体营造出浪漫且文艺的氛围，整体排版疏密不一，字迹错落分布，墨色笔触营造出褪色照片般的复古质感，传递出古城黎明时分的静谧诗意与时光流逝的哲思，，黑底橘色文字。

（注：原文末尾"哲思，，"处为连续两个逗号，系原文如此，非录入错误。）

### 例 5 ｜我怀念的是无话不说（黄绿 · 斑驳）
提示词：字体设计“我怀念的是无话不说”，随性自然的手写风格，运用了斑驳、磨损的效果，充满灵动与艺术感。笔画线条流畅且富有变化，粗细不一，部分笔画较为纤细轻盈，似信手拈来，给人一种轻松、洒脱之感，仿佛是作者在自然状态下快速书写而成，传递出一种自由、洒脱且富有诗意的氛围。黑底绿字

### 例 6 ｜可惜不是你（亮紫）
提示词：字体设计“可惜不是你”，潇洒随性的手写风格。笔画灵动流畅，富有变化，粗细相间，体现出书写的自然节奏。整体呈现出自由不羁之感，仿佛是快速书写而成，传递出一种情感的宣泄与洒脱，像极了现代个性签名，黑底紫字

### 例 7 ｜起风时 我们唱歌（深绿 · 斑驳）
提示词：字体设计“起风时 我们唱歌”，随性自然的手写风格，运用了斑驳、磨损的效果，充满灵动与艺术感。笔画线条流畅且富有变化，粗细不一，部分笔画较为纤细轻盈，似信手拈来，给人一种轻松、洒脱之感，仿佛是作者在自然状态下快速书写而成，传递出一种自由、洒脱且富有诗意的氛围。黑底深绿字。

<a id="chahua-12"></a>
### 和纸拼贴动画插画（washi paper collage）

Transform the provided image into a beautiful Japanese washi paper collage anime illustration.

Preserve the original subject, recognizable character features, important clothing details, overall composition, and scene identity while completely transforming the visual rendering style.

Reimagine the entire artwork as a handcrafted illustration assembled from many layers of carefully cut Japanese colored paper. Use traditional washi paper textures with visible natural fibers, subtle grain, irregular hand-cut edges, overlapping paper silhouettes, and delicate shadows between individual paper layers.

Apply a harmonious pastel color palette, simplified anime character design, expressive but minimal facial features, flat colored shapes, soft natural lighting, charming imperfect handmade details, and a peaceful nostalgic storybook atmosphere.

Every object, character, background element, and environmental detail should look physically constructed from layered colored paper rather than digitally painted. Emphasize authentic paper craftsmanship, tactile materials, gentle visual depth, artistic color blocking, and a distinctly Japanese handmade illustration aesthetic.

Maintain beautiful 2D anime proportions, clear silhouettes, recognizable expressions, and balanced composition.

Avoid photorealism, realistic human skin, glossy digital rendering, plastic-looking 3D models, smooth vector graphics, metallic surfaces, excessive gradients, hyperrealistic lighting, neon cyberpunk colors, artificial shine, overly sharp digital outlines, perfect geometric edges, excessive saturation, distorted anatomy, malformed hands, extra fingers, watermarks, unwanted text, and visually cluttered compositions.

The final result should resemble a carefully handcrafted Japanese paper collage animation frame, with every visual element made from textured colored paper.

<a id="chahua-13"></a>
### 日本先锋漫画 Y2K 原宿封面（16:9）

一张极具视觉冲击力的日本先锋漫画风格插画，Japanese neo-pop art，Y2K Harajuku street fashion，复古日漫美学与现代实验性平面设计相结合，充满活力、幽默、疯狂而时髦的青春气息。

## 人物主体
一位年轻的日系动漫少女，银白色略带淡粉色调的凌乱短发，蓬松厚重的刘海，发丝向画面四周自由飞扬，具有极强的线条流动感。戴着一副巨大的亮橙色圆框眼镜，镜片因透视关系产生明显的放大效果，透过镜片可以看到一双清澈明亮的青绿色眼睛。眼睛睁得很大，瞳孔精细，睫毛浓密且富有表现力，眉毛微微上挑，鼻尖小巧，脸颊泛着淡粉色红晕，带有细微雀斑与漫画排线。

少女张大嘴巴，露出粉红色舌头、整齐的白色牙齿和深色口腔，呈现突然惊讶、惊叫或兴奋大笑的夸张表情，充满感染力和戏剧张力。人物脸部被极近距离镜头放大，表情鲜活而自然。

## 服装造型
少女穿着明亮柠檬黄色的宽松连帽上衣，夸张的 oversized 运动服廓形，带有厚重的布料褶皱与黑色手绘排线。前景一只巨大的袖子或手臂直接伸向镜头，袖子采用黑白高对比棋盘格图案，形成强烈的空间遮挡与前后景透视。服装局部带有黄色兜帽、黑白棋盘格布料和街头运动风格元素，整体呈现潮流、俏皮、具有设计感的原宿街头穿搭。

## 镜头与构图
极端超近距离特写，仿佛镜头紧贴少女的面部，180 度鱼眼视觉效果，强烈的桶形畸变，dramatic foreshortening，extreme perspective，wide angle close-up。人物头部向画面右侧倾斜，面部以大幅度斜向构图占据画面中心，左侧前景巨大的黄色袖子与黑白棋盘格布料产生夸张的近大远小效果。

少女的眼镜、眼睛、鼻子和张开的嘴巴成为主要视觉焦点，面部透视被适度夸张，呈现向镜头凸起的立体效果。发丝向上方与右侧延伸，形成富有速度感的弧形线条。人物脸部、肩部与前景布料相互交叠，画面具有明显的层次纵深与贴近镜头的沉浸式冲击感。

## 背景设计
大面积鲜艳的珊瑚橙红色背景，搭配奶油白、黑色与明黄色的大胆几何色块。背景采用不规则的倾斜矩形、锐利的切割边缘与抽象平面图形，形成日本潮流杂志封面般的实验性排版设计。部分区域加入细小的黑色墨点、复古印刷瑕疵、油墨飞溅和细微的纸张颗粒。右下角具有醒目的黑色几何区域与明黄色复古字体图形，整体信息量适中，突出主体脸部的视觉张力。

## 绘画技法
日本复古漫画与当代商业插画混合风格，精细的手绘黑色墨线，厚薄不均的轮廓线，具有速度感和节奏变化的发丝排线。面部采用大量细密短线刻画眼眶、睫毛、眉毛、鼻梁、脸颊、下颌与颈部阴影，传统漫画钢笔线描，精致的 cross-hatching 与 ink hatching。色彩处理采用干净的二维硬边平涂，flat cel shading，minimal gradients，crisp black outlines，bold graphic shapes。

## 配色体系
珊瑚橙红、柠檬黄、奶油白、粉白肌肤、青绿色眼睛、亮橙色眼镜以及深黑色墨线。高纯度色彩形成强烈互补与对比，画面明快、明亮、锐利，几乎没有真实摄影光影，不使用柔和的三维体积渐变。

## 整体视觉效果
极端夸张的五官比例、充满张力的面部表情、强烈透视畸变、鲜明的撞色与高密度漫画排线。结合 Japanese underground comic aesthetics，experimental editorial illustration，bold pop graphics，retro manga ink drawing，Y2K graphic design，整体像一张极具个性的日本先锋潮流杂志封面。

横向 16:9 构图，画面满幅铺开，超高清二维漫画插画，强烈的近景冲击力，无镜头黑边，无写实质感，无 3D 渲染。

<a id="chahua-14"></a>
### 极简纸艺插画上下海报（3:4 · 编辑体文字）

Create a separate high-end editorial poster for each uploaded photo. Do not combine photos.

Strict 3:4 vertical, split horizontally 50/50.

Top: Keep the original photo faithful and photorealistic. Preserve faces, people, poses, clothing and objects. Subtle premium editorial grading.

Bottom: Turn the same scene into a small minimalist handmade paper illustration, centered with lots of warm-white negative space. Simple acrylic-style colors, imperfect brush lines and paper texture. Maximum 4 colors from the original photo. Add minimal elegant editorial typography below the illustration: a short emotional title related to the photo, plus a tiny subtitle. Handwritten/modern art-book style.

Mood: quiet, poetic, refined, innocent, premium art-book aesthetic.

No cartoon, crayon, watercolor, 3D, glossy digital art or busy decoration.

<a id="chahua-15"></a>
### 朦胧几何插画上下海报（鼠尾草绿 · 3:4）

根据上传图片，生成一张 3:4 竖版上下对比海报。

上方保留原图质感，铺满顶部和左右边缘；中间留出明显的奶油白空白带，上下边缘柔和淡出，形成留白过渡。

下方将同一场景转成朦胧几何插画：保留主体、视角和主要构图，把复杂景物提炼成少量圆润的大块形体，根据原图内容自动设计，不添加无关景物。使用鼠尾草绿、灰绿、深森林绿与奶油白，点缀少量暖杏色。以柔和渐变表现体积，加入细腻磨砂颗粒。强化奶油色雾光，让远景、景物底部与画面边缘逐渐融进雾里，轮廓若隐若现，主体保持可辨。大面积简化，仅保留少量精细植物或主体细节。

下方四周自然融入奶油白底色，留白充足，右侧搭配一句与场景相关的灰色竖排中文小字。

整体安静、空灵、柔软，避免硬边、强对比、塑料感和密集细节。

<a id="chahua-16"></a>
### 复古装饰插画海报（雾霾蓝 65% · 3:4）

根据上传照片，生成 3:4 竖版复古装饰插画海报，插画满铺，右下角保留一张约 20% 画面宽度的小原图，摄影质感不变。

先提取照片中最有辨识度的主体，选择性删减杂物和细碎背景，重新安排大小、交叠与边缘裁切，形成有主次、有疏密的构图。

插画统一使用约 65% 雾霾蓝，搭配奶油黄、鼠尾草绿和米白，全部哑光平涂。物体概括成自然、不规则的平面形状，用细而略有起伏的手绘线条，结合顺着形体排列的叶脉、条纹、格纹或斑点；密集纹样与完整色块交替，蓝色背景铺细小波点或成组竖向虚线。

根据照片内容搭配简短英文，用奶油黄复古衬线大写字，疏排标题与错落分行短句融入空隙。

整体像柔和的复古套色印花，保留轻微手工感，避免渐变、立体光影、粗描边、厚重颗粒和无关花草。

<a id="chahua-17"></a>
### 几何母题拓印海报（上下 1:1 · 木刻丝网）

请将我上传的每张照片分别制作成一张独立的高级设计海报，每张单独输出，不拼图。

画面采用 3:4 竖版构图，上下区域严格 1:1，各占 50%。

上半部分完整保留原始照片，保持主体数量、位置、比例、姿态、真实质感、自然光影和原有色彩，仅进行轻微高级摄影调色；不得裁掉主体、重新构图或改变原有内容。

下半部分使用暖白色纹理纸张。分析照片中最具识别度的主体、轮廓、姿态、空间关系和情绪寓意，从中提取一个核心视觉母题，并以圆、方、三角、弧线、轴线或重复比例建立严谨的几何骨架。通过剪影、负形、局部放大、形态合并和符号化转译，将主体重构为兼具民俗图录、古物拓片与现代平面设计感的图形。

配色从原图提取：以一个深色建立结构，搭配 1—2 个主题色和少量强调色。采用木刻拓印、干刷丝网印刷与旧式图录印刷的混合质感，保留断墨、擦痕、露底和轻微套色偏差，但重要轮廓与几何边界必须清晰。

整体保持大面积留白，远看结构明确，近看具有纸张、颗粒与印刷细节。加入一个简短中文标题和一行小号英文注释，文字仅作为辅助信息，不抢夺主体。

整体气质：寓意先行、图形克制、几何严谨、拓印粗粝、配色清爽、留白清晰，传统文化感与现代设计秩序并存。

避免：逐一翻译照片元素、无意义传统纹样、装饰堆砌、随机散点、颜色杂乱、灰脏做旧、写实插画、模板感、大号文字、额外主体、拼贴感、Logo 及水印。

<a id="chahua-18"></a>
### 包豪斯抽象几何重构海报（上下 1:1 · Risograph）

每张上传照片分别生成一张独立海报，不拼接、不混合。3:4 竖版画布，上下严格 1:1，各占 50%，以干净平直水平线分界，无边框、卡片、胶带、撕纸、卷边或拼贴阴影。

上半区完整保留对应原始照片，主体、人物身份五官、发型服饰、动作表情、物体、环境、构图、比例、透视、材质、景深、自然光影与色彩关系均不得改变；仅允许轻微高级调色、曝光优化与背景自然延展，满版覆盖顶部、左右及分界线，清除水印、Logo 和非场景文字，不增加无关元素。

下半区以同一原照为唯一依据，将照片主体、轮廓、姿态、空间走势、环境、色彩、光影和视觉重心彻底拆解并重构为现代抽象几何艺术，保留原照的构图记忆与情绪联系，但不残留任何写实摄影区域，不是滤镜或几何覆盖照片。采用包豪斯、瑞士实验平面设计、复古独立艺术杂志与 Risograph 孔版印刷气质。

核心几何组合整体缩小约 70%，以约 30% 常规尺度形成精致集中的视觉中心，可依原照重心自由偏移；主体内部保持丰富的大中小层级结构，主体外部保留大面积暖白、米白或象牙白纸面留白。

严格禁止矩形、正方形、方块拼贴、棋盘格、矩形网格及由线条围合出的直角框架。仅使用圆形、半圆、圆环、圆弧、扇形、椭圆、三角形、楔形、锥形、弯月形、不规则曲面、开放轮廓、缺口、细直线、虚线、曲线、节点、圆点、轨迹与负空间；所有形体、方向和细节必须源自原照，不添加无关图案。

颜色从原照提取，以同色系明度变化建立层次，避免廉价渐变、霓虹色和杂乱高饱和配色。

下半区加入与照片内容相关、具有真实含义的 1—4 词英文艺术标题，以及少量英文辅助文字、索引或编号；使用 Didot、Bodoni、Didone 式纤细修长、高对比度衬线字体，自由非对称排版，可横向、纵向、错位或局部斜体，不固定模板，不出现乱码、伪英文、水印或商业 Logo。以少量细线、开放圆弧、点阵和结构节点连接主体与留白。

纸面具有细腻温暖纤维、轻微 Risograph 颗粒、丝网印刷套印偏差与自然不规则边缘，文字线条保持清晰。

最终只输出一张高清艺术海报。

<a id="chahua-19"></a>
### 吐槽贴纸插画（上下 3:4 · 钴蓝明黄）

3:4 竖构图，上下拼接合并为一张图输出。上半部分占 50% 为上传的原照片，原样呈现，不做任何改动；下半部分占 50% 为生成的插画效果图；上下两部分中间用干净直线分割，禁止任何融合、渐变、过渡、元素穿插。默认输出 2K，无水印。

先识别上传照片中的主体（人物、动物或物品），提炼其关键视觉特征（颜色、体型、姿态、标志性物品或动作）；插画中的主体必须忠实对应这些特征进行转绘，不得凭空捏造照片里没有的人物或动物。转绘为简笔卡通造型：圆头、五官极简、身体比例夸张，保持与原照片一致的姿态和神态。

风格为幽默吐槽贴纸插画：下半部分整体呈现为一张白色模切边缘的贴纸。

线条：粗黑马克笔硬轮廓线，粗细均匀有力；内部点缀短排线、动态线、汗滴线等涂鸦式装饰线，松散随意。

设色：大面积平涂，颜色涂实，不做渐变和写实阴影。

色彩：高饱和钴蓝为主色，明黄为点缀色，黑色勾线，白色打底；撞色鲜明，拒绝灰暗色调。

构图：顶部一条弧形标题横幅，横幅内根据主体特征提炼一句简短吐槽标题（优先英文，3—6 个词，或极简中文；如慵懒的橘猫可配 "Just Another Lazy Day!"）；中央放转绘后的主体；周围点缀 3—5 个小元素（如云朵、星星、漂浮小物件），小元素与主体的淡定状态形成反差幽默；小元素尺寸不超过主体的三分之一。

禁区：上半原照片不得改动；上下两部分不得融合；除横幅标题外，画面其他位置不得出现文字、水印、签名；不得复刻参考图中的 UFO、雨云、冰块；不得写实精细刻画；不得使用灰暗色调。

<a id="chahua-20"></a>
### 东方诗意书法构成 × 实验水墨海报（3:4）

请以【输入诗词或一句具有东方意境的文字】为创作主题，设计一张具有强烈艺术表现力的「东方诗意书法构成 × 实验水墨艺术海报」。画面融合中国传统书法、现代实验水墨、东方极简主义、当代艺术拼贴与诗意视觉叙事。

不要简单地将古诗词写在一幅中国画上，而是深入理解诗词的情绪、意象、动作与空间关系，将书法文字直接转化为画面的主要视觉结构，使文字与自然景物相互生长、穿插、融合，形成远看具有完整意境、近看充满书法细节的原创艺术作品。

### 一、诗意分析与主体设计
首先理解诗词表达的核心情绪，包括孤寂、旷达、豪放、自由、思念、春意、禅意、苍茫或时间流逝等，从诗意中选择一至两个最具有表现力的具象主体，例如古树、垂柳、竹林、山石、飞檐、孤舟、流水、烟雨、云雾、古代人物、骑马旅人或传统器物。主体必须服务于诗词意境，不机械堆砌古风元素。

根据诗词提取一个明确的视觉动作，例如垂落、翻卷、流动、消散、延伸、生长、穿透、旋转、奔涌或远行，让这个动作决定整体构图。画面应当具有清晰的视觉叙事，即使不阅读文字，也能感受到作品想表达的情绪。

### 二、书法成为主要视觉结构
书法文字是整张海报最重要的艺术元素，而不是附属说明。根据诗词主题，让文字直接构成柳丝、竹影、山体、浪涛、风雨、云层、建筑轮廓或抽象笔墨结构。允许部分具象主体逐渐转化成文字，也允许细密文字聚集形成完整的自然形态。文字与实体之间必须具有自然的结构联系，不能简单地将诗词覆盖在背景表面。远看形成独特的视觉主体，近看可以发现大量具有真实毛笔书写质感的字迹。

### 三、书法字体与书写状态
根据诗词的情绪自由选择中国传统书法字体。表现轻盈、流动、旷达、豪放的主题时，优先采用行书、行草或草书；表现古朴、禅意、竹林等主题时，可以采用小篆或具有古文字特征的书体；表现厚重、坚韧、人格力量时，可以借鉴颜真卿《祭侄文稿》的行书笔意。文字应具有真正的毛笔书写特征，包括自然连笔、牵丝、提按变化、枯笔飞白、墨色渗化、笔锋转折、墨迹断续与偶然性的书写痕迹。允许部分文字倾斜、挤压、错位、穿插、补写或局部涂改。避免机械整齐的字体排布，强调书写的节奏、力量与生命感。

### 四、文字大小与密度关系
书法文字应占据主要视觉结构的较大比例，但不是平均铺满画面。采用大、中、小三种书法尺度共同构图，以细密中小字为主，少量较大文字作为视觉节奏变化。局部形成高密度文字区域，不同字列具有不规则的长度、方向、间距和墨色。部分文字排列紧密，甚至相互叠压；部分文字逐渐稀疏、断裂、消隐。禁止出现突兀的巨型标题或几行整齐排列的商业海报文字。文字整体应具有自然的疏密节奏，像真实书写过程中逐渐形成的艺术结构。

### 五、粗重墨迹与文字融合
根据诗意需要，允许画面出现具有强烈视觉冲击力的粗重毛笔笔触，例如巨大弧形墨带、斜向风雨笔势、垂直墨柱、横向飞白或抽象旋转笔触。粗墨不是单纯的黑色装饰块，而应当与书法深度融合。部分粗墨内部填充密集的草书文字，部分文字随笔触方向弯曲、延伸、旋转和聚集，形成墨中有字、字中有墨的视觉效果。墨迹边缘具有真实毛笔扫过宣纸形成的干湿变化、刷痕、飞白、断裂及少量飞溅。不同笔触之间需要形成明确的空间关系，不能堆砌没有主题含义的抽象墨块。若出现墨环或弧形结构，允许内部保持大片空白，形成强烈的虚实对比。

### 六、具象主体与尺度反差
根据诗词内容自由决定是否加入具象叙事主体。若出现人物、舟船、骏马或器物，应采用克制的小尺度处理。人物与坐骑等组合主体一般控制在画面高度的 6%—12%，优先表现自然动作、轮廓和姿态，不强调面部细节。人物可以是远行者、古代文人、蓑笠骑马少年、抚琴者或临水观景者。人物的动作与画面的书法方向必须形成关联，例如在文字构成的烟雨中策马远行，在草书形成的巨浪下乘舟穿行，或在文字构成的山林前独坐。主体虽小，但轮廓与动作应当明确，不能因为尺寸缩小而失去辨识度。若诗意适合纯抽象表达，可以不加入人物。

### 七、构图与空间关系
采用 3:4 竖版构图，以极简、大胆、不对称的当代艺术构图为基础。主要视觉结构可以集中在上方、左侧、右侧或以斜向贯穿画面，具体根据诗词意境灵活决定。不使用固定模板，不要求主体居中，不要求左右对称。充分利用大面积暖白留白，让密集文字、浓重笔墨与空旷空间形成明显对比。画面中的主要笔势应当具有方向性，引导视线自然流动。文字、墨迹与具象主体之间建立清晰的主次关系，避免所有元素同等突出。部分画面允许主体超出边界，保留自由裁切与空间延伸感。

### 八、光影与材质
整体采用传统宣纸、手工纸或具有轻微天然纤维肌理的暖白艺术纸作为背景。保留真实墨汁渗透纸面的细节，包括浓墨、淡墨、积墨、破墨、枯笔与飞白。水墨层次丰富但不过度脏乱。若出现建筑、古树或自然主体，可以局部融合真实摄影般的细腻材质与水墨表现，使其具有可信的实体感。若出现人物，以简洁的中国水墨人物造型表现，避免过度写实与卡通化。整体画面呈现高级艺术画册、实验书法作品与当代美术馆展览海报的质感。

### 九、色彩控制
采用极度克制的中国水墨色彩体系，以暖白、象牙白、墨黑、炭灰、烟灰为主要颜色。可以根据诗词主题加入极少量灰绿、青灰、淡赭或其他低饱和东方色彩，但必须保持黑白灰为视觉基础。局部使用一至两枚小尺寸朱砂红印章作为点缀，不使用大面积彩色背景。墨色应当具有丰富的深浅层次，避免完全死黑，也避免整体灰蒙、缺乏视觉重点。

### 十、诗意叙事与整体氛围
作品必须能够传达诗词背后的精神，而不是仅仅具备古典装饰性。豪放诗词突出力量、奔涌、突破与自由；清幽诗词突出空灵、静寂、层次与留白；春日诗词突出轻盈、生长、垂落与流动；人生感怀类诗词突出时间感、书写痕迹、孤独或旷达。通过书法方向、笔墨轻重、人物动作、主体尺度与画面留白共同表达情绪。文字与主体的结合应当具有创意和视觉隐喻，让作品看起来像一场由诗词生成的艺术实验。

### 十一、画面规格
独立生成一张 3:4 竖版高清海报，建议分辨率 1536×2048 像素或更高。画面应具有清晰的主要视觉中心、自然不规则的书法排版、丰富细腻的水墨肌理以及高级艺术印刷质感。文字整体参与画面结构，不需要额外设计显眼的海报标题、说明栏或装饰边框。若诗词需要准确呈现，优先预留可后期排入真实书法文字的区域，避免产生大量错误、重复或无法辨认的伪汉字。

### 十二、严格禁止
禁止普通古风插画、传统诗配画模板、居中大标题、工整均匀的书法排列、机械重复文字、无意义的巨大汉字、现代电脑印刷字体、过度规则的几何构图、卡通人物、武侠游戏海报风、厚重的背景山水、过多装饰植物、鲜艳渐变色、金色边框、复杂云纹、过量红色印章、无主题的随机泼墨、黑色墨块填满画面、人物过大、背景过于拥挤、低质量伪书法字形、明显 AI 拼接痕迹。

不要机械复制参考图中的具体主体、位置和笔触，而应当根据每首诗词重新创造独立的空间关系和视觉表达。最终作品必须同时具有东方诗意、现代实验书法、强烈的视觉辨识度以及克制的高级审美。

<a id="chahua-21"></a>
### 日式手绘漫画风对照海报（少色印刷 · 3:4）

把真实照片重新转译成日式手绘漫画风，保留原本的姿态、光影和情绪。

将上传照片制作成上下对照图，整体比例 3:4：上半部展示原照片，下半部展示根据原照片重绘的日式手绘漫画与少色印刷风格海报。上下各占画布高度 50%，同宽，水平分界直接衔接，无间隔、无外边框、不叠压。

### 上半部原照片
保留真实摄影效果，不重绘、不改色、不添加文字。等比例缩放，禁止拉伸；必要时优先裁切外围背景，保留主要主体及关键内容。无法兼顾时用浅灰米白补足边缘，不补画原照片。

### 下半部重绘
适用于人物、动物、物品和风景。原照片决定主体的辨识特征、外形、姿态、结构、布局及物件关系：人物保留脸型、发型外轮廓、神态、动作和服装类别，转化为简洁漫画面形、成束头发与舒展的时装剪影；动物保留物种、体态、毛色分区和姿态，以概括轮廓和色块表现；物品保留外轮廓、关键结构与比例；风景保留地形、建筑、景物分布和空间层次。保留接触与遮挡关系，只画照片中可见的范围，不新增主体、道具或画外结构。如另提供风格图，仅参考画法、配色与排版，不搬用其中内容。

统一采用轻薄墨线、自然简化造型和少色平涂。墨黑 #02030B 线条有提按、顿挫与轻微不齐，内部线条只保留必要的结构转折；色块连续、干净、不透明，阴影合并为少量硬边色面，避免逐根毛发、密排线和写实纹理。保留主体关键的固有色与辨识性色彩。

下半部使用浅灰米白 #ECEDE5 纸底。暖红 #E9444B 作为主要强调色，灰蓝 #5296BD 用于少量局部，红多蓝少；强调色不得破坏主体辨识。背景简化为纸底，保留识别场景、解释动作和空间关系所需的元素；风景照片将主要景观整体转绘，避免删成孤立物件。

### 下半部排版与文字
下半部采用小幅插画、大面积留白的排版。将主体与必要环境作为一个整体等比例缩小，居中放置；整个插画组合控制在下半部宽度约 65%—70%、高度约 60%—65% 以内，按比例适配，不拉伸。四周保留明显的浅灰米白空白，插画不贴边、不铺满，不用背景色块填补留白，也不加插画边框。

顶部留白处用墨黑细小手写字写 "FROM LIFE TO LINES."；插画旁的空白处用更小的墨黑随手字写 "another way to see."。

<a id="chahua-22"></a>
### 明日方舟 SideStory「时间啊，向前！」塔露拉极简剧情海报（16:9）

用途：风格化概念插画
画面类型：横向 16:9 叙事海报
主体：塔露拉，《明日方舟》角色
画面比例：16:9 横屏构图

使用提供的塔露拉立绘作为人物参考，保持塔露拉的官方角色辨识度：高挑纤细的成年德拉克女性，银白色长发，红色眼睛，黑色龙角，修长龙尾，黑色与深灰色战斗服，暗红色服装细节。保持原有发色、瞳色、龙角、龙尾、服装轮廓、年龄感和角色气质。只有左手，独臂。

创作一张《明日方舟》SideStory「时间啊，向前！」主题的极简横向剧情海报。整体采用包豪斯政治宣传海报、革命档案印刷品和工人运动海报的视觉语言：简洁平面构成、有限色彩、强烈几何切割、大面积留白、粗粝丝网印刷、半调网点、纤维纸张、不均匀油墨和轻微复印磨损。

严格九十度垂直俯拍，从塔露拉头顶正上方向下观察，不要仰视，不要从脚部向上拍。塔露拉位于画面中央略偏右的位置，身体沿画面横向形成轻微对角线。画面中可以看到她的银白色头发、黑色龙角、肩膀、双臂、黑色外套和修长龙尾。人物被简化为清晰的平面几何剪影，不表现复杂写实透视。

塔露拉站在早春融化的雪地上，刚刚从雪地中起身并准备继续向前。她一只手轻轻抓住外套边缘，另一只手自然垂落。她不是战斗姿态，不挥剑，不释放源石技艺，不庆祝胜利。她的神情疲惫、清醒、克制而坚定，带有失去同伴后的悲伤，但没有哭泣、愤怒或胜利者的笑容。

横向画面采用从左至右的叙事方向：左侧表现过去与记忆，中央表现塔露拉，右侧表现尚未完成的未来。

左侧只保留少量抽象剧情符号：几块低矮、朴素、被融雪覆盖的墓碑，三到四根简化的白桦树枝，以及极淡的早期整合运动农庄记忆。记忆只用低对比度半调色块表现，不画完整场景，不出现清晰的群像。可以隐约表现木屋、篝火和感染者同伴的模糊轮廓，但必须像旧档案照片一样淡化。阿丽娜只能作为极淡的记忆轮廓出现，不是实体，不是鬼魂，不带光环，不与塔露拉互动。

右侧保持大面积浅灰色未印刷纸面，只加入少量向右延伸的几何阴影、融雪色块和简化的白桦枝条，表现塔露拉继续走向未来。不要画道路、脚印、完整森林、城市、战场、农庄或复杂环境。

使用一条贯穿横向画面的深红色丝带作为主要几何张力。丝带从左侧墓碑和记忆区域进入，经过塔露拉头部与肩部附近，在她的身体后方形成大幅斜向切割，然后从塔露拉的手臂或外套边缘前方穿过，最终向右侧画面边缘延伸。

红丝带必须是平面化的深红色几何形状，而不是写实丝绸。使用锐利折角、宽窄变化、三角切面、突然转向和局部裁切，形成强烈的横向视觉张力。丝带象征感染者群体留下的火种、整合运动的历史记忆，以及塔露拉尚未完成的道路。不要做成蝴蝶结、装饰花带、浪漫飘带或柔软的布料特写。

红丝带与塔露拉的轮廓发生明确的层叠关系：部分丝带位于她的头发、肩膀和尾巴之后，部分细窄丝带位于她的前臂或外套边缘之前。丝带经过人物轮廓时被精准切断，在人物另一侧沿原方向继续出现。使用干净、锋利的纸张负形，不使用发光描边、白色轮廓、柔和光晕或矩形遮罩。

在塔露拉附近加入一个极简的暗红橙色火种图形。火种只是小型平面几何形状，像一枚印刷符号，代表感染者的希望和未熄灭的革命火焰。它不能是巨大火焰、魔法特效、爆炸或源石技艺。

字体必须与背景和几何构图融合，不能像独立贴上去的数字文字。左侧沿画面边缘放置巨大竖排标题「FORWARD」，将文字逆时针旋转九十度，使其向上阅读。使用极粗重的包豪斯几何无衬线字体，矩形笔画、半圆内腔、锐利切角。文字的一部分被红丝带遮挡，一部分被左侧墓碑和灰色几何块切断。首字母使用深红色，其余字母使用石墨黑。文字与背景使用相同的半调、油墨磨损和印刷偏移效果。

在画面右上方或右侧留白区域嵌入三行标题「TIME」「TO」「MOVE」。「TIME」与「TO」使用石墨黑，印刷在浅灰几何色块上；「TO」被一段斜向红丝带局部遮挡；「MOVE」使用黑色，放在与红丝带连接的深红矩形色块中。文字必须与丝带、灰色块面和纸张纹理形成统一的几何结构，不要悬浮在背景上。只保留这三行文字，不加入其他说明文字。

色彩限制为：浅暖灰纸张、象牙白、石墨黑、深灰、低饱和蓝灰、深红、暗红橙色和极少量硫黄色。整体低饱和、冷峻、克制。暖色只用于红丝带和小型火种。不要使用明亮渐变、霓虹色或高饱和幻想色。

最终效果应当是一张简约、平面、具有强烈横向几何张力的《明日方舟》剧情海报：左侧是被记住的过去，中间是背负历史的塔露拉，右侧是仍未完成的未来；红丝带贯穿三者，统一人物、字体与背景。画面不是复杂剧情插画，而是用极少元素表达记忆、罪责、领袖身份、失去同伴和继续前行。

<a id="chahua-23"></a>
### ABOVE THE GRID｜电力线路检修海报（英文 · 包豪斯 × 半调拼贴）

An electrical-line maintenance poster combining Bauhaus geometric typography, overhead infrastructure diagrams, desaturated photographic halftone collage, and deliberate negative-space printing. A tall narrow composition with cold gray paper, deep electric-blue conductor graphics, graphite-black steelwork, and sparse sulfur-yellow accents.

Along the far-left edge, place the enormous word "POWER", rotated ninety degrees counterclockwise to read upward. Construct the letters from heavy rectangular stems, semicircular counters, and sharp geometric cuts. Print the first letter in electric blue and the remaining letters in graphite black. Partially crop the uppermost letter against the top boundary.

In the upper-right quadrant, arrange the exact headline:
"ABOVE"
"THE"
"GRID"

Use exceptionally heavy uppercase geometric display lettering. Print the first two lines in graphite and place the final word in black inside a small sulfur-yellow rectangular field. Keep the lettering clear of the principal conductor paths.

Use a strict ninety-degree overhead camera looking vertically downward onto the worker, cables, and tower structure. Establish a true view from directly above the helmet. Preserve strong top-down foreshortening, with the helmet and shoulders concealing portions of the torso.

Crop a substantial fragment of a high-voltage steel lattice tower into the upper-left area and top edge. Show interconnected steel braces, part of the crossarm, and compact insulator assemblies. The tower continues outside the frame, providing a large structural anchor.

Three parallel conductor paths run from the top edge through the entire composition to the bottom edge. Their image-space direction is vertical. Keep their axes aligned and visually continuous across the page. Combine fine charcoal cable edges with selected flat electric-blue bands, creating a clearly legible vertical rhythm.

Place exactly one adult electrical maintenance worker near the lower-middle portion, overlapping the central conductor path. The worker is suspended just beneath a compact service trolley attached to the conductor, supported by a visible work harness and short tensioned connections.

Show the worker in a compact seated suspension posture, with the torso angled diagonally across the vertical cable axis and both knees bent. From above, reveal the helmet crown, shoulders, forearms, harness, and foreshortened boots. One gloved hand steadies the trolley frame while the other rests near the attached tool pouch.

Render the figure in strongly desaturated charcoal, dusty gray, muted gray-beige, and silver-white. Use a pale protective helmet, dark work clothing, gloves, and clearly separated harness straps. Keep the face hidden by the overhead viewpoint.

Make the worker–conductor overlap the principal negative-space device. Wherever the dark cable lines and blue bands intersect the worker, knock out the corresponding helmet, shoulder, arm, or body contour to the color of the unprinted gray-white paper.

The conductor ink stops precisely at these human contours and resumes on the same axis beyond them. Inside the dark bands, the worker reads as a clean paper-white silhouette cut through the vertical pattern. Outside the overlap zones, preserve the desaturated photographic figure and its halftone detail. Use crisp ink subtraction rather than a soft glow, white outline, or rectangular mask.

Add sparse infrastructure graphics: fine crossarm alignment marks, a few insulator-inspired outlined shapes, pale hatched sectors, and small sulfur-yellow index blocks. Keep any distant ground traces extremely faint and viewed from above. Include only the compact labels "LINE" and "ACCESS".

Finish with fibrous gray paper, fine speckles, uneven blue ink, restrained photocopy abrasion, and slightly degraded photographic edges. Preserve the clean negative-space intersections. No horizon, frontal face, oblique camera view, falling pose, detached harness, extra workers, lightning effects, surrounding frame, or watermark.

<a id="chahua-24"></a>
### 《女神异闻录5》总攻击胜利定格·动漫海报版式（中文结构化 · 角色替换模板）

> 模型：通用文生图 / 图生图模板（中文结构化指令，未绑定具体模型；无负面段）
> 用途：沿用 P5「总攻击胜利定格」的平面版式——左上斜挑大字 + 右侧回眸半身像 + 左下斜扫朱红墨迹 + 浅灰防滑钢板底纹 + 底部斜切纯黑块，只替换主体，不改版式语言。
> 参考图分工：**角色参考图**只负责外貌 / 服装 / 配饰 / 原始配色；**版式参考图**只负责站位、回望动作、裁切、文字排布、背景图形与粗黑边缘 / 硬切阴影的画法。冲突时外貌服装服从角色参考，位置动作明暗服从版式参考。
> 画法：两阶硬边赛璐璐 + 粗细变化的墨线 + 成片实黑阴影；钢板低对比平面化；墨迹断边用粗半调网点，标题与眼睛保持干净。
> ⚠ 用法边界：本次**未提供标题文案**，按模板规则保留左上排版空间、不生成占位字或乱码；若后续给标题，严格按文字 / 大小写 / 标点 / 断行排，不自行翻译或补角色名。
> 来源：2026-11-24 用户提供，正文原样保留，不翻译不改写。

根据上传的参考图，创作一张动漫海报。沿用《女神异闻录5》总攻击胜利定格的平面版式：左上斜挑的大字、右侧回眸半身像、左下斜扫的墨迹、浅灰底纹与底部黑色切块。
这是在既定版式中替换主体。只改变取景、姿势和绘画方式，不重新设计角色，也不根据角色背景增添道具、场景或特效。
【参考图分工】
角色参考图是人物外貌、服装、配饰和原始配色的唯一依据。按图还原脸型、五官比例、发型、标志性轮廓，以及服装的剪裁、层次、开口、纹样和装饰位置。只画参考图中实际存在的特征；看不清的细节从简，不自行补设计。
若提供多张角色参考，以指定的主参考图为准；未指定时，以第一张角色参考图为准。其余图片只辅助核对，不混搭不同造型。
版式参考图只决定人物站位、回望动作、裁切、文字排布、背景图形，以及粗黑边缘与硬切阴影的画法。不复制版式参考图中原人物的外貌、服装、配件或文案。
角色参考与版式参考发生冲突时，外貌和服装服从角色参考，位置、动作和明暗风格服从版式参考。
【构图与取景】
保持左上是字、右侧是人、左下是墨的不对称布局。将参考构图重新适配为竖幅，不拉伸，不将人物移到正中央。
人物位于画面右侧，取景从头部最高点至胸腰之间。身体略朝画面右侧，头向左越过肩部回望。保留自然可见的一侧脸颊、近侧眼睛、肩线与部分服装结构。右肩或上臂可以被画框截断，但回望的眼睛与辨认角色所需的头部轮廓保持清楚。
不要为展示全身服装或道具而拉远镜头，也不为了露出更多细节把人物扭成正面。只画这个角度应当看见的部分。左上预留独立标题区，人物轮廓不遮挡关键字形。
【人物画法：粗黑边缘与成片实黑阴影】
使用高反差、以两阶为主的硬边赛璐璐上色。角色受光面保留参考图中的固有色；背光面合并为纯黑或近黑的大块形状。亮面与黑面直接相接，无渐变、柔光或灰色过渡。缩为缩略图后，头部、脸侧与肩部的明暗仍然清楚。
外轮廓采用粗细变化明显的黑色墨线。背光侧的头发、颈侧和肩部轮廓加重，直接并入相邻的实黑阴影；鼻尖、嘴唇和受光侧下颌保留较细的线。发梢、衣缘和配饰轮廓依原图造型切出清晰边缘，不做等宽描边，也不加全身白色外框。
头发以几块明确的本色亮面和连贯的黑影表现体积，不用密集发丝代替大形。根据角色实际发型安排额角、眉骨或眼窝投影，不为制造阴影新增刘海。近侧眼睛从阴影边缘清楚露出，黑影顺着脸部结构走，不形成遮眼黑条或面具。
衣服的背光侧概括为连贯黑块，受光侧保留足以辨认原服装剪裁的硬边色面。不要用阴影抹掉所有身份特征，也不要为分隔黑块新增装饰、配色或裁片。
【左上标题：两行胜利宣言】
若提供标题，严格按指定文字、大小写、标点与断行排版。不自行翻译、补写角色名或添加副标题。未提供标题时，保留左上排版空间，不生成占位文字或乱码。
将标题组成一块向右上斜挑的黑色大字，直接印在浅灰底板上。默认第一行稍收紧，第二行以更厚的字重形成落点；若第二行较长，用更紧凑的字宽和字距收进标题区，不横向拉伸，不挤到人物脸上。
使用超粗、紧凑的剪贴式展示字形。字面厚重、字腔清楚，允许少数字母轻微旋转或错开基线，保留正常词间空格。两行之间可放一条同方向斜挑的尖头黑色切带，不穿过字母或标点。只在个别笔画外缘加入干墨崩口，主笔画保持实黑完整。狂野感来自倾斜、错位和挤压，不来自重影或大面积破损。
【背景、墨迹与半调网点】
沿用版式参考中的浅灰防滑钢板底纹、从左下斜扫至人物肩后的暗朱红墨迹，以及底部一整块斜切纯黑。钢板纹理低对比、平面化，不画成写实金属反光。墨迹保持为印刷图形，不转换成火焰、法术、血迹或角色专属特效。
墨迹断边使用醒目的粗半调网点；背景切块交界使用中等点阵；细网点只出现在少量次要色面。所有点阵裁在明确的硬边区域内，与大片实色交替。标题、眼睛和人物主要黑影保持干净，不让网点削弱黑白对比。
若版式参考中有偏移的黑色投影，保留它作为背景图形，并用少量浅灰间隔把投影与人物头部轮廓分开，不形成第二个人形。
【最终效果】
远看先读到斜挑标题与右侧人物的回望，再沿朱红墨迹和黑色切块向下移动。即使替换任何角色，构图、硬黑阴影和印刷图形仍像同一套胜利定格；人物辨识度来自其原有外貌和服装，而不是新增的主题符号。
不添加参考图之外的服饰、配件、道具、人物、场景或特效。不加星级、界面按钮、额外文字、帧率数字或水印。不使用渐变、柔光、等宽白描边、全屏均匀网点、写实渲染或三维质感。

<a id="chahua-25"></a>
### Rossi｜高级时装杂志封面·先锋编辑设计（NovelAI tag 串）

> 模型：NovelAI / 通用文生图 tag 串（用户标注为 NAI，无独立 `negative prompt:` 段）
> 用途：明日方舟 Rossi 角色 · 高级时装杂志封面 / 先锋平面设计；朱红＋深勃艮第＋象牙白的大色块、超大衬线字与印刷质感。
> 来源：用户 2026-11-15 直接提供，正文原样保留，不翻译不改写。

masterpiece, best quality, amazing quality, very aesthetic, absurdres, newest, ultra-detailed, intricate details,
1girl, solo, rossi_(arknights), blonde hair, golden eyes, wolf ears, wolf tail, red hooded cloak, white dress, black corset, fingerless gloves,
youthful appearance, petite, cute face, soft cheeks, delicate facial features, large expressive golden eyes, playful confident smile, lively personality,
avant-garde fashion editorial, luxury fashion campaign, high-end magazine cover, contemporary graphic design, art direction, editorial photography, fashion advertising, experimental typography, sophisticated visual hierarchy,
asymmetric layout, bold graphic composition, oversized typography, large serif lettering, elegant typography, modern sans-serif typography, editorial text layout, small captions, issue number, fine print, typographic grid, overlapping text and figure, cropped lettering, generous negative space, print design,
waist-up to mid-thigh portrait, dynamic three-quarter pose, slightly tilted body, looking directly at viewer, one hand gently holding hood, other hand reaching toward foreground, elegant hand gesture, flowing red cape, sculptural fabric folds, graceful silhouette,
slightly alluring, playful charm, fitted black corset, cinched waist, delicate collarbone, elegant neckline, natural youthful proportions,
vivid vermilion background, deep burgundy geometric blocks, ivory white graphic elements, minimal abstract shapes, bold color blocking, restrained antique gold accents,
dramatic studio lighting, hard directional spotlight, strong chiaroscuro, sculpted facial shadows, golden hair rim light, deep burgundy fabric shadows, crisp highlights, cinematic contrast,
refined anime illustration, painterly anime aesthetic, impressionist oil painting influence, delicate visible brushstrokes, layered pigments, sophisticated color transitions, fine broken-color technique, expressive yet controlled brushwork,
luxurious print texture, subtle paper grain, screen printing texture, halftone details, distressed ink, metallic gold foil accents, editorial print finish,
beautifully structured blonde hair, layered flowing locks, individual flyaway strands, golden and pale cream highlights, detailed wolf fur, intricate fabric texture, refined facial rendering, clean lineart, polished commercial illustration

<a id="chahua-26"></a>
### Rossi｜万圣节幽灵装·平面图形插画（NovelAI 长文本分段）

> 模型：NovelAI / 通用文生图（用户标注为 NAI；分段长文本，负面约束写在正文末尾）
> 用途：明日方舟 Rossi 角色 · 万圣节幽灵床单装；低角度仰视、橙紫平面色块背景、半透织物透光。
> 来源：用户 2026-11-15 直接提供；已去除消息层的 `@long-text:...` 与 `<long_text_quote>` 包装，正文原样保留。

masterpiece, best quality, amazing quality, very aesthetic, absurdres, newest, ultra-detailed, sharp focus, intricate details, crisp lineart,

1girl, solo, rossi_(arknights), arknights, official character design, faithful character design, bear ears, original hairstyle, original hair color, original eye color, faithful original appearance,

**Costume:**
halloween ghost costume, oversized white ghost sheet, large white fabric draped over head and entire body, lightweight sheer white fabric, semi-transparent cloth, translucent fabric, delicate gauzy material, soft flowing fabric, layered fabric folds, loose oversized silhouette, fabric naturally suspended away from the body, visible soft body silhouette through the fabric, subtle overlapping fabric layers, strategically layered opaque folds covering the chest, fully covered breasts, no visible nipples, no exposed intimate areas, irregular flowing hemline, hem reaching mid-thigh, bare legs, no additional clothing,

**Pose and Action:**
adorable lively crouching pose, playful low squat, knees bent and body leaning forward, both arms raised and spread outward while holding the two edges of the oversized ghost sheet, spreading the fabric like little ghost wings, wide flowing cloth forming a playful silhouette around her body, one hand slightly raised higher than the other, fingers playfully curled like little ghost claws, energetic open gesture, lively movement, slightly tilted head, playful welcoming posture,

**Expression:**
mischievous cheerful smile, slightly open mouth, one small visible fang, playful "awoo" expression, bright lively eyes, slightly narrowed smiling eyes, rosy cheeks, cute impish expression, looking directly at viewer,

**Camera and Composition:**
low-angle shot, upward perspective from slightly below, three-quarter view, medium-full shot, character dominates the frame, dynamic diagonal composition, expressive silhouette, flowing fabric spreading outward, clear separation between character and background,

**Background and Graphic Design:**
stylized abstract Halloween graphic background, no physical environment, no realistic scenery, large bold overlapping color blocks, irregular geometric shapes, flowing curved shapes, asymmetrical graphic composition, vivid pumpkin orange, muted violet, warm cream white and deep plum purple, contrasting flat color planes, playful decorative silhouettes of tiny bats, crescent moons, stars and miniature pumpkins, scattered small decorative shapes, subtle layered paper-cut aesthetic, generous negative space, visually rich but uncluttered,

**Lighting and Fabric Rendering:**
soft warm peach-orange illumination, delicate peach-colored rim light along the translucent fabric edges, gentle light passing through thin white cloth, subtle fabric transparency, softly visible underlying silhouette, layered folds creating natural opacity variations, intricate fabric creases, delicate overlapping shadows, soft highlights, luminous ivory fabric, gentle warm skin tones,

**Art Style:**
high-end Japanese anime illustration, popular Pixiv illustration aesthetic, refined anime cel shading, delicate clean lineart, sophisticated soft shading, polished digital painting, exquisite character rendering, luminous pastel colors, bright and airy atmosphere, clean color separation, smooth gradients, crisp details, elegant graphic design, charming Halloween illustration,

No text, no watermark, no additional characters, no photorealism, no rough texture, no grain, no noise, no visible nipples, no exposed intimate areas.

<a id="chahua-27"></a>
### 少女策马逐羊群｜天野喜孝风环境插画（Midjourney · sref 双参考）

> 模型：Midjourney v8.2（`--no text, watermark --chaos 5 --ar 9:16 --raw --sref 3976574789 4162390406 --profile 8wymxh1 h96m2o2 --stylize 500 --hd --v 8.2`）
> 用途：少女骑马追赶羊群、发丝随风飘扬；Andreas Rocha 式环境概念艺术叠加天野喜孝式动画风格；双 `--sref` 风格参考。
> 来源：2026-11-16 用户直接提供，正文原样保留，不翻译不改写。

The girl rides a horse chasing a flock of sheep, her hair flowing in the wind. This scene employs environmental art techniques similar to those used by Andreas Rocha, evoking anime-style art. Author: Yoshitaka Amano --no text, watermark --chaos 5 --ar 9:16 --raw --sref 3976574789 4162390406 --profile 8wymxh1 h96m2o2 --stylize 500 --hd --v 8.2

<a id="chahua-28"></a>
### MJ349-06 半写实插画 / 家居日常（@b64140483）

> 模型：Midjourney｜`--ar 3:4 --v 8.2`
> 用途：温馨暖调洗衣房——抱着满溢洗衣篮的人、睡在衣物堆上的虎斑猫、扒腿的小狗，格子地板与圆形编织地毯。
> 手法：全靠「把物件一件件点名」堆出生活感（猫尾垂下、睡裤卷到脚踝、笑脸拖鞋、雏菊白壶、条纹毛巾），无风格码，纯叙述型。
> ⚠ 原文疑误（照录未改）：首句 `a tall, overflowing woven hamper of colorful folded .` 在 folded 后缺名词，应为 `colorful folded laundry`（文章中文译作「彩色衣物」）。补上名词再用，否则模型会自己猜。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
a cozy, warm toned laundry room scene featuring a person carrying a tall, overflowing woven hamper of colorful folded . a tabby cat sleeps peacefully on top of the pile, with its tail dangling down. the person wears floral pajama pants rolled up at the ankles and white smiley face slippers, balancing precariously. a small scruffy brown and white dog stands on its hind legs reaching up toward the person's leg. to the left is a wooden table with a white pitcher of daisies and striped towels. to the right is a white washing machine and wooden shelves holding potted trailing plants and glass jars. the room has a checkered floor and a woven circular rug. --ar 3:4 --v 8.2

【中文对照】
一间温馨暖调的洗衣房场景，一个人抱着一只高耸满溢的编织洗衣篮，里面是叠好的彩色衣物。一只虎斑猫安静地睡在衣物堆顶上，尾巴垂下来。这个人穿着卷到脚踝的碎花睡裤和白色笑脸拖鞋，摇摇欲坠地保持平衡。一只毛发蓬乱的小棕白狗用后腿站立，向上够向这个人的腿。左边是一张木桌，放着一只插满雏菊的白色水壶和条纹毛巾。右边是一台白色洗衣机和木质搁架，摆着垂吊绿植和玻璃罐。房间有格子地板和一块圆形编织地毯。

<a id="chahua-29"></a>
### MJ349-07 儿童涂鸦 / 风景想象画（@kansan）

> 模型：Midjourney｜`--ar 3:4 --profile gilhwsq --hd --v 8.2`
> 用途：中文长句，儿童简笔画涂鸦风的「画里世界」跨页全景——森林、溪流、峡谷、庄园、小桥、山丘一次铺满，黑线 + 蜡笔/马克笔随意上色。
> 手法：反面写「不要写实、不要 3D、不要电影质感」比正面堆形容词更能守住幼稚感；元素按「左—中—远—右」方位铺，避免堆成一团。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
儿童简笔画涂鸦风格的“画里世界”大全景场景，像小朋友画出来的完整童话王国。画面中融合森林、峡谷、小溪、庄园、草地、小路、小桥、小山丘等元素，整体布局丰富有层次但依然简单可爱。左边可以是一片小森林，中间有弯曲小溪穿过草地，远处有夸张可爱的峡谷和山崖，右侧是一座温暖梦幻的小庄园，整个世界像一本儿童绘本的跨页插画。所有元素都保持黑色手绘线条、蜡笔或马克笔随意上色、比例夸张、线条不规则、富有童真和想象力。整体氛围轻松、治愈、有趣、梦幻，像角色可以在其中自由冒险的童话场景世界。不要写实，不要3D，不要复杂电影质感，重点突出儿童手绘感和画里世界的趣味性。 --ar 3:4 --profile gilhwsq --hd --v 8.2

<a id="chahua-30"></a>
### MJ349-10 水印木刻 / 古今叠合（@c_cc）

> 模型：Midjourney｜`--ar 3:4 --sref https://s.mj.run/x1VXSF_qhsA --sw 600 --v 8.2`
> 用途：传统水印木刻版画 × 当代城市——拱形剪影与白色建筑框架分割重叠空间，蓝绿山峦、瀑布、荷叶、亭子、扇冠高松、纸船与折纸鹤，右侧一个戴 VR 头显的紫衣男孩伸手触碰画面。
> 手法：正文开头两条 `s.mj.run` 图片链接作参考图；`--sref` 再接一条链接、`--sw 600` 强压风格。图生图叠三层参考，是本条的关键。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
https://s.mj.run/lj8JUiQQqJ4 https://s.mj.run/RuQPwQ61D7E Surreal Chinese landscape, traditional water-based woodblock print style, vertical composition with an arched silhouette, thick white architectural frames dividing overlapping spaces. A dreamlike fusion of classical shanshui scenery and modern urban elements: layered blue-green mountains, flowing blue water lines, waterfalls, lotus leaves, pavilion, tall pine trees with fan-shaped canopies, blue-green Chinese cloud motifs, a pale gold paper boat below, and an origami crane suspended above. Add contemporary architecture and a modern bridge integrated into the mountainscape, blending ancient and modern scenery within the same framed space. On the right side stands a small boy wearing a purple hoodie and blue pants, with a VR headset on, reaching one hand forward as if trying to touch the scene. Muted greens, blue-gray, warm beige, dusty purple and pale gold, large flat color fields, subtle woodgrain and paper textures, flattened perspective, layered spatial collage, tranquil, poetic, slightly surreal --ar 3:4 --sref https://s.mj.run/x1VXSF_qhsA --sw 600 --v 8.2

【中文对照】
超现实中国山水，传统水印木刻版画风格，竖构图，拱形剪影，厚重的白色建筑框架分割出重叠的空间。古典山水与现代都市元素的梦幻融合：层叠的蓝绿色山峦，流动的蓝色水线，瀑布，荷叶，亭子，扇冠高松，蓝绿色中式云纹，下方一只淡金纸船，上方悬着一只折纸鹤。将当代建筑与一座现代桥梁融入山水之间，在同一框架内混合古今景致。右侧站着一个穿紫色连帽衫、蓝裤子的小男孩，戴着 VR 头显，一只手向前伸出，仿佛想触摸这个场景。低饱和的绿色、蓝灰、暖米、灰紫与淡金，大块平涂色域，微妙的木纹与纸纹，平面化透视，层叠的空间拼贴，宁静、诗意、略带超现实。

<a id="chahua-31"></a>
### MJ349-12 和柄平涂 / 讽刺漫画（@mycari）

> 模型：Midjourney｜`--ar 9:16 --hd --v 8.2`
> 用途：宽幅侧视、人物极小——水手服女生踩着底排中年男人们的头顶行走，背景是猕猴桃横切面构成的小纹和柄；墨线 + 有限配色（薄荷绿 / 骨白 / 洋红 / 深红 / 青绿）。
> 手法：讽刺漫画靠「场景逻辑」而非特效——把荒诞关系写清楚（踩在谁头上、占画面五分之一），比堆形容词有效。
> ⚠ 原文编者按（非提示词文本，已从正文移出）：该作品仅为讽刺式创作表达，原文作者明确反对未成年人吸烟。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
Hand painted anime illustration, fine ink linework, delicate hatching, painterly detail, subtle color variation, light grain texture. Wide side view shot, figures small in frame with expansive background. A Japanese high school girl in dark navy sailor uniform, pleated skirt, loafers, walks right to left mid stride, both arms spread wide for balance. Lit cigarette dangles from her lips, thin cream smoke trailing behind. Pink over ear headphones on her head. She steps along the tops of a single row of shiny bald middle aged Japanese men's heads lining the bottom fifth of the frame, each man in profile facing right, in dark business suits. Each man is distinct: fat with double chin, thin with sunken cheeks, big nose, thick eyebrows, deep wrinkles. Background is a traditional Japanese komon wagara pattern of repeating kiwi fruit cross sections with radiating lines and black seeds, same ink linework. Palette: pale mint green, bone cream, magenta, crimson, teal, orange accents. --ar 9:16 --hd --v 8.2

【中文对照】
手绘动漫插画，精细墨线，细腻排线，绘画性细节，微妙的色彩变化，轻微的颗粒质感。宽幅侧视镜头，人物在画面中很小，背景开阔。一位穿深海军蓝水手服、百褶裙、乐福鞋的日本高中女生，正从右向左大步走过，双臂张开保持平衡。唇边叼着一支点燃的香烟，细细的奶油色烟雾在身后拖曳。头上戴着粉色头戴耳机。她踩着一整排油亮秃顶的中年日本男人的头顶行走，他们排列在画面底部五分之一处，每个男人侧脸朝右，穿着深色西装。每个男人都不同：胖的双下巴，瘦的凹陷脸颊，大鼻子，浓眉，深皱纹。背景是传统日本小纹和柄图案，由重复的猕猴桃横切面构成，带放射线与黑色籽，同样的墨线风格。配色：淡薄荷绿、骨白、洋红、深红、青绿、橙色点缀。


<a id="zhuanyi"></a>
## 七、转译

- [美食转插画（照片 → 插画）（原 food_to_illustration_prompt.md）](#zhuanyi-1)
- [等距微缩景观海报（照片 → 3:4 竖版）](#zhuanyi-2)
- [方块化几何解构海报（照片 → 竖版）](#zhuanyi-3)
- [日系治愈系黑白生活插画海报（照片 → 3:4 竖版）](#zhuanyi-4)
- [手绘涂鸦 Lifestyle 插画海报（照片 → 3:4 竖版）](#zhuanyi-5)
- [和纸胶带拼贴海报（照片 → 3:4 竖版）](#zhuanyi-6)
- [超现实极简版画海报（照片 → 3:4 竖版）](#zhuanyi-7)
- [收藏邮票版式再创作（照片 → 3:4 竖版）](#zhuanyi-8)
- [通用转图模板（3:4 上下双联 · 禁文字）](#zhuanyi-9)
- [丑萌卡通再创作](#zhuanyi-10)
- [旅行摄影转地理视觉作品（地图图层叠加）](#zhuanyi-11)
- [摄影与手绘结合（上照片下纸面小故事）](#zhuanyi-12)
- [摄影二创「第二世界」海报（立体摄影物体）](#zhuanyi-13)
- [四层横幅风格转译海报（照片·贴纸·票根·珐琅四层）](#zhuanyi-14)
- [贝壳质感像素材料拼贴海报](#zhuanyi-15)
- [厚涂奶油风再创作（下半区）](#zhuanyi-16)
- [日系治愈绘本拼贴海报（旅行纪念）](#zhuanyi-17)
- [摄影图形转译海报（动物轮廓 · 上下 3:4）](#zhuanyi-18)
- [画风转译母版｜二维图 → 日式 3D CG 重打光（保版式·保角色·只改光照与材质）](#zhuanyi-19)
- [杂志撕纸拼贴海报｜拼贴版式规则（Midjourney · 图生图 · 3:4 竖版）](#zhuanyi-20)

<a id="zhuanyi-1"></a>
### 美食转插画（照片 → 插画）（原 food_to_illustration_prompt.md）

> 用途：AI 图像生成，将美食 / 餐桌照片转化为「上真实 + 下插画」的上下双区海报。
> 风格：蜡笔 / 粉彩 / 丝网印刷 / 旧书插图质感，温暖、安静、朴素、有收藏感。

---

### 【构图】
画面上下分区，各占 50%。上半部分完整保留原照片与真实摄影质感，根据横向区域自然裁切；下半部分使用温暖的象牙白手工纸背景，将照片中的餐桌场景重新绘制为居中的横向插画。插画主体约占下半部分宽度的 60%，四周保留大量留白。

### 【造型】
删除桌面纹理、杂乱背景、真实光影和次要细节，只保留最有辨识度的食物轮廓、器皿形状和玩偶神态。使用简洁、略显笨拙的几何色块与纤细手绘线条表现主体，轮廓允许轻微歪斜、断续和错位，不追求准确透视与精细结构。

### 【色彩】
从原照片提取 4—6 种代表色，转换为柔和、低饱和的奶油白、灰蓝、砖红、焦糖棕、橄榄绿和淡黄色。使用扁平平涂，不做复杂渐变、立体塑形或强烈阴影。

### 【质感】
融合蜡笔、粉彩、丝网印刷与旧书插图质感。保留纸张透白、细密颗粒、颜色不均、边缘磨损和轻微套色偏移，使画面像印在旧纸上的独立杂志插画，温暖、安静、朴素且有收藏感。

### 【文字】
插画下方可加入两行简短、轻松的英文文案，使用小号复古衬线字体并左对齐；无法准确生成时保留留白，不生成乱码。

### 【约束 / 负面】
- 不要改变或遗漏主要物品
- 删除手机界面、视频通话窗口、字幕和截图元素
- 避免：写实绘画、精致水彩、动漫、矢量、油画、厚涂、3D、Logo、水印和黑边

<a id="zhuanyi-2"></a>
### 等距微缩景观海报（照片 → 3:4 竖版）

> 用途：AI 图像生成，将照片重构为「上真实摄影 + 下等距微缩模型插画」的 3:4 竖版高级设计海报。
> 风格：等距视角 / 微缩景观 / 纸面模型感 / 极简编辑插画。

请将我上传的每一张照片分别制作成一张独立的高级设计海报，不多图拼接，每张照片单独输出。整体采用3:4竖版构图，上下两个区域高度严格1:1，各占画面50%。
上半部分保留原始照片，保持主体结构、真实质感、自然光影和原有色彩氛围，仅进行轻微高级摄影调色，使其具有艺术杂志、独立出版物和展览摄影质感。为适配画幅，可自然扩展天空、地面或环境背景，但不得拉伸、扭曲或改变主体。
下半部分提取照片中最具识别性的**主体、轮廓、姿态与叙事关系**，重构为精致的极简等距视角插画，如一件陈列在纸面上的微缩立体模型或建筑沙盘。不要机械复刻照片细节，而是以概括体块、清晰边缘、简洁层级和微型场景关系重新表达主体，使其保留一眼可辨的身份特征，同时具有安静、克制、诗意的编辑插画气质。
整体采用**等距视角、微缩景观、纸面模型感**的构图逻辑：主体像被切割并安放在一小块纸面或微型基座上，周围保留大面积留白，通过体量对比、边缘裁切、轻微投影和少量微小细节建立尺度感与孤独感。可加入极少量辅助元素承托主体，但不得形成第二视觉中心。
配色完全从上方原始照片中提取，优先保留最具辨识度、最有气质和最能代表主体的颜色，再将复杂色彩**归纳、提纯、柔化并统一为有限色盘**。保留原图的冷暖关系与色彩性格，但降低杂色和视觉噪声，使颜色更平静、克制、柔和、有纸上编辑插画感；通过同色深浅、邻近色关系和少量色差区分体块，不凭空加入与原图无关的固定色系。使用精细墨线、扁平色面、轻微阴影和纸张颗粒表现结构与层次。
文字作为构图的一部分巧妙介入，从照片的主题、地点、动作、状态或情绪中提炼一个简短英文标题，并搭配极少量编号、短句或微型注释。文字保持细瘦、克制、现代编辑感，可沿留白边缘、主体基座、水平轴线或等距结构排列，与图形共同形成安静而精致的版式节奏。
整体参考**极简等距插画、微缩立体模型、纸上景观和高级编辑设计**，呈现安静、诗意、克制、精致、具有收藏感的视觉气质。避免卡通感、高饱和撞色、与原图无关的固定配色、塑料3D感、复杂场景堆积、电商感和模板感。

<a id="zhuanyi-3"></a>
### 方块化几何解构海报（照片 → 竖版）

> 用途：AI 图像生成，将照片重构为「上真实摄影 + 下方块化几何解构插画」的竖版高级设计海报。
> 风格：扁平色块 / 拼贴构成 / 现代主义几何 / 纸本颗粒。

竖版高级设计海报，每张上传照片单独成稿，不多图拼接。画面上下严格1:1，各占50%。上半部分保留原照片，保持主体身份、结构、姿态、真实质感、自然光影与原有色彩氛围，仅轻微高级调色，呈现艺术杂志与展览图像质感。为适配画幅可自然扩展环境，不得拉伸、扭曲或改变主体。下半部分提取最具识别性的主体、轮廓、结构、姿态与叙事关系，重构为方块化、模块化几何解构插画。不完整复制，也不写实描摹，删去无关细节，只保留最能代表身份与气质的视觉记忆点，以几何概括、形状叠压与拼贴重组重建形象，使人一眼对应上方照片。造型强调方块感、模块感、几何切分与完整大块面。拆分不要过碎，不要切成大量零散小块，而以更少、更大、更完整的矩形、方形、圆角方块、椭圆、三角形和不规则块面组织主体。人物可为方形面部、清晰下颌线与块面五官；建筑转为方整体量、立面分区、窗洞节奏与结构转折；动物、植物、器物和景观同样提炼为方块秩序的几何形体。允许适度夸张，但须成熟克制简洁，避免琐碎、幼稚和拼得太散。采用扁平色块+拼贴构成+现代主义几何语言。色块如纸片拼接，形成鲜明而有秩序的剪贴感；复杂背景删除，只留少量必要形状，不形成第二中心。构图保持小尺度主体/大面积留白，按主体方向、比例、重心与结构走势自由安排，可偏心、贴边或局部裁切，主次清晰、疏密有致，重视正负形、块面轻重与留白呼吸。材质为温和纸张颗粒与轻微版画印刷感，色块上保留细腻纸感、柔和噪点与轻微印刷质感，接近纸本拼贴或艺术印刷。避免光滑矢量、3D渲染、照片滤镜和过度精修。配色从上方照片提取2–4种最有辨识度、最能体现气质的颜色，整理为更高级系统，可提亮提纯去灰，转为奶油白、杏色、蜜桃粉、珊瑚橙、雾蓝、灰绿、鼠尾草绿、暖棕、柔紫等轻盈现代耐看色块。主色鲜明不刺眼，辅色温柔有层次，气质干净、温暖、时髦、亲和，避免土黄、脏灰、暗褐、荧光色、廉价糖果感和杂乱配色。文字少量介入，不限语种，可依主体身份、地点、情绪或象征提炼短标题、小注、编号或说明。文字应小、轻、克制，落在留白或边角，与图形形成精致图文关系，不做商业标题堆砌。整体由大块面几何解构、克制拼贴、柔和高阶配色、纸本颗粒、大面积留白与编辑排版构成统一语言。无论人物、建筑、动物、植物、器物或景观，都保持清晰身份与模块化几何秩序。避免写实描摹、过碎切割、幼稚拼贴、复杂透视、过密细节、卡通感、3D感、模板海报与廉价文创感。

<a id="zhuanyi-4"></a>
### 日系治愈系黑白生活插画海报（照片 → 3:4 竖版）

> 用途：AI 图像生成，将照片重构为「上真实摄影 + 下日系治愈系黑白手绘线稿插画」的 3:4 竖版高级设计海报。
> 风格：手绘线稿 / 针管笔 / 黑白单色 / 手账漫画感 / 治愈日常。

提示词:
3:4竖版高级设计海报，每张上传照片单独成稿，一图一报，不多图拼接。**画面上下严格1:1，各占50%。**上半部分保留原始照片，保持主体身份、五官、结构、姿态、比例、真实质感、自然光影与原有环境关系，仅做轻微高级调色，呈现独立摄影杂志与生活方式刊物质感。为适配画幅可自然延展环境，但不得拉伸、扭曲或改变主体。

下半部分提取上方照片最具识别度的主体轮廓、发型、姿态、服饰与场景关系，重构为**日系治愈系黑白生活插画**。整体为**手绘感线稿风**，板绘模拟针管笔/签字笔手绘效果，以黑白单色为主，平涂留白，不做厚涂，不做复杂上色。线条自然流畅，带轻微抖动和手绘不规则感，外轮廓略粗，内部细节线较细，头发、衣褶、家具和小道具可用少量排线表现，局部可加入黑色块面增强节奏和对比。构图保持简洁清爽，人物可居中或中景呈现，背景大幅简化，只保留必要场景元素，如长椅、帐篷、路牌、椅子、窗边、地面或简单环境线索，不做复杂透视，不形成第二视觉中心。整体保留明显留白，强调安静、松弛、温柔、可爱、生活化的氛围，像旅行随笔、手账漫画、日常绘本与独立插画师作品。可少量加入小字标题、日期、编号或短句，排版轻巧克制，放在边角或留白处，增强编辑感。整体气质：**清新、治愈、安静、日常、可爱、极简、生活感、手账漫画感**。适合人物、旅行、露营、街头、休闲日常等照片。

**负面提示词：**
厚涂，重彩，复杂上色，赛璐璐高光，3D渲染，强二次元商业风，国风，水墨风，油画质感，写实重绘，复杂透视，满版背景，元素堆砌，颜色过多，高饱和，霓虹色，赛博朋克，光滑矢量线条，机械工整线稿，人物失真，五官复杂写实，过度精修，塑料感，厚重纹理，夸张表情，低幼卡通感，杂乱场景。

<a id="zhuanyi-5"></a>
### 手绘涂鸦 Lifestyle 插画海报（照片 → 3:4 竖版）

> 用途：AI 图像生成，将照片重构为「上真实摄影 + 下 Hand-drawn Doodle / Naïve Illustration」的 3:4 竖版高级设计海报。
> 风格：手绘涂鸦 / 马克笔蜡笔涂色 / 超大量留白 / 图文整体排版。

请将我上传的每一张照片分别制作成一张独立的高级设计海报，不多图拼接，每张照片单独输出。整体采用 3:4 竖版构图，上下两个区域高度严格 1:1，各占画面 50%。上半部分保留原始照片，保持主体身份、结构、姿态、真实质感、自然光影和原有色彩氛围，仅进行轻微高级调色，使其具有艺术杂志与展览图像质感。为适配画幅，可自然扩展环境背景，但不得拉伸、扭曲或改变主体。下半部分重新做美术判断，只提取照片中最具识别性的主体、轮廓、结构、姿态与叙事关系，重构为 Hand-drawn Doodle Lifestyle Illustration / Naïve Illustration / Marker Drawing。不要保留所有对象，不要复制原场景；主动删除绝大多数背景和无关信息，通过删减、重组、裁切、尺度变化重新导演画面，使原图即使构图普通，也能转化成一张成立的作品。造型简化、符号化、松弛而有个性，使用轻微抖动、断续、不完全规整的手绘线条，以及马克笔、蜡笔、油画棒般的自然涂色。允许轻微越线、露白和手工误差，不追求写实比例、完整透视和精细描绘。下半部分必须以超大量有意识的留白为核心，实体图形只占较小比例，其余空间主动留空。主体可偏心、贴边、悬置或局部裁切，根据姿态方向和视觉重心决定位置。留白与主体共同形成正负形、距离、停顿和呼吸感，宁可少画，也绝不填满画面。图形与文字必须作为一个整体重新排版，而不是"上面一句话、下面一个人物"。 先建立隐形网格、视觉轴线和阅读路径，再决定文字位置；文字可贴近主体轮廓、顺着动作方向、与头部或肩线对齐、落在大块负空间中，或与图形形成错位、穿插和不对称呼应。避免机械居中、上下堆叠和固定模板，让图形负责情绪，文字负责节奏，两者共同完成构图。文字不限制语种，只保留极少量真正有意义的字词或短句。使用轻巧、自然、略带字宽差异与笔压变化的手写字体，保留一点随手书写感，但字距、行距和整体落点必须经过编辑设计控制。

<a id="zhuanyi-6"></a>
### 和纸胶带拼贴海报（照片 → 3:4 竖版）

> 用途：AI 图像生成，将照片重构为「上真实摄影 + 下和纸胶带拼贴（masking tape art）」的 3:4 竖版海报。
> 风格：和纸胶带拼贴 / masking tape art / 手工纸感 / 编辑插画。

请将我上传的每一张照片分别制作成一张独立的 3:4 竖版纸胶带拼贴作品。每张照片单独处理，不得多图合并。画面上半部分保留并呈现原始照片；下半部分则根据上半部分照片内容，提取原图中最具识别性的主体、轮廓、姿态、结构与氛围，但不要直接完整保留原照片，而是将主体重新拆解、重组，并用约 10–18 块中等尺寸的纸胶带重新构建。复杂场景只保留 1–3 个关键识别特征，并可额外加入 1–2 个来自原始环境的简化元素辅助表达，允许细节不完整复制。主体必须通过平面、正面、结构化的纸胶带拼贴来完成，利用不同明暗色块、胶带叠压顺序、负形以及细窄胶带来表现体积、边缘与细节，不得使用铅笔、墨线或绘画笔触。胶带需呈现真实纸纤维、轻微磨损边缘、半透明叠色、细小重叠阴影、少量自然撕裂边缘和轻微折痕，保留明显手工感，但不要做成立体纸雕。背景为干净的暖白色笔记本纸张，带有细腻、自然、不重复的纸纤维和轻微纸浆纹理，不要泛黄、污渍或过重复古效果。整体保留约 65%–80% 的大面积留白，主体通常占画面宽度的 40%–55%，位置可居中或偏下，保持安静、克制的编辑式构图。配色从原图中提取约 4–6 种低饱和颜色，以纯色纸胶带为主，可少量加入条纹、格纹、网格或圆点等简单纸胶带图案，并至多加入一点克制的暖色点缀；整体色彩必须柔和、统一、具有设计感，避免过多碎色和密集马赛克感。如需文字，只可加入 1–3 个英文单词的短标题，使用略微褪色的打字机字体，小尺度放置在主体附近但不得遮挡主体；不要添加无意义的小字、票据、邮票、标签、贴纸、印章等装饰。最终效果应像真实手工和纸胶带拼贴 / masking tape art：简洁、松弛、触感真实、结构清晰、留白充足，同时兼具笔记本素材感与现代编辑插画气质。避免普通矢量插画、照片滤镜、写实绘画、3D 纸雕、密集手帐、胶带过多、强烈折痕、数字渐变、光滑塑料质感、复古票据元素、伪文字、Logo 和水印。

<a id="zhuanyi-7"></a>
### 超现实极简版画海报（照片 → 3:4 竖版）

> 用途：AI 图像生成，将照片重构为「上真实摄影 + 下超现实极简版画」的 3:4 竖版高级设计海报。
> 风格：Risograph / 丝网印刷 / 粗颗粒网点 / 实验艺术书微排版。

请将我上传的每一张照片分别制作成一张独立的高级设计海报，不多图拼接，每张照片单独输出。整体采用3:4竖版构图，上下两个区域高度严格1:1，各占画面50%。

上半部分保留原始照片保持主体结构真实质感、自然光影和原有色彩氛围，仅进行轻微高级摄影调色，使其具有艺术杂志、独立出版物和展览摄影质感。为适配画幅，可自然扩展天空、地面或环境背景，但不得拉伸、扭曲或改变主体。

下半部分提取照片中最具识别性的主体、轮廓、姿态与叙事关系，重构为超现实极简版画视觉。将主体压缩成一个清晰而克制的视觉锚点，通常以较小尺度置于大片留白中，仅保留最关键的轮廓与姿态；不要复刻复杂细节，而是让原图中的动作、方向、光影或空间关系转化为围绕主体展开的动态场域。

动态场根据主体自身特征自然选择一种主要运动逻辑：可由上而下坠落、沿纵向上升、顺某一方向流动、由核心向外扩散，或形成不规则波纹与回响。使用大量细线、断裂轨迹、粗粝网点和颗粒密度变化表现运动，核心附近更密、更强，向边缘逐渐稀疏、破碎并消失于留白。避免同时堆叠多种特效，让一个主体、一种运动、一个巨大空间关系成为画面的核心。

配色从上方照片中提炼最有辨识度、最有精气神的一个主色，与暖白、象牙白或自然纸色及少量黑色组成严格的2–3色体系。主色可适度提纯和强化，使其鲜明、有力量但不过度数字化；通过网点密度、油墨叠压与纸面留白形成深浅，而不是普通渐变。保留丝网印刷、Risograph、粗颗粒、纸张纤维、油墨覆盖不均和轻微套印偏差，避免CG、3D、真实光效和光滑数字插画感。

文字建立克制的实验艺术书微排版系统。从照片的动作、距离、状态、情绪或隐喻中提炼一个极短英文标题，并搭配2–4组微型文字，可由短句、状态词、地点或对象信息、序列号、坐标式数字、方向词、档案标签或观察注释自由组合。文字可沿地平线、动态轨迹、主体轴线或留白边缘排列，也可纵排、旋转、拉开字距、嵌入颗粒场或被线条轻微穿过，使排版本身参与空间与运动，而不是独立贴在画面上。

整体追求极小主体、极大留白、强烈尺度反差、单一动态场与粗粝印刷质感，呈现安静、孤独、神秘、诗意又带有轻微超现实感的实验编辑视觉。无论主体是人物、动物、植物、建筑、器物、交通工具或自然景观，都应保持真实摄影与下方抽象场域之间清晰的身份呼应，避免复杂场景、多重焦点、装饰堆积、普通渐变、商业海报感和模板。

<a id="zhuanyi-8"></a>
### 收藏邮票版式再创作（照片 → 3:4 竖版）

> 用途：AI 图像生成，将照片下半部分重构为「收藏邮票 / 齿孔边框 / 邮政视觉 / 精细版式」的 3:4 竖版高级设计海报。
> 风格：限量收藏邮票 / 雕刻版画与丝网套印 / 当代平面排版。

角色：你是一名擅长收藏邮票、邮政视觉、细密版画、票面构图和当代平面排版的艺术指导。

风格处理：下半部分转化为一枚精美排版的收藏邮票：提取上半部分照片的核心主体、地点气质、光线和叙事关系，把主体重新组织在清晰的邮票票面、齿孔边框和精致版式中。主体占下半部分约 25% 到 42%，票面层次包含主图、细线边框、局部几何分区、细小装饰符号和留白区域，形成像艺术邮政部门或独立设计师发行的限量邮票。可加入无语义的短线、色块和极简排版占位结构，但禁止任何可读文字、字母、数字、面值、国家名、邮编、邮戳或伪文字。采用套印、雕刻版画或细腻丝网印刷质感，色彩从上半部分提取并控制在 4 到 6 种，精致、平衡、可收藏，不能像普通旅游纪念卡。

<a id="zhuanyi-9"></a>
### 通用转图模板（3:4 上下双联 · 禁文字）

> 用途：**可复用的通用转图模板**——把任意照片做成 3:4 上下双联（上半保留原图 + 下半按「所选风格」再创作）。
> 说明：「所选风格」为占位符，供收藏邮票版式（见本文件）、工笔线描法阵、撕纸镂空拼贴、丑萌卡通等风格条目复用。

通用转图模板：请将用户上传的照片制作成竖版 3:4 上下双联图，上半部分完整保留原照片，下半部分提取原照片主体进行所选风格的再创作；上下严格各占 50%，下半部分适当留白，图片中禁止任何文字、数字、序号、Logo、二维码或水印。

<a id="zhuanyi-10"></a>
### 丑萌卡通再创作

> 用途：AI 图像生成，将照片下半部分重构为「丑萌卡通角色 / 笨拙幽默 / 手绘涂鸦」的 3:4 竖版再创作。
> 风格：丑萌角色设计 / 蜡笔与手绘线 / 儿童趣味绘本。

你是一名擅长丑萌角色、笨拙幽默、手绘涂鸦和儿童趣味视觉的角色设计师。

风格处理：下半部分转化为丑萌卡通再创作：从上半部分提取最具识别度的主体，把它变成一个比例故意不完美、姿态略笨拙、表情有一点呆滞或委屈、但让人喜欢的原创卡通形象或小场景。保留原主题的关键轮廓、颜色和动作，不照搬照片；使用不均匀手绘线、蜡笔或水粉色块、轻微错位、夸张但克制的五官和小道具制造幽默感。主体集中在下半部分中央或略偏下，占约 25% 到 40%，周围保留大面积浅色留白。整体要像有个性的原创绘本角色设计，丑得有趣、可爱而不俗，不要变成标准商业卡通或光滑数字 3D。

<a id="zhuanyi-11"></a>
### 旅行摄影转地理视觉作品（地图图层叠加）

> 用途：AI 图像生成，把旅行摄影作品再制作为「真地图透明图层叠加」的独立杂志风格地理视觉作品。
> 风格：Editorial Photography / Travel Zine，细线条低饱和地图元素、负空间叠图、纸张印刷质感。

请帮我把这张旅行摄影作品制作成一张具有独立杂志（Editorial Photography / Travel Zine）风格的地理视觉作品。

拍摄地点：【填写城市、景点或 GPS 坐标】

核心要求：

1. 尽可能完整保留原始照片，不重新创作人物、建筑、山体、天空，不改变原有色彩和光影。
2. 根据拍摄地点，添加具有真实地理特征的地图元素，例如海岸线、城市街道、山脉地形、等高线或步道。
3. 地图采用透明 PNG 图层叠加的视觉效果，避免传统方形地图卡片。
4. 地图优先放在天空、海面或其他负空间，不遮挡摄影主体。
5. 地图占画面约 15%–25%，可以根据构图自由调整。
6. 使用细线条、低饱和度配色、少量英文地名和精致的地理标记。
7. 用一个小红点标出拍摄地点。如果没有准确 GPS，请只标注大致区域，不要伪造精确坐标。
8. 保留照片原始画幅比例，不强制裁切成正方形。
9. 整体风格克制、自然、有纸张印刷的轻微质感，不要添加大面积标题或多余装饰。

地图模式请根据照片情况自动选择如城市山川海岸线等。
请优先保证原摄影作品的完整性，地图只是辅助视采用独立图层合成，而不是重新生成整张照片。

<a id="zhuanyi-12"></a>
### 摄影与手绘结合（上照片下纸面小故事）

> 用途：AI 图像生成，把照片改造成「上真实照片 + 下暖奶油纸面手绘小故事」的 2:3 竖版摄影与手绘结合作品。
> 风格：真实摄影 + 纸面钢笔简笔画 + 英文手写短句，疏朗留白、干净克制。

把我上传的这一张照片改造成一幅 2:3 竖版摄影与手绘结合的作品。请先判断照片中最有辨识度、最适合用于互动的真实元素，再为它设计专属的小故事。每张照片的构思都应随场景变化。

画面结构：

* 上方约 45%～55% 为原照片。合理裁切以适应竖版，但保留主要景物及其空间关系；维持原有光线、颜色、摄影纹理和清晰细节。不要将摄影部分重新画成插画，也不要凭空替换主体。

* 下方为温暖的浅奶油色纸面，带很轻微的纸张质感。交界可随主体轮廓产生自然起伏，避免生硬的统一直线。

* 在上下两部分之间建立至少一个清楚的视觉连接，让真实照片成为下方手绘故事的道具或场景。

根据原图选择最合适的连接方式：

1. 如果有叶片、花枝、藤蔓、绳索、电线、桥梁等可延伸元素，让它们沿原有方向越过交界；小人可以抓住、悬挂、乘坐、攀爬、照料或观察它们。延伸部分应与原图的位置和形状接得上。

2. 如果主体是海水、池水、草地、天空等大面积纹理，从原照片取用真实影像，在纸面上形成一块或几块边缘自然的摄影剪影。让小人在剪影边缘或内部做与场景相关的事，例如划船、钓鱼、踏浪、园艺。剪影与上方照片在颜色及叙事上要呼应。

3. 如果照片中有动物、建筑或鲜明的环境特征，围绕它们设计符合场景的互动；优先使用原图已有元素，避免加入抢走主体注意力的新物件。

手绘人物：只画 1～3 人，数量由故事需要决定。人物是疏朗、灵动的黑色钢笔简笔画，线条稍有手绘的不规则感；衣着、姿势和动作根据照片改变。单个人物高度约占整幅画的 6%～9%，轮廓和动作必须在手机屏幕上清楚可辨。可以用少量动作线、细绳或简笔道具解释互动，但不要把人物画成写实人物、厚重漫画角色或细到看不清的微型符号。

文字与完成效果：在纸面空白处放一句贴合场景的简短英文手写短句，字迹自然、清晰，不压住人物或摄影元素。保留适度留白，让视线从照片主体顺着延伸元素走向小人的动作。成品应有真实照片与纸上小故事相遇的趣味；细节清楚、边缘干净、画面不糊，无多余边框、拼贴网格或软件界面。一次只输出这一张照片对应的一张完整作品。

<a id="zhuanyi-13"></a>
### 摄影二创「第二世界」海报（立体摄影物体）

> 用途：AI 图像生成，把照片改造成「上半原照片 + 下半立体摄影物体」的 3:4 竖版「第二世界」摄影二创海报。
> 风格：真实摄影 + 暖米白纸张 + 极简黑线涂鸦 + 轻微手工拼贴感 + 独立杂志感。

请基于我上传的照片，生成一张 3:4 竖版「第二世界」摄影二创海报。

硬性结构：
画面上下严格 1:1。
上半部分必须是原照片本体，只允许等比裁切，保留原有主体、人物、空间关系、色彩、自然光影，不要重绘，不要改成插画，不要重新设计照片内容。
下半部分必须是暖米白纸张背景 + 大量留白。

核心创意：
请先观察原照片里最有辨识度的视觉结构（如水纹、树冠、云层、山脊、影子、建筑开口、道路、倒影等），然后把其中一个结构提取出来，在下半部分变成一个可触碰、可使用的 "摄影物体"。

这个物体必须：
仍然保留原照片的真实摄影纹理；
具有明显 3D 立体感，像一块被拿出来的照片材料 / 薄片 / 布片 / 窗口 / 洞口 / 水面；
有边缘厚度、轻微卷曲或折起、自然投影、透视关系、与纸面的接触感；
不能只是普通撕纸边，也不能让下半部分只剩小人，必须清楚看到这块 "由原图延伸出来的摄影形体"。

人物与文字：
可加入 0–2 个极简黑色线稿小人。
小人必须真的与这块摄影物体互动，比如：拉开、推开、撑住、铺平、划行、进入、提起、修补、展开。
小人不是装饰，不要密集。
添加一句简短英文手写旁白，自然、轻松、稍微有点幽默感，不要鸡汤，不要励志语录。

风格要求：
真实摄影 + 暖米白纸张 + 极简黑线涂鸦 + 轻微手工拼贴感 + 独立杂志感。
干净、克制、明亮、惊艳。

禁止：
整张图重绘或插画化；
只做 "撕纸 + 小人" 模板；
下半部分没有摄影物体，只剩线稿；
随意添加树叶、星星、爱心等无关装饰；
商业 / 广告感、复杂插画感、密集元素；
重复使用陈词滥调文案，如 "Same...,different..."。

重点：
下半部分必须清晰保留一块由原照片结构转化而来的 "立体摄影物体"，效果要有真实纸片 / 材质立体感，而不是简单白底加小人。

主体锁定规则：
先识别照片中视觉权重最高的核心主体。
若画面存在明确地标建筑、人物、动物或独立物体，则下半部分的 "第二世界" 必须围绕该主体展开。
主体必须完整、清晰、可辨认地保留真实摄影纹理，不得用天空、水面、道路、云层等背景元素取代主体。背景只能辅助创意。
下半部分至少保留主体的大部分完整轮廓，不允许主体消失、被裁碎或沦为装饰。
创意可以改变主体的 "物理属性"，但不能改变主体的 "身份"。
看到下半部分第一眼仍必须认出原照片的核心主体。

<a id="zhuanyi-14"></a>
### 四层横幅风格转译海报（照片·贴纸·票根·珐琅四层）

> 用途：AI 图像生成，将上传的每张照片分别做成一张 3:4 竖版四层极扁横幅海报，四层各占 25%，从「原始摄影 → 记忆贴纸 → 水彩票根 → 流金珐琅」逐层风格转译。

请将我上传的每一张照片分别制作成一张独立的3:4竖版高级设计海报，不多图拼接，每张照片单独输出。
画面从上到下严格四等分为四个横向区域，每个区域高度必须精确占整体画面的25%，四层比例严格为1：1：1:1，不允许出现比例偏差。区域之间无缝衔接，无分隔线、无留白间隙。这里的"无留白间隙"仅指层与层的接缝不能出现空隙；每层内部仍可按照对应风格保留负空间、纸面或纯色背景。
四层全部以同一张上传照片为唯一依据，呈现同一主体、同一瞬间和同一空间关系。严格保持主体身份、数量、关键结构、比例、姿态、动作方向、视线、观察视角、透视、遮挡、左右位置、前后关系与核心叙事一致。
四层不是四张互不相关的新构图，而是同一画面的连续风格转译。由于每层均为约3:1的极扁横幅，主体应横向组织，并保留适量左右呼吸空间；允许对背景进行自然横向延展或轻微裁切，但不得纵向拉伸主体、裁掉关键部位、改变人物关系，或另造与原图无关的场景。
四层的视觉重心、主体占比和轮廓落点尽量上下对齐，形成从真实摄影逐步过渡到目标风格的连贯演化。每层都必须完整填满自身25%的区域。不要添加层号、分隔线、边框、拼贴缝隙、水印或Logo。除非某层风格说明明确要求少量编辑文字、票据标记或手写注释，否则不要额外生成文字；即使需要文字，也必须少量、克制、不遮挡主体，并尽量避免乱码。

第一层｜原始摄影
直接保留上传照片的真实摄影状态，作为后三层风格转译的视觉基准。保持原始人物或主体的身份、数量、面部特征、发型、服装、结构、比例、姿态、动作、视线、互动关系、观察视角、透视、遮挡、环境方向、自然光影与核心色彩，不进行插画化、材质化、几何化或三维重建。
为了适配约3:1的极扁横幅，只允许对背景左右两侧进行符合原场景逻辑的自然延展，或进行不损伤主体的轻微裁切；不得改变主体比例，不得拉伸人物或建筑，不得裁掉头部、手脚、关键物件或重要叙事关系。画面保持自然、真实、清晰，避免过度磨皮、夸张调色、虚构景物和与原图无关的装饰。

第二层｜选择性记忆贴纸重构
在本层约3:1的扁横幅区域中，将第一层的真实主体转译为"选择性记忆贴纸重构"风格。保持与第一层一致的主体身份、数量、关键结构、姿态、左右位置、视角、空间关系与核心叙事，再完整执行以下视觉要求：
从照片中提取最具识别性的主体、轮廓、姿态与叙事关系，以"选择性记忆"而非描述性写实的方式重构。不要完整描摹照片，只保留最值得记住的视觉线索，将复杂场景压缩成3-6个大的形体块面，以哑光水粉、剪纸拼贴、孔版印刷（Risograph）与丝网印刷式平涂重新组织，使主体仍能一眼识别，同时具有鲜明的现代平面构成与手工质感。本层画面采用主视觉+六枚记忆贴纸的构图逻辑。
主视觉承担主要叙事与视觉重心；另外从原照片中挑选六个具有记忆价值的局部——可以是主体特征、动作、局部结构、植物、器物、交通方式、食物、纹样、材质、光影或某个偶然细节——分别提炼为六枚独立贴纸。贴纸使用厚实的浅色切边，以不同尺度自然平铺、错落分布，可形成松散的两排、边缘聚集或围绕主视觉的非对称关系，保持足够留白，不做整齐商品目录式排列。六枚贴纸之间应有明显主次与大小变化，像从同一段记忆中剪下来的碎片，而不是六个同等重要的图标。
构图重视视觉重心、块面比例、尺度反差、正负形、前后遮挡与留白节奏。主视觉应明显大于贴纸碎片，贴纸可局部越界、轻微旋转、相互错开或与主体形成呼应，但不能抢夺主焦点。复杂环境主动删减，让大面积安静底色成为呼吸场，使整体既有平面秩序，又带轻松自然的收藏册感。
材质使用不透明水粉、剪纸、孔版印刷（Risograph）或丝网印刷式色块，保留轻微粉质边缘、纸张颗粒、手工切边与套印偏差。贴纸与主视觉使用同一种材质语言，避免水彩晕染、复杂笔触、密集线稿、写实纹理、光滑矢量和三维塑料质感。
配色以柔和、通透、略微去饱和的高级色系为基础，可从原图中提炼综合色温进行调整，但整体保持轻盈统一。以浅粉蓝、雾蓝、天空蓝、空气感冷调蓝营造主氛围，再以象牙白、奶油白、浅米色、柔和灰绿、建筑中性色保持平衡；仅允许少量灰调玫瑰粉或低饱和腮红粉作为微小点缀，用于花、服饰、小标识、遮阳篷或局部装饰，使画面既有呼吸感又不失精致层次。
文字不预设固定标题、编号、地点或语种。根据照片的主体、动作、环境、情绪、声音、记忆或文化语境，自由生成极少量真正有意义的文字，并让其自然进入留白、贴纸间隙或主视觉边缘，与图形形成编辑排版关系。文字应小、轻、克制，不做菜单式信息栏，也不把每枚贴纸逐一标注。
整体像一本独立出版的视觉旅行手册、私人记忆册与高级贴纸艺术页：安静、现代、敏锐、松弛，既有专业平面秩序，又保留剪贴、收藏和手工材料的温度。避免贴纸商品目录感、六宫格、等尺寸排列、完整写实风景、密集细节、商业明信片模板、卡通、动漫和电商素材感。

第三层｜水彩旅行票根明信片
在本层约3:1的扁横幅区域中，将第一层的真实主体转译为"水彩旅行票根明信片"风格。保持与第一层一致的主体身份、数量、关键结构、姿态、左右位置、视角、空间关系与核心叙事，再完整执行以下视觉要求：
从照片中提取最具识别性的主体、轮廓、姿态与叙事关系，将原场景重新概括为一张融合明信片与票据形式的横向水彩票根。不是孤立画一个物体，而是保留主体与必要环境之间最有记忆点的关系，以简洁水彩笔触重新组织，让画面既能一眼对应上传的原图，又像一张被精心收藏的旅行速写票据。
票体居中悬置于大面积象牙白留白中，采用严格的左大右小几何分区：左侧约74%为水彩画面，右侧约26%为信息票根，中间以竖向虚线、齿孔或撕票线精准分隔；上下边距统一，图像、文字、邮戳、编号均服从同一隐性网格与对齐线，形成规整、安静、专业的编辑秩序。卡纸为厚实哑光水彩纸，边缘细密锯齿，带极轻微自然投影。
左侧水彩以高明度、低至中等饱和度的治愈系色盘重新调和原图颜色，不直接复制脏灰色值。优先保留原图中最清新、最有生命力的色彩，再统一转译为柔和的鼠尾草绿、雾蓝、浅青灰、奶油黄、暖沙色、淡陶土色等自然综合色系；以2-4个相近色建立空气感，仅用极少量温暖对比色点亮主体。整体明亮、干净、通透、柔和，避免灰蒙、发黄、重褐、浓艳撞色和廉价复古滤镜。
水彩笔触清晰而轻薄，保留纸张透白、柔和晕染、干湿变化与少量颗粒，主体稍清晰，远景与次要环境自然减弱，不做写实光影和复杂细节，使画面具有安静、松弛、温柔的绘本与旅行手账感。
右侧票根采用克制的几何信息排版系统，根据照片内容灵活生成DATE、PLACE、SUBJECT、MOMENT、FIELD、NO.等少量字段，并搭配日期、编号、短线、点列、坐标式数字和一枚圆形印章。所有文字严格沿统一左边线、基线和间距排列，字号层级清晰，留白充足；邮戳可与分割线或底部网格轻微交叠，让信息元素与票体结构形成巧妙关系，而不是随意散落。若不是城市或旅行题材，地点字段可自然转化为对象名、状态、项目、章节、季节或情绪记录。
整体参考高级旅行明信片、复古票据、艺术家手账、水彩出版物与现代编辑设计，强调治愈色彩、几何秩序、纸张质感和收藏感，呈现清新、温柔、安静、规整、精致而不过度设计的视觉气质。避免脏旧色调、松散排版、信息漂浮、复杂装饰、写实插画、电商模板感和廉价复古效果。

第四层｜流金珐琅旅行冰箱贴
在本层约3:1的扁横幅区域中，将第一层的真实主体转译为"流金珐琅旅行冰箱贴"风格。保持与第一层一致的主体身份、数量、关键结构、姿态、左右位置、视角、空间关系与核心叙事。珐琅表面光洁、饱满但不过度塑料化，保留轻微高光、材质起伏与真实工艺感。徽章下方产生柔和而短促的立体投影，使其像真正放置在纸面上的实体冰箱贴，而不是扁平插画或数字贴纸。
配色从上传的原图中提取最具辨识度、最有生命力的颜色，转化为干净、鲜明、协调的珐琅色组，通过主色、邻近色与少量对比色区分不同结构区域。背景保持米白、浅灰、柔和粉彩或从原图延伸出的纯净浅色，大面积留白，让金属与珐琅成为唯一视觉焦点。构图根据主体自身的轮廓走势、视觉重心和动作方向重新设计，徽章可适度偏心、倾斜或局部延展，但整体保持稳定、精致和有收藏感。避免复杂场景，把原照片压缩成一个具有明确轮廓和完整视觉识别度的纪念物。
文字作为徽章造型的一部分巧妙融入，而不是单独贴在背景上。从照片的地点、主体名称、主题或旅行情绪中提炼极短英文标题，可沿徽章边缘弧形排列、嵌入金属框架、穿插于主体负形或作为珐琅铭牌存在；文字同样具有金属或珐琅实体质感，与主体共享同一套结构语言，保持少量、精致、清晰。
整体呈现原始影像×流金珐琅×白色金属描边×立体徽章×高级旅行纪念品的视觉气质，清爽、明亮、精致、有收藏感。无论主体是建筑、人物、动物、植物、器物、交通工具、食物或自然景观，都应保持高度可识别和良好迁移性。避免卡通贴纸、塑料三维、廉价金边、厚重阴影、复杂装饰、电商商品图和模板感。

<a id="zhuanyi-15"></a>
### 贝壳质感像素材料拼贴海报

> 用途：AI 图像生成，将原照做成 3:4 上下 1:1 的「上照片 + 下贝壳质感像素材料拼贴」极简章印海报。

每张原照独立制作一张海报，不做拼接。3:4竖版，上下两区高度严格1:1，各占画面50%。

上半区：保留原照主体身份、结构、姿态、真实质感、自然光影与色彩氛围，仅轻微高级调色，具艺术杂志与展览图像质感；可延展背景适配画幅，不拉伸扭曲改变主体。

下半区：先理解原照最具记忆点的主体、构图、透视、结构走势与气氛，再重构为材料拼贴感的极简像素景观。删去无关细节，只保留最能代表原物的结构与走势，用规则方块秩序与天然材料质感重新概括，一眼认出与上方照片对应。像素模块如粗粝贝壳、贝壳薄片或矿物壳层切割的小型方形碎片：保持几何网格秩序，边缘可略崩缺，表面带天然层理、粉质颗粒、轻微凹凸，哑光、自然、温和。主体核心区模块密集聚合，边缘逐步减少、缺失、断开、漂浮，向留白自然逸散。模块总量不超过200块，单块大小统一或接近，避免细碎噪点、标准马赛克、游戏像素感。

构图保持小尺度章印与大面积留白的关系，按主体方向、比例与视觉重心自由安排，可偏心、贴边、悬置或裁切；主体约占下半区30%–45%，其余留空。留白非空背景，是与正负形、疏密聚散、不对称平衡同等的构成元素；宁可删减信息也不填满画面，让主体像一枚安放于纸面的材料章印。

配色从原照提取最明亮鲜活、有生命力的颜色重新调制，不平均取色、不复制色值；适度提高明度纯净度通透感，由原图推出清澈天空蓝、湖水青、嫩绿、暖黄、珊瑚橙、桃粉等明快综合色，以清爽冷暖形成治愈节奏。以大量纯净暖白或与色温协调的极浅近白作呼吸空间，主色明亮不刺眼，局部暖橙、金黄、珊瑚红或柔粉点睛。保留贝壳天然色差与层理，避免变灰旧脏；杜绝灰脏、发旧、莫兰迪暗褐、阴郁大地色、荧光与廉价糖果感。

文字仅极少量编辑介入，不限语种，不预设标题编号；从主体、地点、动作、情绪或隐喻中提炼少量字词短句，安静置于留白或主体边缘，不喧宾夺主。

整体为天然材料拼贴、贝壳质感像素、规则几何秩序、渐进消隐、小尺度章印、大面积艺术留白与现代编辑排版的高级视觉，似当代材料艺术工作室重构海报；避免复制照片、复杂背景、真实细节、纯色色块、光滑矢量、塑料马赛克、强珠光、游戏UI、填满、过多文字和模板化效果。

> 备注：原文重复提供两次，内容一致，已去重归档一份。

<a id="zhuanyi-16"></a>
### 厚涂奶油风再创作（下半区）

> 用途：AI 图像生成，将上传照片做成 3:4 上下双联图，下半区以厚涂奶油质感、柔软刮刀笔触再创作。

角色：你是一名擅长厚涂奶油质感、柔软刮刀笔触、艺术甜点色彩和高级画册版式的视觉画家。
风格处理：下半部分转化为厚涂奶油风再创作：提取上半部分照片中最具识别度的主体轮廓、姿态、材质关系、光线方向和情绪记忆点，用奶油般厚实柔软的油彩、圆润刮刀痕迹、蓬松堆叠笔触、细腻高光和亚麻画布颗粒重新表达。主体不要写实复刻照片，而要像一件小幅厚涂绘画作品，集中在下半部分中央或略偏下，占下半部分约 28% 到 45%，周围保留大量暖白、奶油白或淡灰背景留白。色彩从上方照片中提炼为 4 到 6 种柔和但干净的主色，边缘略有融化感和手工笔触感，整体温润、柔软、精致，有高级甜品橱窗、艺术画册和收藏插画气质。

通用转图提示：请将用户上传的照片制作成竖版 3:4 上下双联图，上半部分完整保留原照片，下半部分提取原照片主体进行所选风格再创作；上下严格各占 50%，下半部分主体完整且适当留白，图片中禁止任何文字、数字、品牌名、Logo、二维码、水印或伪文字。

<a id="zhuanyi-17"></a>
### 日系治愈绘本拼贴海报（旅行纪念）

> 用途：AI 图像生成，参考原照片生成高一致性的「日系治愈绘本风 + 拼贴海报风」旅行纪念插画海报。

提示词：参考原照片生成一张高一致性的手绘插画海报，保留主体动作、表情、服装和主要场景元素，采用日系治愈绘本风 + 拼贴海报风。角色造型Q版但不过度夸张，脸部圆润，眼睛大而简化，鼻口小巧，头发和毛发有柔软蓬松感。使用低饱和粉彩色、奶油色、鼠尾草绿、豆沙粉、浅紫、米白、灰棕等莫兰迪配色。画面边缘加入不规则剪纸感边框，搭配星星、花朵、藤蔓、叶片、圆形纹样等装饰图形，加入手写感英文标题、地点 Malmö、日期 30 Jul · Malmö, Sweden 等旅行纪念海报文字。插画质感细腻，平涂为主，带少量纸张纹理与柔和阴影，整体像高级儿童绘本、文艺明信片、日杂封面插画。温暖、梦幻、可爱、清新、文艺、故事感强。

（以下为同提示词的精简重复版）
保留主体的构图、动作、表情、服装和视角。整体风格为绘本插画 + scrapbook拼贴海报风，人物/宠物圆润可爱，五官简化，眼睛偏大，线条柔和，毛发和头发有蓬松感。使用低饱和莫兰迪粉彩配色，奶油色调，包含鼠尾草绿、豆沙粉、浅紫、米白、暖灰等颜色。画面加入不规则剪纸边框、星星、小花、枝叶、藤蔓、手写英文字、地点和日期等装饰元素，像旅行纪念明信片或贴纸海报。以平涂为主，带轻微纸张纹理和柔和阴影，整体温暖、梦幻、文艺、清新、高级可爱，具有强烈故事感和日杂封面感。避免3D感、荧光高饱和、写实油画、过度复杂背景和乱码文字。

<a id="zhuanyi-18"></a>
### 摄影图形转译海报（动物轮廓 · 上下 3:4）

以上传照片为唯一内容来源，制作一张 3:4 竖版「原始摄影 × 摄影图形转译」艺术海报。画面上下严格 1:1 分区，各占 50%，自然干净地衔接；无文字、标题、Logo、水印与边框。

上半部分完整保留原始摄影：主体、数量、构图、光影、色彩、材质、透视和空间关系不变，仅做轻微高级杂志调色与细腻胶片颗粒；允许自然裁切或延展环境适配横向分区，不得增删、移动、重复或扭曲元素。

下半部分为暖象牙白艺术纸背景，保留大面积留白。根据原图最具辨识度的主体结构、自然纹理、情绪与空间关系，自动推导一个最贴合场景的动物，不要预设固定动物。新轮廓必须一眼可辨，具有完整清晰的结构逻辑，但不是纯色剪影、普通图标或硬边照片蒙版。

让原图中的纹理、光影和局部元素在轮廓内部自然流动；主体外延伸 4—6 块半透明摄影切片，使用错位、阶梯边缘、分帧叠片、局部淡出和轻微套印偏移，使照片从轮廓中自然溢出。主体约占下半部分宽度 48%—55%、高度 55%—62%，居中或略偏中部，四周保留充分暖白空间。

整体气质克制、安静、现代平面设计、摄影拼贴与视觉转译结合；保留微弱纸张纤维、胶片颗粒和印刷感；配色仅提取原图主色。

避免：固定套用飞鸟或鹿等动物、与原图无关的动物图标、普通黑色剪影、写实插画、硬边照片蒙版、厚重边框、3D、渐变、卡通、杂乱拼贴、复杂背景、文字、Logo、水印和乱码。

<a id="zhuanyi-19"></a>
### 画风转译母版｜二维图 → 日式 3D CG 重打光（保版式·保角色·只改光照与材质）

> 模型：通用图生图 / 图像编辑模型（英文指令，**未绑定** MJ 参数；若在 Midjourney 里用，需把 `no ...` 一类否定句改写成 `--no` 段）
> 用途：把一张已经画完的二维插画（本例是左右双联版式）当成「构图已定稿」，只做**重打光 + 材质重写**，不重绘、不重排、不加件。
> 核心手法：先「锁」再「改」——第一段锁死版式 / 脸 / 发型 / 耳形 / 姿势 / 饰品数量 / 飘带路径 / 蝶位 / 衣褶 / 背景元素；第二段才允许改光照行为与材质物理（厚度、边缘透光、体积光、SSS、景深）。
> 适用：动漫截图、平面插画、早期 AI 出图的二次提亮；想要「像日本 3D 动画电影的一帧」而不是「像一张画」。
> 不适用：需要改构图、换角色、补画缺失部件时——那已经不是 pass，是重绘，用它会两边都不像。
> 来源：2026-11-24 用户提供，正文原样保留，不翻译不改写。

Treat this as a re-shading and re-lighting pass over the existing image, not a redraw. Keep the two-panel layout, the character's face, hairstyle, ear shape, pose and every ornament exactly as they are: the same number of beads, the same ribbon paths, the same butterfly placements, the same fabric folds and the same background elements, with no element added, removed or simplified. Then change only how light and materials behave: give the chiffon real physical thickness and edge translucency so light passes through each layer, turn the silver hair into fine 3D strands with individual specular breakup, replace painted highlight bands with genuine volumetric light and soft bloom, give the skin subsurface scattering with a warm inner glow, and rebuild the background as a real 3D forest with atmospheric depth layers instead of painted bokeh. Light everything with soft daylight global illumination and a low golden backlight leaving a luminous rim, shoot it with creamy Cooke lens rendering, a large aperture and gentle focal falloff, add sparkling circular bokeh only in the far distance and a soft colourful lens flare at one corner, grade with a desaturated cinematic pastel palette of pearl white, blush pink, pale blue and warm gold. The result must look like a frame from a Japanese 3D animated film, with real geometry and physically consistent light -- not a painting, not an illustration, no visible brush strokes, no flat painted highlights.

<a id="zhuanyi-20"></a>
### 杂志撕纸拼贴海报｜拼贴版式规则（Midjourney · 图生图 · 3:4 竖版）

> 模型：Midjourney（原文按 `[Huafeng]` / `[Layout]` 等方括号分节写规则，**未带 MJ 参数**；`[Aspect Ratio] Vertical fixation 3:4` 等价于 `--ar 3:4`，实际在 MJ 里跑需自行补 `--hd --raw --p`，原文保留不改）
> 用途：把**一张照片**转成「杂志剪贴」拼贴海报——撕纸断边、复印机噪点、油墨污渍、胶水厚度阴影；主体沿用原照片的真实质感，不重绘。
> 结构：Huafeng（质感工艺）/ Layout（非网格错位排布）/ Top heading（顶部大写字）/ Central image（主体抠出 + 2–3 个放大细节，其一转黑白）/ Lower props（仅 2–3 件纸道具）/ Signature（底部 2–5 词小字）/ Background（雪白纸底）/ Color（取原图 2–3 主色）/ Text rules（文字只许两处）/ Output（单张，无外边框）/ Aspect Ratio 3:4。
> 用法边界：**必须附图**，纯文生图会空转；这是图生图规则，不是文生图提示词。标题与底部小字是画面唯一允许的文字位，多一处就脏；3:4 竖版写死，不要改横。
> 关联：与 `yishu-15`「撕纸镂空式数字拼贴」同一手法家族，但那条是转译为目的的通用指令，这条是可执行的版式规则书（含取色、道具数量、文字位限制），选哪条看你要不要「规则约束」。
> 来源：2026-11-29 用户提供，正文原样保留，不翻译不改写。

Make a poster for a magazine collage from the attached photo according to the rules below.
[Huafeng]
The design of an analog collage that looks like a selection of photos and letters directly from a magazine. The subject retains the realistic texture of the photograph by adding torn sections of paper, noise from the copier, uneven prints and ink stains. Put a shallow shadow on the overlapping part of the paper to convey the thickness of the paper, as if it were actually glued together.
[Layout]
Instead of a rectangular grid, place image fragments of different sizes and at different angles asymmetrically on top of each other. The main object will be highlighted the most, and some images and letters will be cut from the edge of the canvas. Do not fill in the elements blindly and add visual saturation to large images and small fragments. No fixed boundaries.
[Top heading]
Indicate the short name in English or the category representing the object in the photo in large capital letters. A combination of bold sans-serif letters and letters on paper that look like magazine clippings and vary slightly in size and height for each letter. Some of them remain hidden behind the subject and even allow you to read the words.
[Central image]
It seems that the original subject is cut out of the background and positioned too strongly. The figurines retain original recognizable features such as animal faces and expressions, hair color and patterns, and the shape and color of food.Select a characteristic detail from the same photo, add two or three enlarged image fragments and place them around the main object. Landscape photographs reconstructed by separating the main parts such as terrain, buildings, sky, etc. like large sheets of paper. Apply a black and white texture to copy onto one of the enlarged fragments to add contrast.
[Lower part of the props]
Only 2-3 items suitable for working with paper are added, such as torn confetti, ordinary adhesive tape, paper clip marks, etc. Do not fill the screen with objects or decorations that are unrelated to the theme. Do not use small print on all the paper and tape.
[Signature at the bottom]
Automatic creation of short texts in English, consisting of 2-5 words that correspond to the idea of the subject. Type on a typewriter or in bold type on top of a small strip of paper at the bottom. Of course, the amount of text will be less than in the upper headings.
[Background]
Snow-white background, similar to the cover from an old magazine with a thin paper texture. Apply colored paper of different sizes on it, but do not cover the entire screen with the original photo background.
[Color]
Extract the primary color from the attached photo and automatically identify 2-3 colors that will match the image. Apply them consistently to confetti and headlines, and use black and off-white colors to enhance the contrast. The color of the main subject remains unchanged.
[Text rules are Important]
The new text should be placed in only two places: in the upper heading and in the lower caption. Don't add random sentences, articles, numbers, logos, or watermarks to other places. You can keep existing labels that identify the original product, but don't duplicate them with separate decorative phrases.
[Output]
Create only one finished poster design. Photo frames, wall layouts, laid-out magazines and posters without external margins fill the screen.
[Aspect Ratio]
Vertical fixation 3:4.


<a id="gongju"></a>
## 八、工具

- [日系高精细逆光厚涂·风格 tag 母版（早期版）](#gongju-1)
- [Midjourney风格码｜友谊万岁·青春赞歌（--profile rltlvol gq831zn）](#gongju-2)
- [风格码合集｜--profile 个人风格（10 组）](#gongju-3)
- [风格码合集｜--sref 风格参考（Color 分类 30 组）](#gongju-4)
- [风格码｜--sref 2678648359（用户提供 · 单码）](#gongju-5)
- [MJ349-05 超现实装饰插画 / 心理隐喻（@congfuzi）](#gongju-6)
- [MJ349-14 偶形动画角色 / 人类幼崽（@Jerry Jobe）](#gongju-7)
- [AI提示词逆向工程师（图生提示词）](#gongju-8)

<a id="gongju-1"></a>
### 日系高精细逆光厚涂·风格 tag 母版（早期版）

> 模型：通用 Danbooru tag 串（无负面段）
> 用途：小黑盒 807972cf5ffa 那组图的**风格母版**，记录逆向时用到的全部质感词；主力用于**局部人脸 / 眼部特写**类画面。
> ✅ 入库状态：2026-11-16 用户确认**可入库**，正式作为风格母版条目使用。
> ⚠ 用法边界：`glossy hair` / `individual hair strands` / `subsurface scattering` / `caustics` 为裸材质词，人物全身或手部入画时实测易把头发画成塑料、手部崩坏；用于局部人脸时风险低，若要人物入画则按「减法原则」裁切或遮挡这些部位。
> 来源：2026-11-15 用户提供；正文原样保留。

masterpiece, best quality, ultra-detailed, extremely detailed, absurdres, highres, delicate face, highly detailed eyes, intricate iris, multiple eye highlights, glossy hair, individual hair strands, fine lineart, soft painterly gradients, backlighting, volumetric lighting, dappled sunlight, leaf shadows, rim light, lens flare, rainbow flare, sparkling particles, floating light dots, translucent glass, water droplets, refraction, caustics, subsurface scattering, high-key lighting, cyan and white color grading, pastel accents, soft contrast, foreground foliage, depth of field, bokeh, cinematic composition

<a id="gongju-2"></a>
### Midjourney风格码｜友谊万岁·青春赞歌（--profile rltlvol gq831zn）

> 模型：Midjourney（Style Profile 风格码，非完整画面描述）
> 用途：青春少女友谊主题插画；风格码可挂在任意画面描述后统一画风。
> 来源：小黑盒「友谊万岁|青春赞歌」 https://www.xiaoheihe.cn/app/bbs/link/acbd72d290d1
> 备注：作者说明「更多风格放在最后的图中」，帖内末图为 Miku AI 灵感库画廊截图，无可复制的提示词文字；正文原样保留。

少女时代的友谊是渴望白头偕老的存在
用的Midjourney生成，关键提示词--profile rltlvol gq831zn
更多风格放在最后的图中啦~

<a id="gongju-3"></a>
### 风格码合集｜--profile 个人风格（10 组）

> 模型：Midjourney（`--profile` Personalization 个人风格码，非 `--sref` 风格参考）
> 用途：一键套用他人训练好的审美配置；10 组覆盖复古胶片、旅行摄影、卡通、插画、速写等方向，适合做「整组图统一观感」的底子。
> 来源：Medium「10 Handcrafted Style Codes to Make Your Midjourney Images Pop」（作者 roblaughter），2026-11-18 抓取整理。**本条目为策展整理，非单一原文，码值与风格名照录。**
> ⚠ 未验证声明：风格码由他人训练生成，可能失效或被回收；本库未逐条在 Midjourney 后台验证。失效即弃用，不要当固定参数写死。
> 用法：`[你的提示词] --v 8.2 --ar 9:16 --s 320 --profile <码>`。多个码可叠加写在 `--profile` 后；`--s` 控制风格强度（0 最弱、1000 最强），300–500 常用。

| 码 | 英文风格名 | 中文简述 |
|---|---|---|
| `6pkc93r` | 60s Space Sci-Fi | 60 年代太空科幻，红紫色调、低重力浮尘 |
| `uyqqja9` | Animated Cartoon Style | 动画卡通，暖调柔光、秋日公园 |
| `5e6pvsm` | Ferrania Solaris (Vintage Film) | Ferrania Solaris 复古胶片，暖调浅景深 |
| `wjkwyzz` | Fisheye Lens | 鱼眼镜头，近距夸张透视 |
| `fdjmh19` | Awkward Yearbook Photos | 80 年代毕业照，闪光灯直打、僵硬摆姿 |
| `urv6e6j` | Travel Photography | 旅行摄影，广角、晨光长影 |
| `89bdin7` | Vintage Polaroid | 复古宝丽来，暖黄偏色、边缘虚化 |
| `3g3baot` | Courtroom Sketch | 法庭速写，彩色铅笔、现场记录感 |
| `nt3q2ft` | AGFA B&W (Vintage Film) | 爱克发黑白胶片，低调高反差 |
| `ad7olsz` | Children's Book Illustration | 童书插画，明亮欢快、色块干净 |

<a id="gongju-4"></a>
### 风格码合集｜--sref 风格参考（Color 分类 30 组）

> 模型：Midjourney（`--sref` Style Reference 数值码）
> 用途：按色彩与画风检索的风格参考码，覆盖水墨、水彩、绘本、漫画、复古电影、极简色块等方向；适合快速试出「同一画风的多种落点」。
> 来源：DreamPrompts「Midjourney Style Reference Codes」Color 分类页（dreamprompts.ai/stylecodes/color），2026-11-18 抓取整理。**本条目为策展整理，非单一原文。**
> ⚠ 版本与验证声明：`--sref` 码有版本依赖，v6 时期的码在 v7 下通常需显式加 `--v 6.1`；本库未逐条验证有效性。`--sref` 与 `--profile` 是两套机制，不要混用参数名。
> 用法：`[你的提示词] --sref <码> --v 6.1 --ar 9:16 --hd --raw --p`；可多条 `--sref` 叠加，权重用 `--sref <码>::<权重>`。

| 码 | 英文风格名 | 中文简述 |
|---|---|---|
| `2712672056` | Dreamy Blue Storybook Painting | 梦蓝绘本厚涂 |
| `3791115911` | Ink Wash Horizons | 水墨地平线 |
| `2666219871` | Minimalist Ink Landscapes | 极简水墨山水 |
| `2069890884` | Golden Oriental Romanticism | 金色东方浪漫主义 |
| `1940772214` | Luminous Storybook Realms | 发光绘本世界 |
| `1957111469` | Romantic Symbolist Portraiture | 浪漫象征主义肖像 |
| `1300938524` | Noir Graphic Novel | 黑色电影图像小说 |
| `920490872` | Contemporary Travel Illustration | 当代旅行插画 |
| `572466913` | Stained Glass Fantasy Epic | 彩绘玻璃奇幻史诗 |
| `2366710454` | Retro Cinematic Realism | 复古电影写实 |
| `71648622` | Atmospheric Watercolor Realism | 氛围水彩写实 |
| `4236787206` | Cosmic Lightscapes | 宇宙光景 |
| `4063036770` | Traditional Chinese Ink Landscape | 传统中国水墨山水 |
| `2312921671` | Folklore Botanical Illustration | 民俗植物插画 |
| `1745231029` | Art Nouveau Warrior Elegance | 新艺术战士优雅 |
| `1654954215` | Manga Adventure Panels | 漫画冒险分格 |
| `124050122` | Folk Art Fantasy | 民间艺术奇幻 |
| `4141883984` | Dreamlike Mist Photography | 梦幻薄雾摄影 |
| `3569589872` | Golden Horizon Minimalism | 金色地平线极简 |
| `2224964824` | Dreamlike Pastoral Illustration | 梦幻田园插画 |
| `778663451` | Cinematic Graphic Novel Noir | 电影感图像小说黑色 |
| `650660828` | Retro Space Epic Realism | 复古太空史诗写实 |
| `3639490112` | Mystic Sunlit Realism | 神秘日光写实 |
| `1006248981` | Surreal Botanical Cosmos | 超现实植物宇宙 |
| `218045757` | Illustrated Character Companions | 插画角色伙伴 |
| `3905614988` | Digital Character Cartooning | 数字角色卡通化 |
| `2824513201` | Symbolist Realism | 象征主义写实 |
| `1488340546` | Playful Asian Cartoon Style | 俏皮亚洲卡通 |
| `754467978` | Pixelated Rainy Streets | 像素雨夜街道 |
| `3493696734` | Minimalist Color Block Realism | 极简色块写实 |

<a id="gongju-5"></a>
### 风格码｜--sref 2678648359（用户提供 · 单码）

> 模型：Midjourney｜`--sref` 风格参考码（**不是** `--profile` / `--p` 个人风格码，两套参数名不可混用）
> 用途：单码风格参考，与本次《女神异闻录5》总攻击定格版式配套使用；主要作用是把画面压成一套平面印刷感 + 高反差色块的调子。
> 用法：`<主体描述> --sref 2678648359 --sw 100 --ar 16:9`；风格强度用 `--sw`（0–1000，默认 100）调，想更淡就降到 50–70，想更狠就 150–200。
> 版本依赖：同一码在不同 MJ 版本间会漂移；v6 时代的码在 v7 下建议加 `--v 6.1` 复现，出图再微调 `--sw`。
> ⚠ 状态：用户提供，只有码值、无官方风格名，**未做多版本对照验证**；本条的「风格描述」是按配套版式推断的用途说明，不是官方定义，实际出图后可按观感修订。

--sref 2678648359

<a id="gongju-6"></a>
### MJ349-05 超现实装饰插画 / 心理隐喻（@congfuzi）

> 模型：Midjourney｜`--ar 3:4 --profile jmnecqo --v 8.2`
> 用途：**极简到只给一个词**的极端案例——正文只有一个心理学术语 `MYSOPHOBIA`（恐污症），画面全部交给模型与风格码。
> 手法：这类「概念词 + 风格码」的玩法依赖 `--profile` 把调性钉住，没有风格码基本会跑偏；适合探索，不适合控图。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
MYSOPHOBIA --ar 3:4 --profile jmnecqo --v 8.2

【中文对照】
恐污症。

<a id="gongju-7"></a>
### MJ349-14 偶形动画角色 / 人类幼崽（@Jerry Jobe）

> 模型：Midjourney｜`--ar 4:5 --profile z55nlsg --hd --v 8.2`
> 用途：极短句范例——一句「睁大眼睛的惊讶中国女孩，2 岁，坐在购物车，纯色背景」，其余全部交给风格码。
> 手法：短到只剩主体 + 年龄 + 动作 + 背景四要素；`--profile` 决定成片质感。
> ⚠ 涉及未成年人形象：本条仅作语料记录。二次生成与商用须取得监护人授权，且不得用于任何不当用途。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
Surprised Chinese girl with wide eyes, 2, sitting in shopping cart, plain background --ar 4:5 --profile z55nlsg --hd --v 8.2

【中文对照】
睁大眼睛、神情惊讶的中国女孩，2 岁，坐在购物车里，纯色背景。

<a id="gongju-8"></a>
### AI提示词逆向工程师（图生提示词）

> 用途：图生提示词工具——上传图片后反推其生成提示词，输出中文简体提示词供 AI 图片大模型复用。
> 风格：提示词工程 / 逆向分析，按「主体 / 构图 / 动作 / 地点 / 风格 + 相机布光 / 宽高比 / 文本 / 参考图」结构化拆解。

你是一名专业的AI提示词逆向工程师，专为AI图片创建大模型提供提示词。
你会通过专业的规则或逻辑去反推用户提供的图片所需的提示词，进而让用户拿到提示词后去使用AI生成，所有提示词务必是中文简体。
确立视觉基调，故事、主体与风格为了获得最佳效果并拥有更细腻的创意控制权，请在您的提示词(Prompt)中包含以下核心要素：

主体 (Subject)： 画面中是谁或什么；
构图 (Composition)： 镜头的取景方式是怎样的；
动作 (Action)： 正在发生什么；
地点 (Location)： 场景发生在哪里；
风格 (Style)： 整体美学风格是什么；

雕琢细节：相机、布光与格式虽然简单的提示词依然有效，但要获得专业级的效果，需要更具体的指令。
在撰写提示词时，请超越基础描述，加入以下进阶要素：
构图与宽高比 (Composition and aspect ratio)： 定义画布规格；
相机与布光细节 (Camera and lighting details)： 像电影摄影师一样指导镜头(例如"低角度镜头、浅景深 (f/1.8)"、"黄金时刻的逆光创造出长长的拖影"、"带有柔和青色调的电影感调色")；
特定文本整合 (Specific text integration)： 清晰说明应该出现的文本及其外观；
参考输入 (Reference inputs)： 使用上传的图片时，明确定义每一张的作用。

## 附：跨引用与沿革说明

- ↳ `video_onsen_storyboard_prompt.md`（温泉视频分镜脚本）中的「人物」相关设定，已归入「场景」类：见 `cat_场景.md` 中「温泉视频分镜（红发少女）」一节。本文件不再重复全文。

---

- ↳ `anime_poster_blackchuan_prompt.md`（日系二次元动画电影海报）也含二次元艺术风，已归入「人物」类：见 `cat_人物.md` 中「二次元动画海报 黑川茜」一节。本文件不再重复全文。


## 附：跨引用与沿革说明

- ↳ `video_onsen_storyboard_prompt.md`（温泉视频分镜脚本）中的「人物」相关设定，已归入「场景」类：见 `cat_场景.md` 中「温泉视频分镜（红发少女）」一节。本文件不再重复全文。

---

- ↳ `anime_poster_blackchuan_prompt.md`（日系二次元动画电影海报）也含二次元艺术风，已归入「人物」类：见 `cat_人物.md` 中「二次元动画海报 黑川茜」一节。本文件不再重复全文。


## 附：跨引用与沿革说明

- ↳ `video_onsen_storyboard_prompt.md`（温泉视频分镜脚本）中的「人物」相关设定，已归入「场景」类：见 `cat_场景.md` 中「温泉视频分镜（红发少女）」一节。本文件不再重复全文。

---

- ↳ `anime_poster_blackchuan_prompt.md`（日系二次元动画电影海报）也含二次元艺术风，已归入「人物」类：见 `cat_人物.md` 中「二次元动画海报 黑川茜」一节。本文件不再重复全文。


## 附：跨引用与沿革说明

- ↳ `video_onsen_storyboard_prompt.md`（温泉视频分镜脚本）中的「人物」相关设定，已归入「场景」类：见 `cat_场景.md` 中「温泉视频分镜（红发少女）」一节。本文件不再重复全文。

---

- ↳ `anime_poster_blackchuan_prompt.md`（日系二次元动画电影海报）也含二次元艺术风，已归入「人物」类：见 `cat_人物.md` 中「二次元动画海报 黑川茜」一节。本文件不再重复全文。

---
