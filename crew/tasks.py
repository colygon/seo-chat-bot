"""SEO Analysis Tasks for CrewAI"""

from crewai import Task
from typing import Optional


class SEOTasks:
    """Factory class for creating SEO analysis tasks"""

    @staticmethod
    def analyze_technical_seo(agent, query: str, context: Optional[str] = None) -> Task:
        """Create a technical SEO analysis task

        Args:
            agent: The agent to assign the task to
            query: The user's SEO question or URL to analyze
            context: Optional context from retrieved documents

        Returns:
            Task object for technical SEO analysis
        """
        description = f"""
        Analyze the following SEO query from a technical perspective: {query}

        Context information:
        {context if context else "No additional context provided"}

        You have access to BraveSearchTool for real-time research. Use it to:
        - Look up current technical SEO best practices and guidelines
        - Research competitor technical implementations
        - Find the latest Core Web Vitals benchmarks and recommendations
        - Discover technical SEO tools and solutions

        Focus on:
        1. Technical SEO factors (crawlability, indexability, site speed)
        2. Site architecture and URL structure
        3. Core Web Vitals and performance metrics
        4. Mobile optimization and responsive design
        5. Structured data and schema markup
        6. XML sitemaps, robots.txt, and canonical tags
        7. HTTPS and security considerations

        Provide specific, actionable recommendations based on SEO best practices.
        """

        return Task(
            description=description,
            agent=agent,
            expected_output="A comprehensive technical SEO analysis with specific recommendations, "
                          "best practices, and actionable insights. Include relevant technical "
                          "considerations and cite sources when possible."
        )

    @staticmethod
    def analyze_content_seo(agent, query: str, context: Optional[str] = None) -> Task:
        """Create a content SEO analysis task

        Args:
            agent: The agent to assign the task to
            query: The user's SEO question or content to analyze
            context: Optional context from retrieved documents

        Returns:
            Task object for content SEO analysis
        """
        description = f"""
        Analyze the following SEO query from a content optimization perspective: {query}

        Context information:
        {context if context else "No additional context provided"}

        You have access to BraveSearchTool for real-time research. Use it to:
        - Research trending keywords and search intent patterns
        - Analyze competitor content strategies and gaps
        - Find content best practices and E-E-A-T guidelines
        - Discover semantic keyword opportunities and related entities
        - Look up content optimization case studies

        Focus on:
        1. Content quality, depth, and relevance
        2. Keyword optimization and semantic SEO
        3. Topical authority and content coverage
        4. Content structure (headings, paragraphs, lists)
        5. E-E-A-T signals (Experience, Expertise, Authoritativeness, Trustworthiness)
        6. Entity recognition and semantic relationships
        7. User intent matching and search satisfaction
        8. Content freshness and updating strategies

        Provide specific, actionable content recommendations based on modern SEO principles.
        """

        return Task(
            description=description,
            agent=agent,
            expected_output="A detailed content SEO analysis with specific recommendations for "
                          "content optimization, keyword usage, topical authority building, and "
                          "improving E-E-A-T signals. Cite sources when possible."
        )

    @staticmethod
    def analyze_off_page_seo(agent, query: str, context: Optional[str] = None) -> Task:
        """Create an off-page SEO analysis task

        Args:
            agent: The agent to assign the task to
            query: The user's SEO question or domain to analyze
            context: Optional context from retrieved documents

        Returns:
            Task object for off-page SEO analysis
        """
        description = f"""
        Analyze the following SEO query from an off-page optimization perspective: {query}

        Context information:
        {context if context else "No additional context provided"}

        You have access to BraveSearchTool for real-time research. Use it to:
        - Research competitor backlink profiles and strategies
        - Find link building opportunities and high-authority sites
        - Discover digital PR opportunities and industry publications
        - Look up domain authority metrics and benchmarks
        - Research brand mention strategies and entity building tactics

        Focus on:
        1. Backlink profile quality and diversity
        2. Link building strategies and opportunities
        3. Brand mentions and entity recognition
        4. Domain authority and trust metrics
        5. Competitor backlink analysis
        6. Natural link acquisition strategies
        7. Toxic link identification and disavowal
        8. Digital PR and outreach strategies

        Provide specific, actionable off-page SEO recommendations based on industry best practices.
        """

        return Task(
            description=description,
            agent=agent,
            expected_output="A comprehensive off-page SEO analysis with specific recommendations "
                          "for link building, brand building, and improving domain authority. "
                          "Include strategic insights and cite sources when possible."
        )

    @staticmethod
    def synthesize_seo_recommendations(agent, query: str) -> Task:
        """Create a task to synthesize all SEO recommendations

        Args:
            agent: The agent to assign the task to
            query: The original user query

        Returns:
            Task object for synthesizing recommendations
        """
        description = f"""
        Based on the analysis from the technical SEO analyst, content SEO strategist,
        and off-page SEO specialist, synthesize a comprehensive SEO recommendation report
        for the following query: {query}

        Create a cohesive response that:
        1. Addresses the user's specific question
        2. Integrates insights from all three SEO perspectives
        3. Prioritizes recommendations by impact and effort
        4. Provides a clear action plan
        5. Cites sources accurately using [[number](URL)] notation
        6. Maintains accuracy and says "I don't know" if information is missing

        Format the response in a clear, structured manner with bullet points and sections.
        """

        return Task(
            description=description,
            agent=agent,
            expected_output="A comprehensive, well-structured SEO recommendation report that "
                          "synthesizes insights from technical, content, and off-page analysis. "
                          "Include prioritized action items with source citations."
        )
