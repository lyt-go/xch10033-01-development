"""修复进展领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RemedyProgressService(BaseModuleService):
    MODULE = "remedy_progress"
    ENTITY = "实施记录"
    OPERATION_TERM = "开工登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联方案", "施工阶段", "完成进度", "修复量", "阶段验收", "负责人", "记录日期", "备注说明"]
    REQUIRED_FIELDS = ["关联方案", "施工阶段", "完成进度"]
    STATUS_ORDER = ["待开工", "施工中", "阶段验收", "竣工验收", "已停工"]
    ACTION_RULES = {"开工登记": "施工中", "进度报告": "阶段验收", "阶段验收": "竣工验收", "竣工登记": "已停工"}
    NEGATIVE_ACTIONS = []
