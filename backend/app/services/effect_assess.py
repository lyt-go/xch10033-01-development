"""效果评估领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class EffectAssessService(BaseModuleService):
    MODULE = "effect_assess"
    ENTITY = "评估报告"
    OPERATION_TERM = "开始评估"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联方案", "评估指标", "修复前值", "修复后值", "达标情况", "评估人", "评估日期", "备注说明"]
    REQUIRED_FIELDS = ["关联方案", "评估指标", "修复前值"]
    STATUS_ORDER = ["待评估", "评估中", "已达标", "未达标", "需持续监测"]
    ACTION_RULES = {"开始评估": "评估中", "数据分析": "已达标", "达标判定": "未达标", "未达标处理": "需持续监测"}
    NEGATIVE_ACTIONS = []
