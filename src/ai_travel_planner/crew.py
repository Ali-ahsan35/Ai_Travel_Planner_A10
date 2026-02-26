import os
import logging
from crewai import Agent, Task, Crew, Process
from crewai.project import CrewBase, agent, task, crew
from ai_travel_planner.tools.custom_tool import SerperSearchTool, CalculatorTool
from crewai import Agent, Task, Crew, Process, LLM
# ─────────────────────────────────────────
# LOGGING SETUP
# ─────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("output/execution.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


# ─────────────────────────────────────────
# CREW CLASS
# ─────────────────────────────────────────
@CrewBase
class AiTravelPlanner():
    """AI Travel Planner Crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # ─────────────────────────────────────────
    # TOOLS
    # ─────────────────────────────────────────
    def __init__(self):
        self.serper_tool = SerperSearchTool()
        self.calculator_tool = CalculatorTool()
        self.llm = LLM(
            model="groq/llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY")
        )
        logger.info("Tools initialized: SerperSearchTool, CalculatorTool")

    # ─────────────────────────────────────────
    # AGENTS
    # ─────────────────────────────────────────
    @agent
    def destination_researcher(self) -> Agent:
        logger.info("Initializing Destination Researcher agent")
        return Agent(
            config=self.agents_config["destination_researcher"],
            tools=[self.serper_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def budget_planner(self) -> Agent:
        logger.info("Initializing Budget Planner agent")
        return Agent(
            config=self.agents_config["budget_planner"],
            tools=[self.serper_tool, self.calculator_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def itinerary_designer(self) -> Agent:
        logger.info("Initializing Itinerary Designer agent")
        return Agent(
            config=self.agents_config["itinerary_designer"],
            tools=[self.serper_tool],
            verbose=True,
            llm=self.llm
        )

    @agent
    def validation_agent(self) -> Agent:
        logger.info("Initializing Validation Agent")
        return Agent(
            config=self.agents_config["validation_agent"],
            tools=[self.calculator_tool],
            verbose=True,
            llm=self.llm
        )

    # ─────────────────────────────────────────
    # TASKS
    # ─────────────────────────────────────────
    @task
    def research_task(self) -> Task:
        logger.info("Creating research task")
        return Task(
            config=self.tasks_config["research_task"],
        )

    @task
    def budget_task(self) -> Task:
        logger.info("Creating budget task")
        return Task(
            config=self.tasks_config["budget_task"],
        )

    @task
    def itinerary_task(self) -> Task:
        logger.info("Creating itinerary task")
        return Task(
            config=self.tasks_config["itinerary_task"],
        )

    @task
    def validation_task(self) -> Task:
        logger.info("Creating validation task")
        return Task(
            config=self.tasks_config["validation_task"],
            output_file="output/travel_plan.md"
        )

    # ─────────────────────────────────────────
    # CREW
    # ─────────────────────────────────────────
    @crew
    def crew(self) -> Crew:
        logger.info("Assembling the travel planner crew")
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            max_rpm=4
        )