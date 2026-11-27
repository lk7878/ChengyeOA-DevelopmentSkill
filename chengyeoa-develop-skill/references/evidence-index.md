# 证据索引

整理日期：2026-11-27。以下是源仓库快照和历史锚点，不代表这些提交已重新部署或测试在本次全部通过。路径均相对对应源仓库，代码未复制到本skill。

## 证据层次

- **代码/测试证据**：查阅相关实现或测试断言，验证路径和提交属于基线历史。测试断言说明已设计的回归条件，不等于本次执行报告。
- **过程证据**：本会话的需求澄清、人工反馈及最终选择，用于解释为什么设计改变；不把缺失的历史工具结果补写成事实。
- **通用建议**：迁移到新组织时提出的工程约束和验证方法，需在新项目重新确认。

## 基线

- `oa` HEAD `7148511a1758cebf990e86202414b208e15033d5`；tree `02e1eb3ba0857c792a862a9b529cf0902e3becaa`。
- `smart` HEAD `30416865dc166b2a8a28c1897c5a9e483da3b6d5`；tree `516856fd4d8392c580616c391b816242654a9d49`。

## 定位表

| 仓库 | 历史锚点 | 主题 | 当前基线中的定位路径 |
|---|---|---|---|
| oa | `15de4234` | 表编辑授权和后台刷新 | `LayerManage/law-firm-system/apps/server/app/application/authorization/authorization-service.ts` |
| oa | `8c3a9dc7` | 主办关系与本人数据范围 | `LayerManage/law-firm-system/apps/server/app/domain/authorization/data-scope-policy.ts` |
| oa | `29c66c8c` | 单合同只读授权入口 | `LayerManage/law-firm-system/apps/server/app/application/authorization/user-grant-service.ts` |
| oa | `da32e6e9` | 当前有效角色 | `LayerManage/law-firm-system/apps/server/app/application/authorization/effective-user-role.ts` |
| oa | `31cb1c5e` | 负责人团队范围 | `LayerManage/law-firm-system/apps/server/app/application/master-data/professional-team-service.ts` |
| oa | `e62994a8` | 案件内联建客户 | `LayerManage/law-firm-system/apps/server/app/application/case/registration-service.ts` |
| oa | `05cba089` | 案件来源字典 | `LayerManage/law-firm-system/apps/server/test/case/case-sources.test.ts` |
| oa | `5c38d39a` | 登记受理及盖章 | `LayerManage/law-firm-system/apps/server/test/case/registration.test.ts` |
| oa | `5c38d39a` | 九类编号并发与事务回滚 | `LayerManage/law-firm-system/apps/server/test/case/registration-number.test.ts` |
| oa | `b08f2ed1` | 团队个人结算与唯一主单 | `LayerManage/law-firm-system/apps/server/test/performance/case-settlement.test.ts` |
| oa | `560eced8` | 补差和退回保留原调整 | `LayerManage/law-firm-system/apps/server/app/application/performance/settlement-remainder.ts` |
| oa | `b6acee9a` | 收款合同显示搜索和保存 | `LayerManage/law-firm-system/apps/server/test/contract/payment-contract-choices.test.ts` |
| oa | `0559c3c9` | 售后派生退费待办 | `LayerManage/law-firm-system/apps/server/app/application/collaboration/lifecycle-worksheet.ts` |
| oa | `0559c3c9` | 售后退费回归断言 | `LayerManage/law-firm-system/apps/server/test/collaboration/lifecycle-worksheet.test.ts` |
| oa | `e7c1fcf8` | 字段生命周期依赖保护 | `LayerManage/law-firm-system/apps/server/test/collaboration/field-management.test.ts` |
| oa | `5dbc52fc` | 审批关联标签和快照 | `LayerManage/law-firm-system/apps/server/app/application/approval/approval-instance-service.ts` |
| oa | `b3705c38` | 子目录独立共享及撤权 | `LayerManage/law-firm-system/apps/server/test/collaboration/personal-file-sharing.test.ts` |
| oa | `de9a4bd7` | 接收方退出共享 | `LayerManage/law-firm-system/apps/server/app/application/collaboration/personal-file-access.ts` |
| oa | `178a42f0` | 收到分享的来源 | `LayerManage/law-firm-system/apps/server/test/collaboration/personal-file-sharing.test.ts` |
| oa | `d5b06948` | 所有者整理与分享影响 | `LayerManage/law-firm-system/apps/server/test/collaboration/personal-file-organization.test.ts` |
| oa | `10360c93` | 文件夹软删恢复 | `LayerManage/law-firm-system/apps/server/app/application/collaboration/personal-files.ts` |
| oa | `e35b8f45` | 文件夹压缩下载 | `LayerManage/law-firm-system/apps/server/app/application/collaboration/personal-file-transfer.ts` |
| oa | `bba29f64` | 个人存储和组织筛选分离 | `LayerManage/law-firm-system/apps/server/test/collaboration/storage-management.test.ts` |
| oa | `ffb261fb` | 常见格式受控预览 | `LayerManage/law-firm-system/apps/server/test/collaboration/file-preview.test.ts` |
| oa | `eed79456` | 虚拟表可用高度 | `LayerManage/law-firm-system/apps/web/src/features/workspaces` |
| oa | `3f6f0daa` | 统一可拖动弹窗 | `LayerManage/law-firm-system/apps/web/src` |
| oa | `adeed39d` | 组织首页和内容发布 | `LayerManage/law-firm-system/apps/server/test/portal/portal.test.ts` |
| oa | `7f7406ab` | 照片有界预取 | `LayerManage/law-firm-system/apps/web/src/features/portal/photo-cache.test.ts` |
| oa | `7649f87f` | 解码后的照片显示 | `LayerManage/law-firm-system/apps/web/src/features/portal/photo-cache.ts` |
| smart | `30416865` | 最终界面整理 | `case-service/package.json` |
| smart | `d3b5bad0` | 任务刷新与撤权 | `case-service/src` |
| smart | `d58e59e0` | 授权草稿核对保存 | `case-service/test/business-presets.test.js` |
| smart | `ce0af2a7` | 独立预设发布及任务快照 | `case-service/src/business-presets.js` |
| smart | `d58baaab` | 连接轮换与本地策略 | `case-service/test/model-connections.test.js` |
| smart | `9382632f` | 人民币账单和范围授权 | `case-service/test/billing.test.js` |
| smart | `8a3ecaf8` | 知识发布状态及历史审核 | `case-service/test/knowledge-publication.test.js` |
| smart | `8c376b27` | 普通用户上传和浏览 | `case-service/test/task-uploads.test.js` |
| smart | `390868d4` | 材料识别进度取消与重试 | `case-service/test/material-processing.test.js` |
| smart | `d155ae10` | 隔离启动及环境凭证清除 | `case-service/test/isolation.test.js` |
| smart | `26066a47` | 指定成果文件同步OA | `case-service/src` |
| smart | `4dfe949b` | 撤回托管对话重设计 | `case-service/package.json` |

精确哈希与路径的机器可读版本见 [evidence.json](evidence.json)。历史锚点说明该主题的演进，定位路径可能是共用策略或回归文件，不声称每个路径都由该次提交创建。

## 查证方式

在拥有对应源仓库时，使用 `git show <commit> --stat` 查看变更范围，`git show <baseline>:<path>` 查看基线内容，继续追踪该路径后续历史。若路径已移动，按业务符号和测试主题定位。未持有源仓库也可使用本skill的通用规则与模板，不依赖内网地址。

## 已核读的关键行为

- 案件编号测试包含九类格式、并发分配、事务回滚与北京时间跨年。
- 收款测试包含22个生效合同分页、案件/客户搜索、单合同授权、无权限和已终止状态拒绝，并保持历史标题。
- 文件整理测试拒绝非所有者（即使是共享管理者或超级管理员）整理他人文件，验证移动后权限与复制独立性。
- 照片缓存实现按页面身份隔离、最多3并发、等待解码、限制缓存并释放对象URL。
- 办案测试覆盖材料解析进度、知识发布代次、费用待核算与撤权。

这些数值和断言是承业基线实例，新项目应结合资源和需求选择。
