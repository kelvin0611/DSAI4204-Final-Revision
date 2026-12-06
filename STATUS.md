# DSAI4204 Final 溫習網站 — STATUS

> 新對話開工時：先讀呢個檔，跟「下一步」繼續。每完成一頁就更新。
> 做法跟 Kelvin 嘅溫習網站模板（同 COMP3211／DSAI4205 一樣）：9 節、廣東話 + 英文術語、考試答案用英文、
> slide／原卷截圖預設收起、point form、🔑 + 英文答案 + 評分重點、MC 詳細解釋、SVG 圖、KaTeX、淺色主題、390／820px 唔爆版。

_最後更新：2026-12-06（index + 8 頁全部完成）_

## 考試資料（❓ = 未確認）
- 科目：DSAI4204 Data Mining & Data Warehousing（前身 COMP4433），Dr Korris CHUNG
- 考試日期：❓（Kelvin 未講；2025 係 13 Dec 12:30–14:30，2024 係 6 Dec，2023 係 16 Dec）
- 形式（由真卷推斷）：2 hours，100 marks，Answer ALL，standard calculator
  - Section A [20]：2023–25 發佈嘅卷全部抽走；2025 寫「14 questions」→ A 大概 10 題（推斷）。最似期中 Part A multi-select（+1／−1，最低 0）
  - Section B [80]：4 條 × 20 分
  - Cheat sheet：2024 三張 A4、2025 兩張 A4、2022 open book；2026 ❓（先照 2025）
- 範圍：Revision class (5 Dec 2026) 列嘅 major topics。**Kelvin 確認唔做 Web Mining、Outlier Detection、L1 Intro。**

## 逐份卷
| 年 | Q | 分 | 內容 | 頁 |
|---|---|---|---|---|
| 2022 | Q1a | 12 | non-seq ARM 股價 strong rules（25%／50%）、max itemset size、Apriori max DB scans | P1 |
| 2022 | Q1b | 13 | seq ARM 投資者 | P2 ✅ |
| 2022 | Q2 | 20 | DT root（info gain, 3 classes）、classify、用 strong rules 分類 | P3 |
| 2022 | Q3 | 20 | 1000 隻股 time series：clustering／classification 要唔要 normalize、features、split | P7（+P5） |
| 2022 | Q4 | 20 | DBSCAN 12 點：MinPts／eps 範圍、點揀參數、varying density | P6 |
| 2022 | Q5 | 15 | DW：data cleaning、3D cube、roll-up／drill-down、enquiry | P8 |
| 2023 | B1 | 20 | seq ARM 旅客 | P2 ✅ |
| 2023 | B2 | 20 | Naive Bayes 社交網絡 + missing values | P4 |
| 2023 | B3 | 20 | DBSCAN on graph dissimilarity matrix（開放題） | P6 |
| 2023 | B4 | 20 | class-conditional mean/mode、equi-depth bin means、醫療 cube、roll-up/drill-down | P7 + P8 |
| 2024 | B1 | 20 | seq ARM 旅客 | P2 ✅ |
| 2024 | B2 | 20 | DT ID3 心臟病 3-class + missing values | P3 |
| 2024 | B3 | 20 | DBSCAN e=1.9 MinPts=4 | P6 |
| 2024 | B4 | 20 | equi-width／equi-depth binning、網購 star schema、queries、OLAP from apex | P7 + P8 |
| 2025 | B1 | 20 | seq ARM smart city | P2 ✅（完整示範） |
| 2025 | B2 | 20 | regression tree split A／B + kNN k=1 | P3 + P4 |
| 2025 | B3 | 20 | k-means init 10 & 12、k=14、DBSCAN core/border/noise 等 | P5 + P6 |
| 2025 | B4 | 20 | GPS bin means、min-max、taxi star schema、OLAP | P7 + P8 |
| 期中 2026 | A1 A2 A4 / A3 / A5 | 35 | multi-select | P1 / P2 ✅ / P3 |
| 期中 2026 | B1 / B2 / B3 | 20/25/20 | non-seq ARM + lift / seq ARM / DT ID3 | P1 / P2 ✅ / P3 |

## 出題習慣
- 固定次序（2023–25）：B1 Seq ARM → B2 Classification → B3 Clustering（DBSCAN）→ B4 Preprocessing + DW
- Seq ARM 年年同一套：largest itemset／longest sequence、frequent 2-seq、數 k-sequences、transformation、rule support/conf
- DBSCAN 格仔圖重用（2024 12 點 → 2025 加 13、14）
- Classification 輪流：DT（2022、2024、期中）→ NB（2023）→ regression tree + kNN（2025）；成日加 missing value
- 老師會將 final 舊題放入期中

## 缺頁／冇答案
- 2023–25 Section A 冇發佈；final 真卷冇官方答案（按 lecture 寫並用 code 核對）
- Quiz PDF 題目係圖片（有老師解釋），做嗰頁時要睇圖

## 分頁（Kelvin 已確認 2026-12-05：index + 8 頁）
| 頁 | 內容 | 狀態 |
|---|---|---|
| final/index.html | 總覽、格式圖、逐卷比較、預測、模擬卷、跨課 MC、必背、易錯 | ✅ 2026-12-05：格式、進度、8 頁導覽、2022–25 對照、預測、Mock Section A（10 multi-select）＋ Section B（4 × 20，有答案）、cheat sheet 必抄、易錯 |
| final/P1-arm.html | L2 + L2b | ✅ 2026-12-05：9 概念卡、2 SVG、2022 Q1(a) 完整示範、期中 B1/A1/A2/A4、T1、Quiz 0/1、5 drill、3 填充、15 MC、41 截圖 |
| final/P2-seqarm.html | L3 | ✅ 2026-12-05：14 概念卡、6 SVG、2025 B1 完整示範、2024/2023/2022/期中/T2/Quiz 2 全答、5 drill、3 填充表、16 MC（4 條 multi-select）、5 短答、11 FAQ、43 張截圖；check_shots ALL OK、390/820/1280 冇 overflow、KaTeX 0 error |
| final/P3-tree.html | L4（DT ID3、regression tree SDR） | ✅ 2026-12-05：43 截圖 |
| final/P4-nb-knn-ens.html | L4b（NB、kNN、ensemble） | ✅ 2026-12-05：10 概念卡、3 SVG、2023 B2 完整示範、2025 B2(e)、T4、5 drill、3 填充、16 MC、45 截圖 |
| final/P5-kmeans-hier.html | L6 | ✅ 2026-12-05：12 概念卡、3 SVG、2025 B3(a)(b) 完整示範、T5、Quiz 4、5 drill、3 填充、15 MC、43 截圖 |
| final/P6-dbscan.html | L7 | ✅ 2026-12-05：34 截圖 |
| final/P7-preprocess.html | L5 + DataPreprocessing | ✅ 2026-12-05：69 截圖 |
| final/P8-dw.html | DW1 + DW2 | ✅ 2026-12-05：80 截圖 |

## 點樣做一頁（工具）
- Slide／原卷 JPG：`DSAI4204 Data mining/_revision/slides_jpg/<KEY>/p<n>.jpg`（repo 外面，1280px）
  - KEY：L1 L2 L2b L3 L4 L4b L5 L6 L7、DP（DataPreprocessing）、DW1 DW2、RC（Revision Class）、FDW FDWA FDP FDPA、T1–T6 + T1A–T6A、PP22–PP25、MX MY（期中）、Q0–Q5
- 內容：`final/_src/parts/<page>.html`；截圖：`shots/notes_<X>.txt`（`KEY|頁|標題` + 2–4 行 point）+ `shots/map_<X>.json`，
  `python3 shots/ins_shots.py parts/<page> shots/notes_<X>.txt shots/map_<X>.json`
- Build：`cd final/_src && python3 build.py <page>`（寫 final/<page> + 只 copy 用到嘅圖去 final/img/）
- Check：`python3 check_shots.py <page>`；`python3 check_page.py <page>`（要 playwright + /opt/npm-tools katex，喺 cloud container 跑）
- MC JSON 欄位：t, s, o, a（int 或 list = multi-select）, why, ox[], kw, trap, long
- 注意：device_stage_files 唔肯 stage device 新寫嘅檔（hardlinked）→ 要睇圖就 stage 原 PDF 喺 container 渲染；寫 parts 喺 container，commit 返 device 再喺 device 跑 build.py
- 計數題答案：Python 核對（P2 用咗 seqarm.py 邏輯：containment、litemsets、transform、k-sequence count）

## 下一步
1. 全部頁已完成（每頁 check_shots ALL OK、390/820/1280 冇 overflow）
2. 考試日期／cheat sheet 張數知道就更新上面同 index
3. Kelvin 溫習時有錯漏或想加題就喺對應 parts 改，再 build
4. 清理：`DSAI4204 Data mining/_revision/_tmp/`（暫存圖同 update zip）可以刪
