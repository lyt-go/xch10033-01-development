"""检测结果领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class DetectResultService(BaseModuleService):
    MODULE = "detect_result"
    ENTITY = "检测报告"
    OPERATION_TERM = "开始检测"
    ACTION_HOLD = None
    LIST_FIELDS = ["样品编号", "检测项目", "分析方法", "检出值", "标准限值", "判定结论", "检测日期", "备注说明"]
    REQUIRED_FIELDS = ["样品编号", "检测项目", "分析方法"]
    STATUS_ORDER = ["待检测", "检测中", "已检出", "未检出", "需复检"]
    ACTION_RULES = {"开始检测": "检测中", "录入结果": "已检出", "判定结论": "未检出", "申请复检": "需复检"}
    NEGATIVE_ACTIONS = []
