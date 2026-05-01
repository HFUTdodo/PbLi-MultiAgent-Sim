import logging
from agents.critic_agent import PhysicsCriticAgent
from agents.presenter_agent import PresenterAgent

# 配置日志格式
logging.basicConfig(level=logging.INFO, format='%(asctime)s - [%(name)s] - %(levelname)s - %(message)s')
logger = logging.getLogger("Orchestrator")

def run_multi_agent_pipeline():
    logger.info("🚀 启动聚变材料多智能体仿真与验证流水线...")
    
    # 模拟 Engineer Agent (Actor) 生成的实验数据
    simulated_data = {
        "temperature_k": 773,
        "pressure_pa": 100000,
        "steady_flux": 1.25e-8,
        "min_flux": 0.0,
        "is_converged": True
    }
    
    # 初始化 Agents
    critic = PhysicsCriticAgent()
    presenter = PresenterAgent()
    
    # 阶段 1: Critic 审查 (Actor-Critic 机制)
    logger.info(">>> 阶段 1: 移交 Critic Agent 进行物理审查")
    is_valid = critic.validate_simulation_data(simulated_data)
    
    if not is_valid:
        logger.error("流水线终止：Actor 生成的数据未能通过 Critic 审查，触发重构逻辑。")
        return
        
    # 阶段 2: Presenter 渲染
    logger.info(">>> 阶段 2: 移交 Presenter Agent 生成汇报材料")
    ppt_output = "PbLi_Weekly_Report.pptx"
    presenter.generate_native_ppt(simulated_data, ppt_output)
    
    logger.info("🎉 自动化流水线执行完毕。")

if __name__ == "__main__":
    run_multi_agent_pipeline()