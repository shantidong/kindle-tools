# Kindle 7 (KT2) · 固件 5.12.2.2 · WatchThis 越狱操作清单

> 越狱包已验证：`watchthis-jailbreak-r03.zip`，MD5 `d73a76dab7824840972ad51f377dede1`（官方一致）
> 设备：Kindle 7 / 型号 499 / KT2 · 固件 5.12.2.2
> **全程保持飞行模式，不要连 WiFi**，防止固件被更新（5.14.3 修复了漏洞，升上去就永久失效）

---

## 分工说明

- **蓝色步骤 = 你在 Kindle 屏幕上操作**
- **绿色步骤 = 我在电脑上放文件，做完叫我**

---

## 阶段一：恢复出厂 + 进入演示模式（你操作）

- [ ] **1. 备份确认**：`documents` 里的 93 个文件已确认不需要保留。恢复出厂会清空全部数据。
- [ ] **2. 恢复出厂**：设置 → 设备选项 → 重置 / Reset
- [ ] **3. 语言必须选 `English (United Kingdom)`**（即 en_GB，漏洞硬性要求，选错直接失败）
- [ ] **4. 跳过 WiFi 设置**：出现网络设置时点 Set up later / 跳过
- [ ] **5. 跳过功能引导**，进入主界面
- [ ] **6. 搜索栏输入 `;enter_demo`** 并回车
- [ ] **7. 重启设备**：设置 → 设备选项 → Restart（或长按电源键重启）

## 阶段二：演示模式初始化 + 秘密手势（你操作）

- [ ] **8. 重启后出现 "Register This Demo"** → 弹出 WiFi 时点 X 跳过
- [ ] **9. 注册表单** → 随便输入字符 → CONTINUE
- [ ] **10. "Fetching available demo types"** → 点 Skip → 选 **standard**
- [ ] **11. "Demo Mode: Add Content"** → 直接点 **Done**
  - ⚠️ 这一步**不要**放越狱文件，只是让演示模式初始化完成
- [ ] **12. 进入屏保后点一下屏幕** → 出现 "CONFIGURE DEVICE" 错误提示
- [ ] **13. 秘密手势**（最关键，可能要试多次）：**双指轻点屏幕右下角**，紧接着**单指从右向左水平滑动一段距离**
- [ ] **14. 搜索栏输入 `;demo`** 回车 → 进入演示菜单
- [ ] **15. 点 "Sideload Content"** → 进入 "Demo Mode: Add Content" 界面

## 阶段三：放越狱文件（我操作）

- [ ] **16. 保持在第 15 步的 Add Content 界面，把 Kindle 插上 USB**
- [ ] **17. 告诉我"插好了"**，我会把以下文件放进 Kindle：
  - `G:\.demo\KT2-5.12.2.2.zip`
  - `G:\.demo\demo.json`
  - `G:\.demo\goodreads\`（空文件夹）
- [ ] **18. 等我确认放完**，先在电脑上安全弹出 Kindle 磁盘

## 阶段四：执行越狱（你操作）

- [ ] **19. 在 Add Content 界面点 "Done"**（脚本静默安装，屏幕可能没反应属正常）
- [ ] **20. 点 "Exit" 退出演示菜单**
- [ ] **21. Kindle 7 特殊步骤**：点底部**商店购物车图标** → 设备重启
- [ ] **22. 重启时越狱脚本自动运行**，屏幕上会滚出 `watchthis jailbreak by katadelos` 等日志字样
- [ ] **23. 看到 "Finished installing jailbreak!" 即越狱成功**

## 阶段五：安装 hotfix（分工）

- [ ] **24. 重启后又进演示模式**（再做一次秘密手势），搜索栏输入 `;uzb` 回车
- [ ] **25. 插上 USB，告诉我**，我把 `Update_hotfix_watchthis_custom.bin` 放到 Kindle 根目录 `G:\`
- [ ] **26. 安全弹出磁盘**，搜索栏输入 `;dsts` 进设置
- [ ] **27. 设置 → Device Options → Update Your Kindle → OK**
- [ ] **28. 自动重启，退出演示模式、重建应用注册表、清理越狱临时文件 → 全部完成**
- [ ] **29.（可选）切回中文**：设置 → Language & Dictionaries → Language → 简体中文 → 两次 OK

---

## 故障处理

| 症状 | 处理 |
|---|---|
| 秘密手势过不去 | 多试几次，双指点右下角后立即左滑；确认已出现 CONFIGURE DEVICE 错误提示 |
| 点 Done 后报 application error | 长按电源键硬重启，重进 `;demo` → Sideload Content → Done（**这次不插 USB**） |
| 中途彻底乱了 | `;uzb` 开 USB → 根目录建空文件 `DO_FACTORY_RESTORE` → 重启，从阶段一重来 |
| 不确定是否越狱成功 | USB 连电脑看根目录有没有 `watchthis_log.txt`，打开看最后一行是否 `Finished installing jailbreak!` |

## 越狱成功后

- OTA 更新已被 hotfix + 开发者标志屏蔽，但仍建议保持飞行模式
- 装 KOReader / 插件：用之前那个 `原生系统越狱增强包.7z`（KUAL、MRInstaller 等）
- 官方原文：https://bookfere.com/post/970.html
