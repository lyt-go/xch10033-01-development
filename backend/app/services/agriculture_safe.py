"""农用地安全领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class AgricultureSafeService(BaseModuleService):
    MODULE = "agriculture_safe"
    ENTITY = "安全利用"
    OPERATION_TERM = "措施评估"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联地块", "农作物", "超标元素", "安全措施", "替代种植", "管理人", "记录日期", "备注说明"]
    REQUIRED_FIELDS = ["关联地块", "农作物", "超标元素"]
    STATUS_ORDER = ["待评估", "已评估", "已调整", "安全利用中", "效果监测"]
    ACTION_RULES = {"措施评估": "已评估", "调整种植": "已调整", "安全利用": "安全利用中", "效果监测": "效果监测"}
    NEGATIVE_ACTIONS = []
