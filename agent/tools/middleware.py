from typing import Callable
from utils.prompt_loader import load_system_prompts, load_report_prompts
from langchain.agents import AgentState
from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt, ModelRequest
from langchain.tools.tool_node import ToolCallRequest
from langchain_core.messages import ToolMessage
from langgraph.runtime import Runtime
from langgraph.types import Command
from utils.logger_handler import logger


@wrap_tool_call
def monitor_tool(
        # 请求的数据封装
        request: ToolCallRequest,
        # 执行的函数本身
        handler: Callable[[ToolCallRequest], ToolMessage | Command],
) -> ToolMessage | Command:             # 工具执行的监控
    logger.info(f"[tool monitor]执行工具：{request.tool_call['name']}")
    logger.info(f"[tool monitor]传入参数：{request.tool_call['args']}")

    try:
        result = handler(request)
        logger.info(f"[tool monitor]工具{request.tool_call['name']}调用成功")

        if request.tool_call['name'] == "fill_context_for_report":
            request.runtime.context["report"] = True

        return result
    except Exception as e:
        logger.error(f"工具{request.tool_call['name']}调用失败，原因：{str(e)}")
        raise e


@before_model
def log_before_model(
        state: AgentState,          # 整个Agent智能体中的状态记录
        runtime: Runtime,           # 记录了整个执行过程中的上下文信息
):         # 在模型执行前输出日志
    logger.info(f"[log_before_model]即将调用模型，带有{len(state['messages'])}条消息。")

    logger.debug(f"[log_before_model]{type(state['messages'][-1]).__name__} | {state['messages'][-1].content.strip()}")

    return None


@dynamic_prompt                 # 每一次在生成提示词之前，调用此函数
def report_prompt_switch(request: ModelRequest):
    """
    根据运行时上下文动态切换提示词内容。

    此函数在以下情况会被调用：
    1. 当Agent执行流程到达模型调用节点时
    2. 在模型生成回复之前，由@dynamic_prompt装饰器触发
    3. 当需要为模型准备提示词内容时，系统会根据运行时状态决定使用哪个提示词

    具体来说，当Agent执行过程中，每次需要调用语言模型生成回复时，
    LangGraph框架会自动调用此函数来获取当前应该使用的提示词内容。

    此函数检查请求的运行时上下文中是否存在report标志，根据标志值返回对应的
    提示词内容。用于在报告生成场景和普通场景之间动态切换提示词。

    Args:
        request (ModelRequest): 包含运行时上下文的模型请求对象，其中runtime.context
                               中可能包含"report"标志位

    Returns:
        str: 如果report标志为True，返回报告生成提示词内容；
             否则返回系统提示词内容
    """
    is_report = request.runtime.context.get("report", False)
    if is_report:               # 是报告生成场景，返回报告生成提示词内容
        print("[report_prompt_switch]进入报告生成场景")
        return load_report_prompts()
    print("[report_prompt_switch]进入普通场景")
    return load_system_prompts()
