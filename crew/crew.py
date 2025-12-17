"""SEO Analysis Crew - Multi-Agent SEO System"""

from crewai import Crew, Process
from langchain_openai import ChatOpenAI
from typing import Optional, Dict, Any

from .agents import SEOAgents
from .tasks import SEOTasks


class SEOCrew:
    """Main crew orchestrator for SEO analysis"""

    def __init__(self, openai_api_key: str, model: str = "gpt-4", temperature: float = 0.1):
        """Initialize the SEO Crew

        Args:
            openai_api_key: OpenAI API key
            model: Model to use (default: gpt-4)
            temperature: Temperature for model responses (default: 0.1)
        """
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature,
            openai_api_key=openai_api_key
        )
        self.agents = SEOAgents(llm=self.llm)
        self.tasks = SEOTasks()

    def analyze_query(
        self,
        query: str,
        context: Optional[str] = None,
        focus_areas: Optional[list] = None
    ) -> Dict[str, Any]:
        """Analyze an SEO query using the crew

        Args:
            query: The SEO question or analysis request
            context: Optional context from vector search
            focus_areas: Optional list to focus on specific areas
                        ['technical', 'content', 'off_page']

        Returns:
            Dictionary with analysis results
        """
        # Default to all areas if not specified
        if focus_areas is None:
            focus_areas = ['technical', 'content', 'off_page']

        # Create agents
        agents_list = []
        tasks_list = []

        if 'technical' in focus_areas:
            tech_agent = self.agents.technical_seo_analyst()
            agents_list.append(tech_agent)
            tasks_list.append(
                self.tasks.analyze_technical_seo(tech_agent, query, context)
            )

        if 'content' in focus_areas:
            content_agent = self.agents.content_seo_strategist()
            agents_list.append(content_agent)
            tasks_list.append(
                self.tasks.analyze_content_seo(content_agent, query, context)
            )

        if 'off_page' in focus_areas:
            offpage_agent = self.agents.off_page_seo_specialist()
            agents_list.append(offpage_agent)
            tasks_list.append(
                self.tasks.analyze_off_page_seo(offpage_agent, query, context)
            )

        # Create the crew
        crew = Crew(
            agents=agents_list,
            tasks=tasks_list,
            process=Process.sequential,
            verbose=True
        )

        # Execute the crew
        result = crew.kickoff()

        return {
            "query": query,
            "analysis": result,
            "focus_areas": focus_areas
        }

    def quick_analysis(self, query: str, context: Optional[str] = None) -> str:
        """Quick SEO analysis using primary agent

        Args:
            query: The SEO question
            context: Optional context from vector search

        Returns:
            Analysis result as string
        """
        # Use content strategist as primary for quick analysis
        agent = self.agents.content_seo_strategist()
        task = self.tasks.analyze_content_seo(agent, query, context)

        crew = Crew(
            agents=[agent],
            tasks=[task],
            process=Process.sequential,
            verbose=False
        )

        result = crew.kickoff()
        return str(result)
