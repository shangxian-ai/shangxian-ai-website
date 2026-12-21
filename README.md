# 尚贤智能体 — 宣传站（静态）

面向全球老师的免费教学智能体宣传站。纯静态、无后端、无外部依赖，可直接双击 `index.html` 本地预览。

## 文件

| 文件 | 内容 |
|---|---|
| `index.html` | 落地页：hero（主标题「免费的教学智能体」+ 右侧插画 `assets/shangxian-hero.png`）→ 三个场景（备课 / 批改评语 / 教务杂活）→ 免费怎么算 → 为什么 → 四件可核对的事 → CTA |
| `guide.html` | 使用教程：打开入口 → 说清三件事 → 解决 Token（BYOK / 申请试用额度）→ 四条常识 |
| `transparency.html` | 承诺（页面标题「我们的承诺」）：不做什么、钱从哪来、花到哪去、季度账本表（首期待发布）、赞助方式 |
| `about.html` | FAQ（页面标题「常见问题」）：7 条问答在最前，其后是主体信息（澳门尚贤智启科技有限公司）、是什么、为什么免费、联系方式（地址 / 邮箱 / 小红书 / TikTok） |
| `assets/shangxian-hero-en.png` · `.webp` | hero 插画（默认使用）：1200×900，webp 48KB（主图）+ png 763KB（回退）。旧的中文标注版 `shangxian-hero.png/.webp` 仍留在目录里，未被引用 |
| `assets/style.css` | 全站样式（参考 quseit-cn-website：冷调浅蓝中性色 + 宋体标题/无衬线正文 + 1px 线框 + 小圆角；主色保留深蓝 `#0F1C3F`） |
| `assets/site.js` | `SX_CONFIG` + 三语词典 + 语言切换运行时（含 `data-i18n-alt` 图片 alt 三语） |
| `scripts/build.py` | 生成 HTML 与 site.js 的构建脚本（文案都在这里改，繁体用 opencc 自动转） |

## 导航

首页（`index.html`）· 教程（`guide.html`）· FAQ（`about.html`）· 关于（外链 https://corp.shangxian.ai/ ，新窗口打开）。顶部导航、移动端菜单与页脚三处保持一致。

## 上线前要填（`assets/site.js` 顶部 `window.SX_CONFIG`）

```js
window.SX_CONFIG = {
  productUrl: "https://enterprise.quseit.com/",  // 已填
  applyFormUrl: "",   // TODO: Google Form 申请表单链接（唯一待填项）
  contactEmail: "ceo@shangxian.ai",                 // 已填（来自 shangxian-website）
  address: "澳门氹仔明德大马路澳门大学聚贤楼1楼1010室（澳门大学创新创业中心入驻公司）"  // 已填
};
```
留空时：页面上显示「（待填）」，申请/写信按钮置灰不可点（`.is-todo`）。填好后自动生效，不需要改 HTML。

## 语言

- 三语：English（默认）、简体中文、繁體中文。
- 默认 English；用户手动选择后写入 `localStorage('sx-lang')`（不再按浏览器语言自动切换）。静态 HTML 文本仍是简中，JS 载入后按当前语言切换。
- 可用 `?lang=zh-Hant` / `?lang=en` / `?lang=zh-Hans` 指定（方便分享与验收）。
- 改文案：改 `scripts/build.py` 里的 `T` 字典（每项 `(简体, English)`，繁体自动转）→ 跑 `python scripts/build.py`。

## 部署

纯静态文件，扔到任何静态托管即可（GitHub Pages / Cloudflare Pages / 对象存储 + CDN）。
- 服务器放在**港澳/海外**（香港、新加坡等）不需要 ICP 备案；
- 若用**内地服务器**，需要境内注册主体做 ICP 备案 —— 澳门公司不能直接备案。

## 本轮定下的设计前提（grill-me 共识）

- 成功标准：信任优先（不设硬指标）｜产品：已可公开使用（入口见 config）
- 滩头：港澳老师（面向全球）｜主体：澳门尚贤智启科技有限公司
- 免费模型：应用免费；Token = 自带 API Key（BYOK）或申请赞助池代付（先给试用额度，用完转 BYOK）
- 网站 ↔ 产品：宣传站 + 按钮跳转到产品入口（不内嵌）
- 结构：单页 + 3 个二级页（教程 / 透明与账本 / 关于与 FAQ）｜CTA：主「免费开始使用」+ 辅「看看怎么用」
- 三语全站｜只公开公司主体信息（不写个人）｜申请走 Google Form（3A）
- 无用户、无演示素材 → 不放任何证言/数字（4C）
- 捐助口径：对外只写「企业赞助 / 个人定向捐赠」，不称「募捐」；账本按季度公开（首期报告待发布）
