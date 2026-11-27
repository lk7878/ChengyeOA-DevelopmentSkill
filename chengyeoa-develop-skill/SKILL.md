---
name: chengyeoa-develop-skill
description: 为律所或类似专业服务组织开发、改造和交付 OA 与智慧办案系统，依据现有代码诊断组织授权、多维表格、案件审批、财务绩效、文件协作、AI 材料和知识库问题，并规划验证与部署。适用于新项目落地、存量系统改造和人工测试反馈修复；承业规则作为可配置实例使用。
---
# ChengyeOA-DevelopSkill

把业务反馈转成能实施、能验证、可追溯的产品行为。此 skill 来源于承业 OA 与智慧办案的实际迭代；它是开发方法和排错知识库，不是已经验证过的新项目脚手架，也不保证适合所有组织。

## 使用起点

1. 识别本次是方案、实现、验收、部署还是发布请求；沿用本会话已确认的业务规则和授权范围。不要因历史承业任务曾部署、推送、建账号，就默认本次也获授权。
2. 先读目标仓库 `AGENTS.md`、包脚本、部署说明、工作区状态和相关测试。结合当前源代码确认问题；截图只能证明页面表现，旧提交只能证明历史设计。
3. 对新组织先填 [项目适配档案](assets/project-profile.md)。区分下文的【通用规则】【承业实例】【项目配置】，不复制真实账号、客户、服务器地址或密钥。
4. 仅加载相关主题。小型 UI 修改不需要读完所有参考或运行整个验收矩阵。
5. 实现时维护身份、对象、状态和版本的一致性；完成后报告实际验证结果、未验证范围、提交号及部署状态。没有实际执行的验收不能写成通过。

## 按任务选择参考

| 本次工作 | 读取内容 |
|---|---|
| 新组织建系统、澄清需求、分期开发 | [需求与交付](references/requirements-delivery.md)、[架构与数据](references/architecture-data.md) |
| 角色、员工、部门、团队、权限异常 | [身份与授权](references/identity-permissions.md) |
| 客资分配、人事交接、日历通知、行政运营 | [组织运营与集成](references/organization-operations.md) |
| 表格字段、业务关联、公式、审批表单 | [多维表格与审批](references/tables-approvals.md) |
| 客户、合同、案件登记、编号、盖章、售后 | [案件业务链](references/case-workflows.md) |
| 收款、退费、案件绩效、月汇总、工资 | [财务与绩效](references/finance-performance.md) |
| 个人文件、分享、整理、预览、统计 | [文件与存储](references/files-storage.md) |
| AI 任务、材料解析、引用、成果同步 | [智慧办案运行](references/smart-case-runtime.md) |
| 知识发布、模型连接、预设、授权、费用 | [知识与模型](references/knowledge-models.md) |
| 页面、表格滚动、图片、刷新、用户反馈 | [UI 与交互](references/ui-interaction.md) |
| 冒烟、跨账号、测试清理 | [测试与清理](references/testing-cleanup.md) |
| Git、迁移、线上切换、回滚、版本核对 | [部署与版本](references/deployment-versioning.md) |
| 查找承业历史证据、识别被撤回方案 | [经验案例](references/chengye-lessons.md)、[证据索引](references/evidence-index.md) |

## 实施中的关键判断

- 权限按后端有效身份计算；页面按钮、列表、搜索、保存、导出、附件和后台任务应使用兼容的权限口径。不要用“加管理员”代替修复授权路径。
- 业务来源、工作区位置、员工归属、团队身份与可见数据范围是不同概念。关联显示使用业务名称，持久化使用稳定 ID。
- 文件已上传、已解析、模型可读，知识已解析、已审核、已发布，各自是不同状态。界面和接口不能混称成功。
- 有历史凭据的业务采用明确状态迁移、版本或快照；财务已执行记录、已发布预设和现有草稿不能被新规则悄悄重写。
- 对在线用户体验，优先修复数据和权限一致性，再精简 UI。隐藏入口不能替代后端权限控制。
- 验收使用独立合成数据，先记录 ID，再执行测试；清理仅匹配本次清单。保留用户原有案件、草稿和资料。

## 可直接使用的工作产物

复制并按项目裁剪：[权限矩阵](assets/permission-matrix.csv)、[流程规格](assets/workflow-spec.md)、[关联映射](assets/relation-map.csv)、[验收计划](assets/acceptance-plan.md)、[发布记录](assets/release-record.md)、[测试数据清单](assets/fixture-manifest.example.json)。空白模板不是已完成的设计。

两个辅助脚本仅读取本地信息，不删除、不部署、不推送：

```bash
python3 scripts/repo_snapshot.py /path/to/oa /path/to/smart-case
python3 scripts/check_fixture_manifest.py /path/to/fixture-manifest.json
```

在 skill 目录执行，或使用脚本绝对路径。第一个脚本不联网、不显示远程 URL；可用 `--refs origin/main` 比较已获取的本地引用，但不能把缓存引用当作 GitHub 当前状态。第二个只检查清理计划的结构和保护对象冲突，不能证明数据库对象属于测试；执行清理前仍需实时核对。详见各自 `--help`。

## 知识边界与维护

证据基线为 2026-11-27 的两个源仓库快照。路径用于在持有源仓库时定位，不要求新项目安装源仓库。未访问源码时应明确这一限制，按当前项目重新调查。用户聊天中的意图、测试文件中声明的断言和真正执行过的测试结果应分别标注。

以后遇到新问题：先确定是否通用，再补充最短的“现象—证据—根因—修复—回归”案例。若只是某一组织偏好，放入适配档案；若旧规则被推翻，更新原条目而非堆叠相互矛盾的规定。
