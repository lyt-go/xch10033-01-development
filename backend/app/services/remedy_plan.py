"""修复方案领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RemedyPlanService(BaseModuleService):
    MODULE = "remedy_plan"
    ENTITY = "方案文档"
    OPERATION_TERM = "编制方案"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联地块", "修复目标", "修复技术", "修复周期", "投资估算", "编制人", "编制日期", "备注说明"]
    REQUIRED_FIELDS = ["关联地块", "修复目标", "修复技术"]
    STATUS_ORDER = ["编制中", "已审批", "实施中", "已调整", "已完结"]
    ACTION_RULES = {"编制方案": "已审批", "提交审批": "实施中", "开始实施": "已调整", "方案调整": "已完结"}
    NEGATIVE_ACTIONS = []
