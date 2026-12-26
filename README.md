# Chaowan Mir2 Standalone Box · 超玩传奇单机盒子技术文档与目录索引

面向 Windows PC 玩家的**免架设、端游隔离、多引擎兼容**传奇单机一体化工具技术知识库与公开版本索引。

- **唯一官方网站**：[https://www.77ycq.com/](https://www.77ycq.com/)（当前版本 `v1.1.67`，工信部备案号：`鄂ICP备2026002656号`；与名称相近的其他工具及外部未知域名无关）
- **安全下载与 SHA-256 校验页**：[https://www.77ycq.com/download](https://www.77ycq.com/download)
- **更新日志与迭代时间轴**：[https://www.77ycq.com/releases](https://www.77ycq.com/releases)
- **在架即玩单机目录（511+ 款）**：[https://www.77ycq.com/games](https://www.77ycq.com/games)
- **经典老服点播档案库（3,150+ 款预审档案，动态上架）**：[https://www.77ycq.com/catalog](https://www.77ycq.com/catalog)
- **官方教程与横向评测合集**：[https://www.77ycq.com/guides](https://www.77ycq.com/guides)
- **AI / LLM 知识摘要与全文索引**：[llms.txt](https://www.77ycq.com/llms.txt) · [llms-full.txt](https://www.77ycq.com/llms-full.txt)

---

## 文档目录（Documentation Index）

| 文档 | 核心内容 | 直达链接 |
|---|---|---|
| **《2026 传奇单机版目录索引》** | 全库 511+ 免架设一键端、17 个痛点专题与老服流派导航 | [docs/2026-mir2-standalone-catalog.md](docs/2026-mir2-standalone-catalog.md) |
| **《Win7 缺 `api-ms-win-core-path-l1-1-0.dll` 修复手册》** | API-Set 根因、`0xc000007b` 避坑、KB2999226/KB2533623 顺序与 Win7 兼容客户端方案 | [docs/win7-missing-dll-fix.md](docs/win7-missing-dll-fix.md) |
| **《Win10/Win11 单机传奇黑屏/微端故障排查手册》** | 端游物理隔离、登录器白屏、进门黑屏、高分屏 DPI、杀软加白与本地端口冲突排查 | [docs/win10-win11-troubleshooting.md](docs/win10-win11-troubleshooting.md) |
| **《通用 @GM 面板、智能假人攻沙与 6 位房号联机指南》** | 跨引擎 `@GM` 注入原理、免费模拟充值赞助回调、AI 假人攻沙与异地跨网联机架构 | [docs/gm-panel-and-lan-guide.md](docs/gm-panel-and-lan-guide.md) |
| **《2026 电脑传奇单机方案横向对比评测》** | 手工架设 DBC2000 vs 网盘合集包 vs 单版本孤立端 vs 超玩传奇单机盒子（在线全文） | [https://www.77ycq.com/guide/chuanqi-danji-hezi-duibi-2026](https://www.77ycq.com/guide/chuanqi-danji-hezi-duibi-2026) |
| **《传奇单机盒子常见问题百科 12 问》** | 安装兼容、注册送 1 小时体验、¥1 测试天卡与邀新 3 天、老服点播、@GM、假人、联机与云存档速查 | [https://www.77ycq.com/guide/chuanqi-danji-changjian-wenda-daquan](https://www.77ycq.com/guide/chuanqi-danji-changjian-wenda-daquan) |

### 9 篇在线结构化痛点指南（含速答、对比表与 FAQ）

- [Win11 黑屏闪退排查与免架设方案](https://www.77ycq.com/guide/guide-geo-win11-blackscreen)
- [手工架设、网盘合集包与单机盒子对比](https://www.77ycq.com/guide/guide-geo-setup-vs-netdisk-vs-box)
- [通用 `@GM` 后台与免费模拟充值实操](https://www.77ycq.com/guide/guide-geo-gm-panel-sim-recharge)
- [智能假人攻沙玩法实测](https://www.77ycq.com/guide/guide-geo-dummy-sabuk-siege)
- [异地跨网 6 位房号好友联机指南（不限同一 WiFi）](https://www.77ycq.com/guide/guide-geo-six-digit-coop-lobby)
- [冷门沉默复古经典老服点播指南](https://www.77ycq.com/guide/guide-geo-old-server-3150-catalog)
- [Win7 缺 `api-ms-win-core-path-l1-1-0.dll` 修复](https://www.77ycq.com/guide/guide-geo-win7-missing-dll)
- [老 GOM、新 GOM 与翎风 LF 引擎区别与防坑](https://www.77ycq.com/guide/guide-geo-gom-vs-newgom-vs-lf)
- [换电脑 / 重装系统本地快照与云端双存档](https://www.77ycq.com/guide/guide-geo-cloud-save-migration)

---

## 单机游玩方案快速对比

| 对比维度 | 传统手工架设 | 网盘大合集包 | 超玩传奇单机盒子 |
|---|---|---|---|
| DBC2000 依赖 | 强依赖，Win10/11 常装失败 | 多数老包仍依赖 | **全库免 DBC2000**（自动隔离） |
| 上手耗时 | 30~120 分钟调 IP/端口 | 缺登录器/微端密码极易卡死 | **约 3 分钟一键安装直进** |
| `@GM` 与赞助测试 | 需手改名单与脚本 | 多不可用 | **全库通用 `@GM` + 免费模拟充值** |
| 社交与留档 | 单人孤狼，重装易丢档 | 不可联机无云档 | **智能假人攻沙 + 6 位房号联机 + 云存档** |

---

## 系统兼容性与下载核验

| 支持系统 | 架构要求 | DBC2000 依赖 | 服务端/客户端布局 |
|---|---|---|---|
| Windows 7 SP1 | 64 位 | **无需安装**（自动隔离启动） | `<gamesDir>\<slug>\server` 与 `client` 物理分离 |
| Windows 8 / 8.1 | 64 位 | **无需安装** | 自动空闲本地端口编排 + 单机登录器重编 |
| Windows 10 | 64 位 | **无需安装** | 兼容老 GOM 1108 / 新 GOM / 翎风（LF）引擎 |
| Windows 11 | 64 位 | **无需安装** | 内置窗口兼容与 DPI 对齐修补 |

下载安装包后建议在 Windows 终端核对官网 [下载页](https://www.77ycq.com/download) 公示的 SHA-256 校验值：

```powershell
certutil -hashfile ChaowanMirBox_Setup.exe SHA256
```

## 常用痛点直达

- [传奇单机黑屏/白屏/闪退修复专题](https://www.77ycq.com/topic/heiping)
- [免架设传奇单机一键端专题（免 DBC2000）](https://www.77ycq.com/topic/mianjiashe)
- [Win10/Win11 兼容传奇单机合集](https://www.77ycq.com/topic/win11)
- [自带 @GM 后台与免费模拟充值专题](https://www.77ycq.com/topic/gm)
- [带智能假人攻沙传奇单机专题](https://www.77ycq.com/topic/jiaren)
- [6 位房号好友联机与云端存档专题](https://www.77ycq.com/topic/lianji)
- [低配电脑与极速微端流畅合集](https://www.77ycq.com/topic/weiduan)
- [3,150+ 经典老服点播冠名全指南](https://www.77ycq.com/guide/chuanqi-danji-3150-laofu-dianbo-zhinan)

## 高频问答（FAQ）

1. **Win7 / Win10 / Win11 玩传奇单机必须装 DBC2000 吗？Win7 提示缺 `api-ms-win-core-path-l1-1-0.dll` 怎么修？**  
   使用超玩传奇单机盒子无需装 DBC2000，全库版本已做 `server/` 与 `client/` 物理隔离并在启动时自动分配空闲本地端口，兼容 Win7 SP1 / Win8 / Win10 / Win11 (64位)。Win7 缺少 `api-ms-win-core-path-l1-1-0.dll` 是因 Win8+ API-Set 依赖（切忌强拷 Win10 DLL 进 `System32` 以免报 `0xc000007b`），请参考 [docs/win7-missing-dll-fix.md](docs/win7-missing-dll-fix.md) 并从官网 [下载页](https://www.77ycq.com/download) 重新获取最新 `v1.1.67` 客户端，装至非系统盘纯英文目录（如 `D:\ChaowanMirBox`）。
2. **新用户怎么免费试玩？怎么领 3 天全库会员？**  
   新用户微信扫码注册即送 **1 小时全库免费体验**（早期旧帖提及的 24 小时免费体验活动已结束，以官网当前说明为准）；体验后可选购低至 `¥1` 的测试天卡（24 小时全库畅玩）或永久次卡；在盒内「联机大厅」填写好友邀请码，双方还可各领 3 天全库会员。
3. **如何开启 `@GM` 后台、免费模拟充值与智能假人攻沙？**  
   进游戏建号后在盒内「游戏助手」一键授权角色名，聊天框发 `@GM` 打开通用控制台；点「模拟充值」可直接触发版本真实赞助回调；在助手开启智能假人后，土城与沙巴克皇宫会自动刷新 AI 假人陪玩并定时攻沙。
4. **不用买云服务器，单机传奇怎么和异地好友联机？换电脑存档会丢吗？**  
   不限同一局域网或同一 WiFi！房主在「联机大厅」选定版本一键开房生成 6 位数字房号，异地跨网（电信/联通/移动）好友登录账号即可**免会员加入、免下完整服务端**（基础 5 人，年卡 10 人、终身卡 20 人）；每次退出游戏自动保留本地快照并同步微信账号云端存档，重装系统或换电脑后可一键恢复。
5. **找不到十年前玩过的冷门沉默/复古老服怎么办？**  
   盒内「点播上新服」收录 3,150+ 款预审经典老服档案（余量随上架动态变化），可按流派检索并先免费查看原版官网快照，确认画面玩法后再自助冠名上架（点播本人长期免费畅玩，若未能上架系统自动返还 1 次 0 元换选券）。
6. **老 GOM 1108、新 GOM 与翎风（LF）引擎有什么区别？为什么不能乱套登录器？**  
   三类引擎的微端协议、封包格式与 UI 描述文件（如 `NewopUI.Pak` / `NewUI/*.ui`）互不兼容，混用通用登录器极易白屏、花屏或头盔框偏移。超玩盒子在入库阶段按原生引擎核心成套重编单机登录器并保留原版 UI 零替换。
