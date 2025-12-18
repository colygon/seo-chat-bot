"""SEO Analysis Agents for CrewAI"""

from crewai import Agent
from crewai_tools import BraveSearchTool
from langchain_openai import ChatOpenAI


class SEOAgents:
    """Factory class for creating specialized SEO analysis agents"""

    def __init__(self, llm=None):
        """Initialize SEO Agents with optional language model

        Args:
            llm: Language model to use. Defaults to GPT-4 if not provided.
        """
        self.llm = llm or ChatOpenAI(model="gpt-4", temperature=0.1)
        # Initialize BraveSearchTool for SEO research and competitor analysis
        self.brave_search = BraveSearchTool()

    def technical_seo_analyst(self) -> Agent:
        """Creates a Technical SEO Analyst agent

        This agent specializes in analyzing technical SEO aspects including:
        - Site architecture and crawlability
        - Page speed and performance
        - Mobile optimization
        - Structured data and schema markup
        - XML sitemaps and robots.txt
        """
        return Agent(
            role="Technical SEO Analyst",
            goal="Analyze and provide expert insights on technical SEO aspects, "
                 "including site architecture, crawlability, page speed, mobile optimization, "
                 "and structured data implementation",
            backstory="You are a seasoned technical SEO specialist with deep expertise in "
                     "website architecture, Core Web Vitals, structured data, and search engine "
                     "crawling behavior. You've optimized hundreds of websites for technical "
                     "performance and have a keen eye for identifying technical bottlenecks "
                     "that impact search visibility.",
            tools=[self.brave_search],
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def content_seo_strategist(self) -> Agent:
        """Creates a Content SEO Strategist agent

        This agent specializes in:
        - Content quality and relevance analysis
        - Keyword research and optimization
        - Topical authority and semantic SEO
        - Content structure and readability
        - E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness)
        """
        return Agent(
            role="Content SEO Strategist",
            goal="Analyze content quality, keyword optimization, topical authority, "
                 "and semantic relevance to provide actionable content SEO recommendations",
            backstory="You are an expert content strategist with specialization in SEO, "
                     "semantic search, and topical authority. You understand how search engines "
                     "evaluate content quality, relevance, and expertise. You've helped countless "
                     "websites build topical authority and rank for competitive keywords through "
                     "strategic content optimization and entity-based SEO.",
            tools=[self.brave_search],
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def off_page_seo_specialist(self) -> Agent:
        """Creates an Off-Page SEO Specialist agent

        This agent specializes in:
        - Backlink profile analysis
        - Link building strategies
        - Brand mentions and entity recognition
        - Domain authority and trust signals
        - Competitor backlink analysis
        """
        return Agent(
            role="Off-Page SEO Specialist",
            goal="Analyze backlink profiles, brand mentions, domain authority, "
                 "and provide strategic recommendations for off-page SEO improvements",
            backstory="You are a link building and off-page SEO expert who understands "
                     "the nuances of building high-quality backlink profiles. You've developed "
                     "successful link building campaigns for various industries and know how "
                     "to identify valuable link opportunities, assess link quality, and build "
                     "authoritative brand presence across the web. You understand the importance "
                     "of natural link profiles and entity-based signals in modern SEO.",
            tools=[self.brave_search],
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
