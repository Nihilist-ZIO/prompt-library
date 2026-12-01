# 工具类

> 不产出画面，产出提示词或码：提示词逆向、风格码合集。

---

## 日系高精细逆光厚涂·风格 tag 母版（早期版）

> 模型：通用 Danbooru tag 串（无负面段）
> 用途：小黑盒 807972cf5ffa 那组图的**风格母版**，记录逆向时用到的全部质感词；主力用于**局部人脸 / 眼部特写**类画面。
> ✅ 入库状态：2026-11-16 用户确认**可入库**，正式作为风格母版条目使用。
> ⚠ 用法边界：`glossy hair` / `individual hair strands` / `subsurface scattering` / `caustics` 为裸材质词，人物全身或手部入画时实测易把头发画成塑料、手部崩坏；用于局部人脸时风险低，若要人物入画则按「减法原则」裁切或遮挡这些部位。
> 来源：2026-11-15 用户提供；正文原样保留。

masterpiece, best quality, ultra-detailed, extremely detailed, absurdres, highres, delicate face, highly detailed eyes, intricate iris, multiple eye highlights, glossy hair, individual hair strands, fine lineart, soft painterly gradients, backlighting, volumetric lighting, dappled sunlight, leaf shadows, rim light, lens flare, rainbow flare, sparkling particles, floating light dots, translucent glass, water droplets, refraction, caustics, subsurface scattering, high-key lighting, cyan and white color grading, pastel accents, soft contrast, foreground foliage, depth of field, bokeh, cinematic composition

---

## Midjourney风格码｜友谊万岁·青春赞歌（--profile rltlvol gq831zn）

> 模型：Midjourney（Style Profile 风格码，非完整画面描述）
> 用途：青春少女友谊主题插画；风格码可挂在任意画面描述后统一画风。
> 来源：小黑盒「友谊万岁|青春赞歌」 https://www.xiaoheihe.cn/app/bbs/link/acbd72d290d1
> 备注：作者说明「更多风格放在最后的图中」，帖内末图为 Miku AI 灵感库画廊截图，无可复制的提示词文字；正文原样保留。

少女时代的友谊是渴望白头偕老的存在
用的Midjourney生成，关键提示词--profile rltlvol gq831zn
更多风格放在最后的图中啦~

---

## 风格码合集｜--profile 个人风格（10 组）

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

---

## 风格码合集｜--sref 风格参考（Color 分类 30 组）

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

---

## 风格码｜--sref 2678648359（用户提供 · 单码）

> 模型：Midjourney｜`--sref` 风格参考码（**不是** `--profile` / `--p` 个人风格码，两套参数名不可混用）
> 用途：单码风格参考，与本次《女神异闻录5》总攻击定格版式配套使用；主要作用是把画面压成一套平面印刷感 + 高反差色块的调子。
> 用法：`<主体描述> --sref 2678648359 --sw 100 --ar 16:9`；风格强度用 `--sw`（0–1000，默认 100）调，想更淡就降到 50–70，想更狠就 150–200。
> 版本依赖：同一码在不同 MJ 版本间会漂移；v6 时代的码在 v7 下建议加 `--v 6.1` 复现，出图再微调 `--sw`。
> ⚠ 状态：用户提供，只有码值、无官方风格名，**未做多版本对照验证**；本条的「风格描述」是按配套版式推断的用途说明，不是官方定义，实际出图后可按观感修订。

--sref 2678648359

---

## MJ349-05 超现实装饰插画 / 心理隐喻（@congfuzi）

> 模型：Midjourney｜`--ar 3:4 --profile jmnecqo --v 8.2`
> 用途：**极简到只给一个词**的极端案例——正文只有一个心理学术语 `MYSOPHOBIA`（恐污症），画面全部交给模型与风格码。
> 手法：这类「概念词 + 风格码」的玩法依赖 `--profile` 把调性钉住，没有风格码基本会跑偏；适合探索，不适合控图。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
MYSOPHOBIA --ar 3:4 --profile jmnecqo --v 8.2

【中文对照】
恐污症。

---

## MJ349-14 偶形动画角色 / 人类幼崽（@Jerry Jobe）

> 模型：Midjourney｜`--ar 4:5 --profile z55nlsg --hd --v 8.2`
> 用途：极短句范例——一句「睁大眼睛的惊讶中国女孩，2 岁，坐在购物车，纯色背景」，其余全部交给风格码。
> 手法：短到只剩主体 + 年龄 + 动作 + 背景四要素；`--profile` 决定成片质感。
> ⚠ 涉及未成年人形象：本条仅作语料记录。二次生成与商用须取得监护人授权，且不得用于任何不当用途。
> 来源：微信公众号 AIArtWorks《MJ精选第349期》（2026-11-19），正文原样保留，不翻译不改写；【中文对照】为原文自带译文。

【提示词原文】
Surprised Chinese girl with wide eyes, 2, sitting in shopping cart, plain background --ar 4:5 --profile z55nlsg --hd --v 8.2

【中文对照】
睁大眼睛、神情惊讶的中国女孩，2 岁，坐在购物车里，纯色背景。

---

## AI提示词逆向工程师（图生提示词）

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

---
