"""企业监管领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class EnterpriseSuperService(BaseModuleService):
    MODULE = "enterprise_super"
    ENTITY = "监管档案"
    OPERATION_TERM = "安排检查"
    ACTION_HOLD = None
    LIST_FIELDS = ["企业名称", "所属行业", "监管地块", "排污类型", "排放达标", "监管人", "检查日期", "备注说明"]
    REQUIRED_FIELDS = ["企业名称", "所属行业", "监管地块"]
    STATUS_ORDER = ["待检查", "已检查", "达标排放", "超标排放", "已处罚"]
    ACTION_RULES = {"安排检查": "已检查", "记录达标": "达标排放", "标记超标": "超标排放", "立案处罚": "已处罚"}
    NEGATIVE_ACTIONS = []
