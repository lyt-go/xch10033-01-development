"""技术评审领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class TechReviewService(BaseModuleService):
    MODULE = "tech_review"
    ENTITY = "评审档案"
    OPERATION_TERM = "组织评审"
    ACTION_HOLD = None
    LIST_FIELDS = ["评审项目", "评审专家", "评审意见", "评审结论", "处理建议", "评审日期", "记录人", "备注说明"]
    REQUIRED_FIELDS = ["评审项目", "评审专家", "评审意见"]
    STATUS_ORDER = ["待评审", "评审中", "已通过", "需修改", "不通过"]
    ACTION_RULES = {"组织评审": "评审中", "通过评审": "已通过", "提出修改": "需修改", "否决方案": "不通过"}
    NEGATIVE_ACTIONS = []
