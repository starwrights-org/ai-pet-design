# Pet 表情/动作集 v1（清新日系 C）

沿用 Pet v2 的身体、耳朵、蝴蝶结与配色（柔粉 #FFE4E1 / 薄荷 #98D8C8 / 米白 #FFF5EE），12 个情绪覆盖：纠结、忍住、忍住了（结果）、得意、犯懒，以及呼吸、开心、熬夜、舒服、求夸、破功。

| # | 中文 | English | 文件 | 用途 |
|---|------|---------|------|------|
| 01 | 纠结 | Torn | `svg/pet-01-torn.svg` | 冲动时刻：点「我想喝」后的待机 / 短视频开头 3 秒纠结 |
| 02 | 想喝 | Craving | `svg/pet-02-craving.svg` | 冲动出现：饮料弹出时 Pet 的反应 |
| 03 | 忍住 | Holding on | `svg/pet-03-resist.svg` | 深呼吸 60 秒倒计时中 / 短视频「忍住」高潮镜头 |
| 04 | 得意 | Smug | `svg/pet-04-smug.svg` | 「忍住了」结算页 / 庄园多开一朵花 / 「夸我」文案配图 |
| 05 | 犯懒 | Lazy | `svg/pet-05-lazy.svg` | 久坐提醒 / 今天没走够步数 / Threads 吐槽图「今天不想动」 |
| 06 | 深呼吸 | Deep breath | `svg/pet-06-breathe.svg` | 呼吸动画主角（吸气放大、停顿、呼气缩小，循环 6 秒）/ 冥想计时页 |
| 07 | 开心 | Cheer | `svg/pet-07-cheer.svg` | 步数达标 / 睡眠拿满 / 里程碑弹窗 |
| 08 | 熬夜困 | Up too late | `svg/pet-08-sleepy.svg` | 夜间提醒「该睡了」/ 睡眠不足时的 Pet 状态 / 熬夜吐槽 |
| 09 | 求夸 | Praise me | `svg/pet-09-praise-me.svg` | Threads「今天忍住了，夸我」/ 分享卡角落 / 提示用户记录 |
| 10 | 破功 | Oops, it's ok | `svg/pet-10-oops.svg` | 「还是喝了」反馈页（不惩罚，配文：没关系）/ 自嘲类短视频 |
| 11 | 忍住了 | Resisted it | `svg/pet-11-resisted.svg` | 冲动过去后的放松 / 「渴望像浪一样会过去」收尾镜头 / 紧接 03 忍住 之后 |
| 12 | 舒服 | Cozy | `svg/pet-12-cozy.svg` | 睡前放松 / 睡眠达标结算 / Threads 夜间「今天也不错」 |

## 与 Echo 人设文档的对应
| Echo 清单 | 本集编号 |
|---|---|
| tempted | 02 想喝 |
| torn | 01 纠结 |
| holding on | 03 忍住 |
| resisted | 11 忍住了 |
| lazy | 05 犯懒 |
| sleepy | 08 熬夜困 |
| proud | 04 得意 |
| oops I did it anyway | 10 破功 |
| cozy | 12 舒服 |
| celebrating | 07 开心 |
| （额外）| 06 深呼吸、09 求夸 |

## 文件
- `svg/pet-XX-*.svg`：带循环小动作（SMIL，浏览器/WebView 可直接播放）
- `svg/pet-XX-*-static.svg`：静态版
- `png/pet-XX-*.png`：512×512 透明底，短视频剪辑/表情包用
- `pet-expressions-sheet.png`：总览图
- `gen.py`：生成脚本，改颜色/表情部件后重跑即可

## 合规
- 饮料道具为通用奶茶杯，无任何品牌元素，对应「不点名品牌」红线。
- 无体型/体重相关表达，不暗示减重或治疗效果。

## 状态
- 画风按 C 制作。如果陆老板最终选 B，需要重画描边版；Pet 的情绪设计、命名和用途可直接复用。
- 这是矢量程序化 v1，用来锁定表情清单和使用场景；正式动画（逐帧/Lottie）等画风确认后再做。
