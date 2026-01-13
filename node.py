from State import info
from model import google
from langchain_core.messages import SystemMessage, HumanMessage
import json

def web_scrap(state:info):
    import asyncio
    from crawl4ai import AsyncWebCrawler, CrawlerRunConfig
    from crawl4ai.async_crawler_strategy import AsyncPlaywrightCrawlerStrategy
    from bs4 import BeautifulSoup
    
    news = []

    async def main():

        # Playwright strategy
        strategy = AsyncPlaywrightCrawlerStrategy(
            headless=True,
            wait_until="networkidle", 
            viewport={"width": 1280, "height": 800},
            java_script_enabled=True
        )

        config = CrawlerRunConfig()

        async with AsyncWebCrawler() as crawler:
            result = await crawler.arun(
                url=state["url"],
                config=config,
                strategy=strategy
            )

            html = result.html
            soup = BeautifulSoup(html, "html.parser")

            # extract headings + links
            headings = soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"])

            print("\nExtracted Headings & Links:\n")


            for tag in headings:
                heading_text = tag.get_text(strip=True)

                link_tag = tag.find("a")
                link = link_tag["href"] if link_tag and link_tag.has_attr("href") else None

                news.append([heading_text,link])

                print(f"Heading: {heading_text}")
                print(f"Link: {link}")
                print("-" * 40)

    asyncio.run(main())

    return {"news":news}

def create_tweet(state:info):

    messages = [
    SystemMessage(content="You are a text generator"),

    HumanMessage(content=f"""
    Read the list of [header, link] pairs and generate tweet with unique headers with their links.
    Read all headers and provide the output that covers all sports atleast once
                
    Rules:
    1. Do NOT write any introductory sentences (like "Here are the generated unique headers"), write as todays news on sports similar to this.
    2. Do NOT use asterisks (*) or bold formatting.
    3. Output format:
    index. header
    Link: url
    4. If link is null, write: Link: None

    Input data (JSON):
    {json.dumps(state['news'], indent=2)}
    """)
    ]

    response = google.invoke(messages).content

    return {"tweet": response}

def update_tweet(state:info):


    messages = [
    SystemMessage(content="You are a text generator"),

    HumanMessage(content=f"""
    Read the given tweet and generate a text with grouped heading of same type of {state['topic']} and do not change a single word or letter.
    each topic should contain only 3 headings
    And choose best 3 groups and give a name to each group first and then grouped text from given tweet
                
    Rules:
    1. Do NOT write any introductory sentences (like "Here are the generated unique headers"), write as todays news on sports similar to this.
    2. Do NOT use asterisks (*) or bold formatting.
    3. Output format:
    index. header
    Link: url
    4. If link is null, write: Link: None

    given tweet:
    {state['tweet']}
    """)
    ]

    response = google.invoke(messages).content
    print(response)
    return {"tweet": response}