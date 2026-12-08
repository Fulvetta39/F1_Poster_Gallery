# F1 Poster Gallery · 大奖赛海报馆

经典 F1 大奖赛的极简海报：每场一张，场上任何一位车手都能做成海报主角。

在线浏览：https://fulvetta39.github.io/F1_Poster_Gallery/

- 43 场比赛，1988–2026
- 12 种版式：经典、速度、竖排、叠印、车手名、车号、名次线、成绩榜、生涯、队友、赛季、领奖台
- 18 种配色，可加署名，导出 2700×3819 PNG 或 SVG

## 目录

- `index.html`：生成好的网页，GitHub Pages 直接发布这个文件
- `src/template.html`：网页源码（数据和字体用占位符）
- `data/`：比赛成绩 `results.json`、赛道轮廓 `tracks.json`、字体 Archivo
- `tools/build.py`：把模板和数据合成 `index.html`
- `tools/extract.py`、`tools/tracks.py`：从 F1DB CSV 和 f1-circuits GeoJSON 生成数据

改完 `src/template.html` 后运行 `python3 tools/build.py`。

## 数据与授权

- 比赛成绩：[F1DB](https://github.com/f1db/f1db)，CC BY 4.0
- 赛道轮廓：[bacinger/f1-circuits](https://github.com/bacinger/f1-circuits)，MIT。轮廓为各赛道现行布局，与部分年份的实际布局略有出入
- 字体：海报用 [Archivo](https://fonts.google.com/specimen/Archivo)，标题用 [Saira](https://fonts.google.com/specimen/Saira)（从 Google Fonts 加载），均为 SIL Open Font License 1.1
- 非官方作品，与 Formula 1 及各车队无关联。F1、FORMULA 1 等是 Formula One Licensing B.V. 的商标
