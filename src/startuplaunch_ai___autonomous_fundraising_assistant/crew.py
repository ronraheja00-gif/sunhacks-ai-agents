import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	SerperDevTool,
	ScrapeWebsiteTool
)





@CrewBase
class StartuplaunchAiAutonomousFundraisingAssistantCrew:
    """StartuplaunchAiAutonomousFundraisingAssistant crew"""

    
    @agent
    def startup_understanding_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["startup_understanding_agent"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def investor_matching_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["investor_matching_agent"],
            
            
            tools=[				SerperDevTool(),
				ScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def outreach_generation_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["outreach_generation_agent"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            apps=[
                    "google_gmail/send_email",
                    ],
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def grant_discovery_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["grant_discovery_agent"],
            
            
            tools=[				SerperDevTool(),
				ScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def application_preparation_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["application_preparation_agent"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def decision_prioritization_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["decision_prioritization_agent"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def automated_email_sender_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["automated_email_sender_agent"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            apps=[
                    "google_gmail/send_email",
                    ],
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    

    
    @task
    def analyze_startup_details(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_startup_details"],
            markdown=False,
            
            
        )
    
    @task
    def research_and_match_relevant_investors(self) -> Task:
        return Task(
            config=self.tasks_config["research_and_match_relevant_investors"],
            markdown=False,
            
            
        )
    
    @task
    def discover_funding_opportunities_and_grants(self) -> Task:
        return Task(
            config=self.tasks_config["discover_funding_opportunities_and_grants"],
            markdown=False,
            
            
        )
    
    @task
    def generate_personalized_investor_outreach(self) -> Task:
        return Task(
            config=self.tasks_config["generate_personalized_investor_outreach"],
            markdown=False,
            
            
        )
    
    @task
    def prepare_grant_and_funding_applications(self) -> Task:
        return Task(
            config=self.tasks_config["prepare_grant_and_funding_applications"],
            markdown=False,
            
            
        )
    
    @task
    def send_automated_investor_outreach_emails(self) -> Task:
        return Task(
            config=self.tasks_config["send_automated_investor_outreach_emails"],
            markdown=False,
            
            
        )
    
    @task
    def create_prioritized_fundraising_action_plan(self) -> Task:
        return Task(
            config=self.tasks_config["create_prioritized_fundraising_action_plan"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the StartuplaunchAiAutonomousFundraisingAssistant crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


