# 技能目录

机器可读目录为 [catalog.json](../catalog.json)。每行是独立可安装的完整技能目录，分类用于导航。

| 分类 | Skill | 当前版本 | 说明 |
|---|---|---|---|
| 外脑核心 | [my-exobrain](../skills/my-exobrain/SKILL.md) | 0.3.0 | 初始化、记录、找回、入口防膨胀、纠错与方法固化 |
| 外脑核心 | [exobrain-intake](../skills/exobrain-intake/SKILL.md) | 0.1.0 | 外部文章、语音会议转录与复盘的三管线过滤沉淀 |
| 名人方法论 | [exobrain-council](../skills/exobrain-council/SKILL.md) | 0.3.0 | 24 位人物、七个职能团，可指定单个人物 |
| 日常工具 → 账号安全 → Claude | [claude-account-safety](../skills/claude-account-safety/SKILL.md) | 1.1.0 | 账号保护、异常分诊与官方申诉 |

安装单个模块：`python3 scripts/install.py --target codex --skill <Skill名称>`。Codex 使用 `~/.codex/skills` 时传 `--target codex-home`，Claude Code 传 `--target claude`。一次安装全部模块加 `--all`。默认省略 `--skill` 时只安装 `my-exobrain`。

不要求先安装核心才能用其他模块。已有外脑继续使用原结构，实际资料只保存在用户获准的个人目录。

## 同系列独立开源仓库

| 场景 | 仓库 | 说明 |
|---|---|---|
| 单团队共用知识库 | [team-knowledge-base](https://github.com/zengziyu1312007-rgb/team-knowledge-base) | 共用同一阅读范围的团队手册、会议、口径归档与带出处问答 |
| 多部门分权企业外脑 | [enterprise-knowledge-base](https://github.com/zengziyu1312007-rgb/enterprise-knowledge-base) | 多部门与跨项目分权矩阵、口径差异并列、撤权演练与实施验收 |
| 通用内容生产工作流 | [content-production-workflow](https://github.com/zengziyu1312007-rgb/content-production-workflow) | 从选题、脚本、离线分镜画布到交付验收与发布七天复盘 |
