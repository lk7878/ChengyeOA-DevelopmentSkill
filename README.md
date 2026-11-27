# ChengyeOA-DevelopSkill

面向律所和类似专业服务组织的 OA、智慧办案开发方法与经验库。以承业的真实代码、提交历史和人工反馈为依据，区分通用工程规则、承业业务实例与新组织配置。

这是一套开发指导 skill，不是 OA 产品源码或开箱即用系统。不会自动获取生产权限、修改业务数据或替用户发布。适用范围包括新系统规划、存量系统改造、权限排错、业务流转、AI材料与知识管理、UI、验收和交付。

## 内容

- [SKILL.md](chengyeoa-develop-skill/SKILL.md)：按任务选择主题的简短入口。
- `references/`：15篇主题和证据参考，另含机器可读历史索引。
- `assets/`：7份项目、权限、关系、流程、验收、发布与测试清理模板。
- `scripts/`：本地仓库版本快照、测试清理清单结构检查；均不执行部署或删除。
- [验证记录](VALIDATION.md)：实际执行范围、结果及限制。

## 安装与使用

在 Codex 中请求：

> 使用 skill-installer，从 lk7878/ChengyeOA-DevelopmentSkill 的 chengyeoa-develop-skill 目录安装技能。

显示名称为 **ChengyeOA-DevelopSkill**，技术标识为 `chengyeoa-develop-skill`。安装后下一轮可使用：

> 使用 $chengyeoa-develop-skill，先检查当前仓库和组织规则，为本律所设计案件登记、审核和盖章流程。

> 使用 $chengyeoa-develop-skill，调查普通律师有表格编辑权限却不能新建记录的问题，不扩大其客户读取范围。

新组织从 [项目适配档案](chengyeoa-develop-skill/assets/project-profile.md) 开始。不得直接复制承业的编号、角色职责、财务规则、模型配置和部署授权。

## 本地验证

需要 Python 3.10+、Git；辅助脚本仅使用标准库。Codex官方skill元数据校验器另依赖其运行环境。

```bash
python3 tools/validate_package.py
python3 -m unittest discover -s tests -v
python3 chengyeoa-develop-skill/scripts/check_fixture_manifest.py chengyeoa-develop-skill/assets/fixture-manifest.example.json
```

拥有源项目时，可依 [证据索引](chengyeoa-develop-skill/references/evidence-index.md) 复核历史。仓库不包含生产凭证、真实客户资料、源项目私有代码或部署地址。历史路径只用于查证，不是新项目的固定目录约束。

## 维护

更新遵循“现象—证据—根因—修复—回归”。新案例先判断通用性；承业特例就地标注，旧规则被替代时同步修正。结构校验、脚本测试和代表场景推演通过后再发布。提交、部署、推送分别按当前用户授权执行。
