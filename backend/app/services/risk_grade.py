"""风险分级领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class RiskGradeService(BaseModuleService):
    MODULE = "risk_grade"
    ENTITY = "分级结果"
    OPERATION_TERM = "风险评估"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联地块", "污染物种类", "污染程度", "风险等级", "管控建议", "评级人", "评级日期", "备注说明"]
    REQUIRED_FIELDS = ["关联地块", "污染物种类", "污染程度"]
    STATUS_ORDER = ["待评级", "已评级", "低风险", "中风险", "高风险"]
    ACTION_RULES = {"风险评估": "已评级", "等级划分": "低风险", "管控建议": "中风险", "复核确认": "高风险"}
    NEGATIVE_ACTIONS = []
